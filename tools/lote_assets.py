"""Validate an Arke Forge v1, v2 or v3 workbook and optionally package its tables. Never runs jobs."""
import argparse
import csv
import io
import re
from graphlib import TopologicalSorter, CycleError
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from openpyxl import load_workbook

SCHEMA = {
    "Proyecto": "Version_Formato Proyecto_ID Nombre Lote_ID",
    "Assets": "Asset_ID Nombre Categoria Estilo_ID Padre_ID Clave_Juego Fuente Licencia Notas",
    "Pedidos": "Pedido_ID Asset_ID Variante Flujo Perfil_ID Estado Prioridad Depende_de Referencias Prompt Negativo Notas",
    "Perfiles": "Perfil_ID Flujo Ancho Alto Formato Fondo Modelo Semilla Notas",
    "Estilos": "Estilo_ID Nombre Descripcion",
    "Referencias": "Referencia_ID Archivo Fuente Licencia",
}
MODULAR = {
    "Versiones": "Version_ID Asset_ID Tipo Estado SHA256 Rig_ID Notas",
    "Anclajes": "Anclaje_ID Version_ID Punto Hueso Notas",
    "Composiciones": "Composicion_ID Variante_ID Base_Version_ID Estado Exportacion Notas",
    "Montajes": "Montaje_ID Composicion_ID Pieza_Version_ID Anclaje_ID Agarre Apoyo_ID Agarre_Apoyo Notas",
}
V2 = {k: v.split() for k, v in MODULAR.items()}
HEADERS = {k: v.split() for k, v in SCHEMA.items()}

V3 = {
    "Montajes": V2["Montajes"] + ["Perfil_Agarre"],
    "Animaciones": "Asignacion_ID Composicion_ID Conjunto_ID Adaptacion Validar Exportar Notas".split(),
    "Calidad": "Composicion_ID Geometria Agarre Animaciones Reparacion Notas".split(),
}
SETS = {"HUMANOID_BASIC", "HUMANOID_RIFLE", "HUMANOID_MELEE", "HUMANOID_SHIELD",
        "HUMANOID_DAMAGE", "HUMANOID_SPECIAL"}
GRIPS = {"RIFLE_2H", "SWORD_1H", "SHIELD_1H", "RIGID", "CUSTOM_1H", "CUSTOM_2H"}


def columns(sheets):
    names = set(sheets)
    if names.intersection(("Animaciones", "Calidad")):
        return HEADERS | V2 | V3
    return HEADERS | V2 if names.intersection(V2) else HEADERS


FLOWS = {
    "IMAGEN_2D": ("PNG", "WEBP"),
    "REFERENCIA_3D": ("GLB",),
    "GUIA_VISUAL": ("PNG", "WEBP"),
    "GUIA_ANIMACION": ("PNG", "WEBP"),
    "EDICION": ("PNG", "WEBP"),
    "MATERIAL": ("PNG",),
    "MANUAL": ("OTRO",),
}
STATES = ("BORRADOR", "LISTO", "PAUSADO")
ID = re.compile(r"[A-Z0-9][A-Z0-9_-]{0,63}")
FILE = re.compile(r"entradas/[A-Za-z0-9_-]+\.(?:png|jpg|jpeg|webp)")
REQUIRED = {"Proyecto": 4, "Assets": 3, "Pedidos": 6, "Perfiles": 5,
            "Estilos": 2, "Referencias": 4, "Versiones": 4,
            "Anclajes": 3, "Composiciones": 5, "Montajes": 5, "Animaciones": 6, "Calidad": 5}


