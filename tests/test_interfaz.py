"""Pruebas de la capa de PRESENTACIÓN: se simula el teclado del jugador.

unittest.mock.patch reemplaza input() por una lista de respuestas, y
redirect_stdout guarda lo que el juego imprime para poder revisarlo.
"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from ahorcado import interfaz
from ahorcado.banco_palabras import DIFICULTADES, BancoPalabras
from ahorcado.logica import Partida


def ejecutar_con_teclado(funcion, respuestas, *argumentos):
    """Ejecuta una función del juego como si un jugador escribiera.

    Devuelve lo que retorna la función y todo el texto que imprimió.
    """
    pantalla = io.StringIO()
    with patch("builtins.input", side_effect=respuestas), \
            redirect_stdout(pantalla):
        resultado = funcion(*argumentos)
    return resultado, pantalla.getvalue()


class PruebasInterfaz(unittest.TestCase):

    def test_partida_ganada_letra_por_letra(self):
        partida = Partida("SOL")
        gano, pantalla = ejecutar_con_teclado(
            interfaz.jugar_partida, ["s", "x", "o", "l"],
            partida, "Prueba", "Fácil")
        self.assertTrue(gano)
        self.assertEqual(partida.errores, 1)
        self.assertIn("La X no está", pantalla)
        self.assertIn("¡GANASTE! La palabra era SOL.", pantalla)

    def test_rendirse_cuenta_como_derrota(self):
        gano, pantalla = ejecutar_con_teclado(
            interfaz.jugar_partida, ["0"], Partida("SOL"), "Prueba", "Fácil")
        self.assertFalse(gano)
        self.assertIn("TE RENDISTE. La palabra era SOL.", pantalla)

    def test_seis_errores_pierden_la_partida(self):
        gano, pantalla = ejecutar_con_teclado(
            interfaz.jugar_partida, list("abcdef"),
            Partida("SOL"), "Prueba", "Fácil")
        self.assertFalse(gano)
        self.assertIn("PERDISTE. La palabra era SOL.", pantalla)

    def test_partida_completa_desde_el_menu(self):
        banco = BancoPalabras({"Prueba": {d: ["SOL"] for d in DIFICULTADES}})
        teclas = ["1", "1", "1",       # Jugar, categoría Prueba, Fácil
                  "sol",               # arriesga la palabra completa
                  "n",                 # no quiere otra partida
                  "3"]                 # Salir
        with patch("ahorcado.interfaz.cargar_banco", return_value=banco):
            _, pantalla = ejecutar_con_teclado(interfaz.main, teclas)
        self.assertIn("¡GANASTE! La palabra era SOL.", pantalla)
        self.assertIn("Victorias: 1   |   Derrotas: 0", pantalla)
        self.assertIn("Hasta pronto", pantalla)

    def test_menu_rechaza_opciones_invalidas_y_muestra_instrucciones(self):
        teclas = ["9", "x",  # dos opciones inválidas
                  "2", "",   # Instrucciones y Enter para volver
                  "3"]       # Salir
        _, pantalla = ejecutar_con_teclado(interfaz.main, teclas)
        self.assertIn("Opción no válida", pantalla)
        self.assertIn("CÓMO SE JUEGA", pantalla)
        self.assertIn("Hasta pronto", pantalla)

    def test_ctrl_c_cierra_el_juego_sin_errores(self):
        _, pantalla = ejecutar_con_teclado(interfaz.main, KeyboardInterrupt)
        self.assertIn("Hasta pronto", pantalla)


if __name__ == "__main__":
    unittest.main()
