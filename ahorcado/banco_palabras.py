"""Capa de DATOS: el banco de palabras del juego.

Las palabras están en el archivo datos/palabras.json, ordenadas por categoría
y dificultad. Para agregar o quitar palabras no hace falta tocar el código:
basta con editar ese archivo.
"""

import json
import random
from pathlib import Path

from ahorcado.logica import es_palabra_valida, limpiar

# Tipo de dato del banco: {categoría: {dificultad: [palabras]}}
Banco = dict[str, dict[str, list[str]]]

# La ruta se arma desde la ubicación de este archivo, así el juego encuentra
# las palabras aunque se ejecute desde otra carpeta.
RUTA_BANCO = Path(__file__).resolve().parent.parent / "datos" / "palabras.json"

DIFICULTADES = ("Fácil", "Normal", "Difícil")

# Palabras de respaldo: se usan si el archivo falta o está dañado, para que el
# juego siga funcionando de todas formas.
BANCO_RESPALDO: Banco = {
    "General": {
        "Fácil": ["GATO", "CASA", "LIBRO"],
        "Normal": ["ESCUELA", "MANZANA", "ECUADOR"],
        "Difícil": ["COMPUTADORA", "MURCIÉLAGO", "PROGRAMACIÓN"],
    }
}


class BancoPalabras:
    """Guarda las palabras en memoria y entrega una al azar, sin repetir."""

    def __init__(self, palabras: Banco, es_respaldo: bool = False) -> None:
        self.palabras = palabras
        self.es_respaldo = es_respaldo       # True si no se leyó el archivo
        self._ya_salieron: set[str] = set()  # palabras jugadas en la sesión

    def categorias(self) -> list[str]:
        """Nombres de las categorías, en el mismo orden que en el archivo."""
        return list(self.palabras)

    def elegir_palabra(self, categoria: str, dificultad: str) -> str:
        """Elige al azar una palabra que todavía no haya salido."""
        lista = self.palabras[categoria][dificultad]
        disponibles = [p for p in lista if p not in self._ya_salieron]
        if not disponibles:  # ya salieron todas: se empieza otra vuelta
            self._ya_salieron.difference_update(lista)
            disponibles = lista
        palabra = random.choice(disponibles)
        self._ya_salieron.add(palabra)
        return palabra


def cargar_banco(ruta: Path = RUTA_BANCO) -> BancoPalabras:
    """Lee el archivo JSON una sola vez. Si algo falla, usa el respaldo."""
    try:
        with open(ruta, encoding="utf-8") as archivo:
            datos = json.load(archivo)
        palabras = _filtrar_palabras(datos)
    except (OSError, ValueError, AttributeError, TypeError):
        # OSError: el archivo no existe o no se puede abrir.
        # ValueError: el JSON está mal escrito o no tiene palabras útiles.
        # AttributeError, TypeError: el JSON no tiene la forma esperada.
        return BancoPalabras(BANCO_RESPALDO, es_respaldo=True)
    return BancoPalabras(palabras)


def _filtrar_palabras(datos: dict) -> Banco:
    """Revisa el contenido del JSON y se queda solo con las palabras válidas.

    Una categoría se usa solo si tiene palabras en las tres dificultades.
    """
    banco: Banco = {}
    for categoria, niveles in datos.items():
        listas = {}
        for dificultad in DIFICULTADES:
            listas[dificultad] = [
                limpiar(palabra)
                for palabra in niveles.get(dificultad, [])
                if isinstance(palabra, str) and es_palabra_valida(palabra)
            ]
        if all(listas.values()):  # ninguna de las tres listas está vacía
            banco[categoria] = listas
    if not banco:
        raise ValueError("El banco no tiene ninguna categoría completa")
    return banco