def read(path):
    book = load_workbook(path, read_only=True, data_only=False)
    tables = {}
    try:
        schema = columns(book.sheetnames)
        for name, keys in schema.items():
            if name not in book:
                raise ValueError(f"Falta hoja {name}")
            rows = book[name].iter_rows()
            if [c.value for c in next(rows, [])] != keys:
                raise ValueError(f"{name} fila 1: se esperaba {' | '.join(keys)}")
            table = tables[name] = {}
            for n, cells in enumerate(rows, 2):
                loc = f"{name} fila {n}"
                if any(c.data_type in ('f', 'e') for c in cells):
                    raise ValueError(f"{loc}: fórmula o error de Excel")
                values = [str(c.value).strip() if c.value is not None else "" for c in cells]
                if any(values[len(keys):]):
                    raise ValueError(f"{loc}: columna fuera de plantilla")
                values = (values + [""] * len(keys))[:len(keys)]
                if not any(values):
                    continue
                for key, value in zip(keys, values):
                    if value.startswith(("=", "+", "-", "@")):
                        raise ValueError(f"{loc}: inicio inseguro en {key}")
                for key in keys[:REQUIRED[name]]:
                    if not values[keys.index(key)]:
                        raise ValueError(f"{loc}: falta {key}")
                uid = values[1 if name == "Proyecto" else 0]
                if not ID.fullmatch(uid) or uid in table:
                    raise ValueError(f"{loc}: ID inválido o duplicado {uid}")
                table[uid] = dict(zip(keys, values), _loc=loc)
    finally:
        book.close()
    return tables


def links(row, field, target):
    ids = row[field].split("|") if row[field] else []
    if len(set(ids)) != len(ids) or any(k not in target for k in ids):
        raise ValueError(f"{row['_loc']}: revisar {field} ({row[field]})")
    return ids


def number(row, field, low, high):
    text = row[field]
    if not re.fullmatch(r"[0-9]{1,10}", text) or not low <= int(text) <= high:
        raise ValueError(f"{row['_loc']}: {field} fuera de {low}–{high}")


def validate(tables, folder):
    projects, assets, jobs, profiles, styles, refs = (tables[k] for k in HEADERS)
    modular = all(k in tables for k in V2)
    if len(projects) != 1 or not assets or not (jobs or tables.get("Composiciones")):
        raise ValueError("Se necesita un proyecto, assets y pedidos o composiciones")
    p = next(iter(projects.values()))
    if p["Version_Formato"] != ("3" if "Animaciones" in tables else "2" if modular else "1") or not ID.fullmatch(p["Lote_ID"]):
        raise ValueError("Proyecto: revisar Version_Formato y Lote_ID")
    parents = {}
    for key, a in assets.items():
        if a["Estilo_ID"] and a["Estilo_ID"] not in styles:
            raise ValueError(f"{a['_loc']}: Estilo_ID desconocido")
        if a["Padre_ID"] and a["Padre_ID"] not in assets:
            raise ValueError(f"{a['_loc']}: Padre_ID desconocido")
        parents[key] = [a["Padre_ID"]] if a["Padre_ID"] else []
    for profile in profiles.values():
        if profile["Formato"] not in FLOWS.get(profile["Flujo"], ()):
            raise ValueError(f"{profile['_loc']}: flujo o formato incompatible")
        for field in ("Ancho", "Alto"):
            number(profile, field, 1, 65536)
        if profile["Semilla"]:
            number(profile, "Semilla", 0, 4294967295)
    deps, variants, used = {}, set(), set()
    for key, j in jobs.items():
        loc, flow = j["_loc"], j["Flujo"]
        if j["Asset_ID"] not in assets or j["Estado"] not in STATES:
            raise ValueError(f"{loc}: revisar Asset_ID y Estado")
        if profiles.get(j["Perfil_ID"], {}).get("Flujo") != flow:
            raise ValueError(f"{loc}: Perfil_ID ausente o incompatible con Flujo")
        pair = (j["Asset_ID"], j["Variante"].casefold())
        if pair in variants:
            raise ValueError(f"{loc}: variante duplicada para el mismo asset")
        variants.add(pair)
        if j["Prioridad"]:
            number(j, "Prioridad", 1, 5)
        deps[key] = links(j, "Depende_de", jobs)
        used.update(links(j, "Referencias", refs))
        if j["Estado"] == "LISTO":
            if flow == "MANUAL" or not (j["Prompt"] or j["Referencias"] or deps[key]):
                raise ValueError(f"{loc}: pedido manual o sin entrada marcado LISTO")
            if flow == "EDICION" and not (j["Prompt"] and (deps[key] or j["Referencias"])):
                raise ValueError(f"{loc}: edición sin instrucción o imagen")
    for graph in (parents, deps):
        try:
            tuple(TopologicalSorter(graph).static_order())
        except CycleError as exc:
            raise ValueError("Ciclo: " + " → ".join(exc.args[1])) from None
    if modular:
        validate_modules(tables)
    files = {}
    for key, ref in refs.items():
        filename = ref["Archivo"]
        path = folder / filename
        if (not FILE.fullmatch(filename) or not path.is_file()
                or path.resolve().parent != folder.resolve() / "entradas"
                or path.is_symlink() or path.stat().st_size == 0):
            raise ValueError(f"{ref['_loc']}: archivo local inválido o ausente")
        if key not in used or filename.lower() in files:
            raise ValueError(f"{ref['_loc']}: referencia sin uso o archivo duplicado")
        files[filename.lower()] = path
    return list(files.values())


