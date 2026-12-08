"""Pruebas de la capa de DATOS: el banco de palabras."""

import json
import tempfile
import unittest
from pathlib import Path

from ahorcado.banco_palabras import (DIFICULTADES, RUTA_BANCO, BancoPalabras,
                                     cargar_banco)
from ahorcado.logica import es_palabra_valida


class PruebasBancoPalabras(unittest.TestCase):

    def test_el_archivo_real_se_carga_completo(self):
        banco = cargar_banco()
        self.assertFalse(banco.es_respaldo)
        for categoria in banco.categorias():
            for dificultad in DIFICULTADES:
                with self.subTest(categoria=categoria, dificultad=dificultad):
                    self.assertTrue(banco.palabras[categoria][dificultad])

    def test_el_archivo_real_no_tiene_palabras_invalidas(self):
        with open(RUTA_BANCO, encoding="utf-8") as archivo:
            datos = json.load(archivo)
        for niveles in datos.values():
            for palabras in niveles.values():
                for palabra in palabras:
                    with self.subTest(palabra=palabra):
                        self.assertTrue(es_palabra_valida(palabra))

    def test_si_falta_el_archivo_usa_el_respaldo(self):
        with tempfile.TemporaryDirectory() as carpeta:
            banco = cargar_banco(Path(carpeta) / "no_existe.json")
        self.assertTrue(banco.es_respaldo)
        self.assertEqual(banco.categorias(), ["General"])

    def test_si_el_json_esta_danado_usa_el_respaldo(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "palabras.json"
            ruta.write_text("{ esto no es JSON", encoding="utf-8")
            self.assertTrue(cargar_banco(ruta).es_respaldo)

    def test_descarta_palabras_invalidas_y_categorias_incompletas(self):
        datos = {
            "Completa": {"Fácil": ["sol", "R2D2", 7],
                         "Normal": ["camión"],
                         "Difícil": ["murciélago"]},
            "Incompleta": {"Fácil": ["gato"]},
        }
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "palabras.json"
            ruta.write_text(json.dumps(datos), encoding="utf-8")
            banco = cargar_banco(ruta)
        self.assertEqual(banco.categorias(), ["Completa"])
        self.assertEqual(banco.palabras["Completa"]["Fácil"], ["SOL"])
        self.assertEqual(banco.palabras["Completa"]["Normal"], ["CAMIÓN"])

    def test_no_repite_palabras_hasta_agotar_la_lista(self):
        lista = ["UNO", "DOS", "TRES"]
        banco = BancoPalabras({"Prueba": {d: lista for d in DIFICULTADES}})
        primeras = [banco.elegir_palabra("Prueba", "Fácil") for _ in lista]
        self.assertCountEqual(primeras, lista)  # salieron las 3, sin repetir
        # Cuando ya salieron todas, la lista vuelve a empezar.
        self.assertIn(banco.elegir_palabra("Prueba", "Fácil"), lista)


if __name__ == "__main__":
    unittest.main()
