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