def validate_modules(tables):
    versions, anchors, variants, mounts = (tables[k] for k in V2)
    points, occupied, assembled, bases = set(), set(), set(), {}

    def check(row, valid, message):
        if not valid:
            raise ValueError(f"{row['_loc']}: {message}")

    for v in versions.values():
        check(v, v["Asset_ID"] in tables["Assets"], "Asset_ID desconocido")
        check(v, v["Tipo"] in ("BASE", "PIEZA"), "Tipo inválido")
        check(v, v["Estado"] in ("BORRADOR", "APROBADA"), "Estado inválido")
        if v["SHA256"] or v["Estado"] == "APROBADA":
            check(v, re.fullmatch("[0-9a-fA-F]{64}", v["SHA256"]), "SHA256 inválido")
        if v["Rig_ID"]:
            check(v, ID.fullmatch(v["Rig_ID"]), "Rig_ID inválido")
    for a in anchors.values():
        parent = versions.get(a["Version_ID"], {})
        check(a, parent.get("Tipo") == "BASE", "falta versión base")
        check(a, not parent["Rig_ID"] or a["Hueso"], "falta hueso del rig")
        point = a["Version_ID"], a["Punto"].casefold()
        check(a, point not in points, "punto duplicado")
        points.add(point)
    for c in variants.values():
        base = versions.get(c["Base_Version_ID"], {})
        check(c, base.get("Tipo") == "BASE", "Base_Version_ID inválida")
        check(c, c["Estado"] in STATES, "Estado inválido")
        check(c, c["Exportacion"] in ("MODULAR", "ENSAMBLADO", "AMBOS"), "Exportacion inválida")
        check(c, ID.fullmatch(c["Variante_ID"]), "Variante_ID inválida")
        check(c, bases.setdefault(c["Variante_ID"], base["Asset_ID"]) == base["Asset_ID"],
              "cambió la identidad de la base")
        if c["Estado"] == "LISTO":
            check(c, base["Estado"] == "APROBADA", "base sin aprobar")
    for row in mounts.values():
        cid = row["Composicion_ID"]
        check(row, cid in variants, "Composicion_ID desconocida")
        c = variants[cid]
        piece = versions.get(row["Pieza_Version_ID"], {})
        check(row, piece.get("Tipo") == "PIEZA", "falta versión de pieza")
        base = versions[c["Base_Version_ID"]]
        check(row, base["Asset_ID"] != piece["Asset_ID"], "automontaje")
        if c["Estado"] == "LISTO":
            check(row, piece["Estado"] == "APROBADA", "pieza sin aprobar")
        check(row, bool(row["Apoyo_ID"]) == bool(row["Agarre_Apoyo"]), "apoyo incompleto")
        for socket in [row["Anclaje_ID"]] + ([row["Apoyo_ID"]] if row["Apoyo_ID"] else []):
            check(row, anchors.get(socket, {}).get("Version_ID") == c["Base_Version_ID"],
                  "anclaje desconocido o de otra versión")
            check(row, (cid, socket) not in occupied, "anclaje ocupado")
            occupied.add((cid, socket))
        assembled.add(cid)
    if "Animaciones" not in tables:
        for cid, c in variants.items():
            check(c, cid in assembled, "composición sin montajes")
        return

    grips = {cid: set() for cid in variants}
    for row in mounts.values():
        profile = row["Perfil_Agarre"]
        check(row, profile in GRIPS, "Perfil_Agarre ausente o desconocido")
        check(row, profile.endswith("_2H") == bool(row["Apoyo_ID"]), "apoyo incompatible con el perfil")
        check(row, row["Agarre"] != row["Agarre_Apoyo"], "agarres repetidos")
        if profile == "RIFLE_2H":
            check(row, anchors[row["Anclaje_ID"]]["Punto"] == "hand_r" and
                  anchors[row["Apoyo_ID"]]["Punto"] == "hand_l", "se requieren hand_r y hand_l")
        grips[row["Composicion_ID"]].add(profile)

    requested = {cid: set() for cid in variants}
    for row in tables["Animaciones"].values():
        cid, name = row["Composicion_ID"], row["Conjunto_ID"]
        check(row, cid in variants, "composición desconocida")
        check(row, versions[variants[cid]["Base_Version_ID"]]["Rig_ID"], "falta Rig_ID")
        check(row, name in SETS and name not in requested[cid], "conjunto desconocido o repetido")
        check(row, row["Adaptacion"] in ("AUTO", "ORIGINAL"), "adaptación inválida")
        check(row, row["Validar"] in ("SI", "NO") and row["Exportar"] in ("SI", "NO"), "usar SI o NO")
        need = {"HUMANOID_RIFLE": "RIFLE_2H", "HUMANOID_SHIELD": "SHIELD_1H"}.get(name)
        check(row, not need or need in grips[cid], "falta montaje compatible con el conjunto")
        requested[cid].add(name)

    for cid, row in tables["Calidad"].items():
        check(row, cid in variants, "composición desconocida")
        check(row, all(row[k] in ("SI", "NO") for k in ("Geometria", "Agarre", "Animaciones")), "usar SI o NO")
        check(row, row["Reparacion"] in ("AUTO", "MANUAL", "NO"), "reparación inválida")
        check(row, row["Agarre"] == "NO" or cid in assembled, "sin equipo para revisar el agarre")
        check(row, row["Animaciones"] == "NO" or requested[cid], "sin animación que revisar")
    for cid, c in variants.items():
        check(c, cid in assembled or requested[cid], "faltan montajes o movimientos")
        check(c, cid in tables["Calidad"], "falta la fila de Calidad")


def package(tables, files, output):
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        for sheet, fields in columns(tables).items():
            if sheet not in tables:
                continue
            buf = io.StringIO(newline="")
            writer = csv.DictWriter(buf, fields, delimiter=";", extrasaction="ignore")
            writer.writeheader()
            writer.writerows(tables[sheet].values())
            archive.writestr(sheet + ".csv", buf.getvalue().encode("utf-8-sig"))
        for path in files:
            archive.write(path, "entradas/" + path.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("libro", type=Path)
    parser.add_argument("--zip", type=Path, help="Nuevo ZIP. Omitir para solo validar.")
    args = parser.parse_args()
    try:
        tables = read(args.libro)
        files = validate(tables, args.libro.parent)
        if args.zip:
            package(tables, files, args.zip)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(" | ".join(f"{k} {len(v)}" for k, v in tables.items()))
    print("Validación estructural correcta. No se ejecutó ningún pedido.")


if __name__ == "__main__":
    main()
