import csv
import io
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from openpyxl import load_workbook

from lote_assets import HEADERS, package, read, validate

TEMPLATE = Path(__file__).resolve().parents[1] / 'standards/game-development/plantilla-assets-v1.xlsx'


class TestBatch(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.file = self.root / "demo.xlsx"
        self.book = load_workbook(TEMPLATE)
        self.book["Proyecto"].append([])  # blank rows are ignored
        for c, value in enumerate(["1", "DEMO", "Estación", "L01"], 1):
            self.book["Proyecto"].cell(2, c, value)
        self.book["Assets"].append(["EX01-X", "Mochila", "Equipo"])
        for uid, variant, flow, profile, dep in [
            ("BASE", "Base 3D", "REFERENCIA_3D", "OBJETO_3D", ""),
            ("ICO", "Icono", "IMAGEN_2D", "ICONO_64", "EX01-X-BASE"),
            ("LAT", "Perfil", "GUIA_VISUAL", "VISTA", "EX01-X-BASE"),
        ]:
            self.book["Pedidos"].append(["EX01-X-" + uid, "EX01-X", variant, flow,
                                         profile, "BORRADOR", None, dep, None, 'Prueba; "á"\ndos'])

    def tables(self):
        self.book.save(self.file)
        return read(self.file)

    def test_roundtrip(self):
        data = self.tables()
        self.assertEqual(len(data["Pedidos"]), 3)
        self.assertEqual(len(data["Assets"]), 1)
        out = self.root / "demo.zip"
        package(data, validate(data, self.root), out)
        with ZipFile(out) as z:
            self.assertEqual(z.namelist(), [k + ".csv" for k in HEADERS])
            rows = list(csv.DictReader(io.StringIO(z.read("Pedidos.csv").decode("utf-8-sig")), delimiter=";"))
            self.assertEqual(rows[0]["Prompt"], 'Prueba; "á"\ndos')

    def test_image(self):
        self.book["Referencias"].append(["GUIA01", "entradas/mochila.png", "propia", "autorizada"])
        self.book["Pedidos"]["I2"] = "GUIA01"
        data = self.tables()
        with self.assertRaises(ValueError):
            validate(data, self.root)
        image = self.root / "entradas/mochila.png"
        image.parent.mkdir()
        image.write_bytes(b"fixture")
        self.assertEqual(validate(data, self.root), [image])
        data["Referencias"]["GUIA01"]["Archivo"] = "../mochila.png"
        with self.assertRaises(ValueError):
            validate(data, self.root)

    def test_invalid(self):
        for cell, value in [("H2", "EX01-X-ICO"), ("A3", "EX01-X-BASE"),
                            ("E3", "OBJETO_3D"), ("H4", "UNKNOWN"), ("J2", "=1+1"),
                            ("G2", 0), ("B3", "MISSING"), ("F3", "APROBADO")]:
            with self.subTest(cell=cell, value=value):
                target = self.book["Pedidos"][cell]
                old = target.value
                target.value = value
                with self.assertRaises(ValueError):
                    validate(self.tables(), self.root)
                target.value = old


class ModularBatch(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.file = self.root / "mod.xlsx"
        self.book = load_workbook(TEMPLATE.with_name("plantilla-assets-v2.xlsx"))
        for col, val in enumerate(["DEMO", "Estación", "L01"], 2):
            self.book["Proyecto"].cell(2, col, val)
        for asset, label, version, kind in [
            ("HEROE", "Explorador", "HER-R1", "BASE"),
            ("LINTERNA", "Linterna", "LUZ-R1", "PIEZA"),
            ("ESCUDO", "Escudo", "ESC-R1", "PIEZA"),
        ]:
            self.book["Assets"].append([asset, label, "Personaje" if kind == "BASE" else "Equipo"])
            self.book["Versiones"].append([version, asset, kind, "BORRADOR"])
        self.book["Anclajes"].append(["DER", "HER-R1", "hand_r", "Hand.R"])
        self.book["Anclajes"].append(["IZQ", "HER-R1", "hand_l", "Hand.L"])
        self.book["Composiciones"].append(["EXPL-R1","EXPL","HER-R1","BORRADOR","AMBOS"])
        self.book["Montajes"].append(["M01","EXPL-R1","LUZ-R1","DER","grip"])
        self.book["Montajes"].append(["M02","EXPL-R1","ESC-R1","IZQ","handle"])

    def tables(self):
        self.book.save(self.file)
        return read(self.file)

    def test_no_generation(self):
        data = self.tables()
        out = self.root / "demo.zip"
        package(data, validate(data, self.root), out)
        with ZipFile(out) as z:
            self.assertEqual(len(z.namelist()), 10)
            self.assertEqual(len(z.read("Pedidos.csv").splitlines()), 1)
            self.assertEqual(len(z.read("Montajes.csv").splitlines()), 3)
        data["Composiciones"]["EXPL-R1"]["Estado"] = "LISTO"
        for v in data["Versiones"].values():
            v.update(Estado="APROBADA", SHA256="a"*64)
        validate(data, self.root)
        data["Versiones"]["ESC-R1"]["Estado"] = "BORRADOR"
        with self.assertRaisesRegex(ValueError, "pieza sin aprobar"):
            validate(data, self.root)

    def test_conflicts(self):
        data = self.tables()
        for table, key, field, value in [
            ("Anclajes","DER","Punto","HAND_L"), ("Composiciones","EXPL-R1","Estado","LISTO"),
            ("Versiones","HER-R1","Estado","APROBADA"), ("Montajes","M02","Anclaje_ID","DER"),
            ("Montajes","M02","Apoyo_ID","IZQ"), ("Montajes","M02","Pieza_Version_ID","HER-R1"),
            ("Composiciones","EXPL-R1","Base_Version_ID","LATEST"),
            ("Proyecto","DEMO","Version_Formato","1"),
        ]:
            row = data[table][key]
            prev = row[field]
            row[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate(data, self.root)
            row[field] = prev

    def test_two_hands(self):
        data = self.tables()
        data["Montajes"]["M01"].update(Apoyo_ID="IZQ", Agarre_Apoyo="support")
        with self.assertRaisesRegex(ValueError, "ocupado"):
            validate(data, self.root)
        del data["Montajes"]["M02"]
        validate(data, self.root)

    def test_simple_v2(self):
        for sheet in ["Composiciones", "Montajes", "Anclajes", "Versiones"]:
            self.book[sheet].delete_rows(2, 8)
        self.book["Pedidos"].append(["P1","HEROE","Base","REFERENCIA_3D","OBJETO_3D","BORRADOR"])
        validate(self.tables(), self.root)
        del self.book["Anclajes"]
        with self.assertRaisesRegex(ValueError, "Anclajes"):
            self.tables()


class AnimatedBatch(unittest.TestCase):
    def test_demo(self):
        example = TEMPLATE.with_name("ejemplo-animaciones-v3.xlsx")
        data = read(example)
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "demo.zip"
            package(data, validate(data, Path(tmp)), out)
            with ZipFile(out) as z:
                self.assertEqual(len(z.namelist()), 12)
                self.assertEqual(len(z.read("Animaciones.csv").splitlines()), 5)
                self.assertEqual(len(z.read("Pedidos.csv").splitlines()), 1)
        for sheet, key, field, invalid in [
            ("Animaciones","A1","Conjunto_ID","DESCONOCIDO"),
            ("Montajes","M1","Perfil_Agarre","CUSTOM_1H"),
            ("Calidad","C03","Agarre","SI"),
            ("Calidad","C01","Reparacion","APROBADA"),
        ]:
            data = read(example)
            data[sheet][key][field] = invalid
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate(data, example.parent)
