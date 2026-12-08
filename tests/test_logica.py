"""Pruebas de la capa de LÓGICA: las reglas del juego.

Ejecutar desde la carpeta del proyecto:  python -m unittest
"""

import unittest

from ahorcado.logica import (MAX_ERRORES, Partida, Resultado,
                             es_palabra_valida, normalizar)


class PruebasNormalizar(unittest.TestCase):

    def test_pasa_a_mayusculas_y_quita_tildes(self):
        self.assertEqual(normalizar("  camión "), "CAMION")

    def test_quita_la_dieresis(self):
        self.assertEqual(normalizar("pingüino"), "PINGUINO")

    def test_respeta_la_enie(self):
        self.assertEqual(normalizar("niño"), "NIÑO")

    def test_une_la_enie_escrita_en_dos_partes(self):
        self.assertEqual(normalizar("ñ"), "Ñ")  # "n" + tilde suelta

    def test_palabras_validas_e_invalidas(self):
        self.assertTrue(es_palabra_valida("Murciélago"))
        for texto in ("", "   ", "R2D2", "hola mundo", "¿qué?"):
            with self.subTest(texto=texto):
                self.assertFalse(es_palabra_valida(texto))


class PruebasPartida(unittest.TestCase):

    def test_letra_correcta_aparece_en_todas_sus_posiciones(self):
        partida = Partida("BANANA")
        self.assertEqual(partida.intentar("a"), Resultado.ACIERTO)
        self.assertEqual(partida.palabra_oculta(), "_ A _ A _ A")
        self.assertEqual(partida.errores, 0)

    def test_letra_sin_tilde_descubre_la_letra_con_tilde(self):
        partida = Partida("Camión")
        partida.intentar("o")
        self.assertEqual(partida.palabra_oculta(), "_ _ _ _ Ó _")

    def test_letra_con_tilde_tambien_sirve(self):
        partida = Partida("CAMIÓN")
        self.assertEqual(partida.intentar("ó"), Resultado.ACIERTO)

    def test_la_n_y_la_enie_son_letras_distintas(self):
        partida = Partida("PIÑA")
        self.assertEqual(partida.intentar("n"), Resultado.FALLO)
        self.assertEqual(partida.intentar("ñ"), Resultado.ACIERTO)

    def test_letra_incorrecta_suma_un_error(self):
        partida = Partida("GATO")
        self.assertEqual(partida.intentar("z"), Resultado.FALLO)
        self.assertEqual(partida.errores, 1)
        self.assertEqual(partida.vidas(), MAX_ERRORES - 1)

    def test_letra_repetida_no_suma_otro_error(self):
        partida = Partida("GATO")
        partida.intentar("z")
        self.assertEqual(partida.intentar("Z"), Resultado.REPETIDA)
        self.assertEqual(partida.errores, 1)

    def test_entradas_invalidas_no_quitan_vidas(self):
        partida = Partida("GATO")
        for entrada in ("", "   ", "7", "?", "aa", "gatos", "g4to"):
            with self.subTest(entrada=entrada):
                self.assertEqual(partida.intentar(entrada), Resultado.INVALIDA)
        self.assertEqual(partida.errores, 0)

    def test_gana_al_descubrir_todas_las_letras(self):
        partida = Partida("OSO")
        partida.intentar("o")
        self.assertFalse(partida.termino())
        partida.intentar("s")
        self.assertTrue(partida.gano())
        self.assertTrue(partida.termino())

    def test_gana_al_arriesgar_la_palabra_aunque_no_ponga_tildes(self):
        partida = Partida("CAMIÓN")
        resultado = partida.intentar("camion")
        self.assertEqual(resultado, Resultado.PALABRA_CORRECTA)
        self.assertTrue(partida.gano())
        self.assertEqual(partida.palabra_oculta(), "C A M I Ó N")

    def test_palabra_incorrecta_quita_una_vida_una_sola_vez(self):
        partida = Partida("GATO")
        resultado = partida.intentar("pato")
        self.assertEqual(resultado, Resultado.PALABRA_INCORRECTA)
        self.assertEqual(partida.intentar("PATO"), Resultado.REPETIDA)
        self.assertEqual(partida.errores, 1)

    def test_pierde_al_llegar_al_maximo_de_errores(self):
        partida = Partida("GATO")
        for letra in "BCDEFH":
            partida.intentar(letra)
        self.assertEqual(partida.errores, MAX_ERRORES)
        self.assertTrue(partida.perdio())
        self.assertFalse(partida.gano())

    def test_aciertos_y_fallos_en_orden_alfabetico(self):
        partida = Partida("NIÑO")
        for letra in "ozñbi":
            partida.intentar(letra)
        self.assertEqual(partida.aciertos(), ["I", "Ñ", "O"])
        self.assertEqual(partida.fallos(), ["B", "Z"])

    def test_no_acepta_una_palabra_secreta_invalida(self):
        with self.assertRaises(ValueError):
            Partida("R2D2")


if __name__ == "__main__":
    unittest.main()
