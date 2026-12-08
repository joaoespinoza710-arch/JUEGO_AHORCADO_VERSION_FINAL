"""Capa de LÓGICA: las reglas del Juego del Ahorcado.

Este módulo no usa print() ni input(): recibe datos, aplica las reglas y
devuelve resultados. Por eso se puede probar de forma automática (carpeta
tests/) y se podría reutilizar con otra interfaz, como una ventana o una web.
"""

import unicodedata
from enum import Enum

ALFABETO = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"  # las 27 letras del español
MAX_ERRORES = 6  # cabeza, tronco, dos brazos y dos piernas


class Resultado(Enum):
    """Las respuestas posibles a cada jugada.

    Una enumeración (Enum) es una lista cerrada de valores con nombre. Si se
    escribe mal uno, Python lo avisa con un error en lugar de fallar en
    silencio, como pasaría con un texto suelto.
    """

    ACIERTO = "acierto"             # la letra está en la palabra
    FALLO = "fallo"                 # la letra no está: suma un error
    PALABRA_CORRECTA = "correcta"   # arriesgó la palabra completa y acertó
    PALABRA_INCORRECTA = "errada"   # arriesgó la palabra y falló: +1 error
    REPETIDA = "repetida"           # ya lo había probado: no cuenta
    INVALIDA = "invalida"           # no es una letra ni una palabra válida


# --- Funciones para comparar textos sin importar las tildes ------------------

def limpiar(texto: str) -> str:
    """Quita los espacios de los extremos y pasa a mayúsculas.

    Ejemplo: "  camión " -> "CAMIÓN". La forma NFC une las letras que algunos
    teclados envían separadas de su tilde ("n" + "~" se convierte en "Ñ").
    """
    return unicodedata.normalize("NFC", texto.strip().upper())


def quitar_tilde(letra: str) -> str:
    """Quita la tilde o la diéresis de UNA letra: "Á" -> "A", "Ü" -> "U".

    La Ñ no se toca, porque en español es una letra distinta de la N.
    """
    if letra == "Ñ":
        return letra
    # NFD separa la letra de su tilde ("Á" -> "A" + "´"); [0] toma la letra.
    return unicodedata.normalize("NFD", letra)[0]


def normalizar(texto: str) -> str:
    """Prepara un texto para COMPARARLO, letra por letra.

    Ejemplos: "Camión" -> "CAMION", "pingüino" -> "PINGUINO", "niño" -> "NIÑO".
    """
    return "".join(quitar_tilde(letra) for letra in limpiar(texto))


def es_palabra_valida(texto: str) -> bool:
    """True si el texto tiene al menos una letra y solo letras del ALFABETO."""
    palabra = normalizar(texto)
    return palabra != "" and all(letra in ALFABETO for letra in palabra)


# --- La partida --------------------------------------------------------------

class Partida:
    """Guarda el estado de UNA partida y aplica las reglas en cada jugada."""

    def __init__(self, palabra: str) -> None:
        if not es_palabra_valida(palabra):
            raise ValueError(f"'{palabra}' no sirve como palabra secreta")
        self.palabra = limpiar(palabra)   # para MOSTRAR, con tildes: CAMIÓN
        self.clave = normalizar(palabra)  # para COMPARAR, sin tildes: CAMION
        # Conjuntos (set): saber si una letra está en uno es inmediato, sin
        # recorrer la palabra letra por letra en cada turno.
        self.letras_palabra = set(self.clave)  # letras distintas que tiene
        self.pendientes = set(self.clave)      # las que faltan por descubrir
        self.letras_usadas: set[str] = set()
        self.palabras_falladas: set[str] = set()
        self.errores = 0

    # --- Jugadas -------------------------------------------------------------

    def intentar(self, entrada: str) -> Resultado:
        """Procesa lo que escribió el jugador: UNA letra o la palabra."""
        jugada = normalizar(entrada)
        if len(jugada) == 1:
            return self._probar_letra(jugada)
        return self._arriesgar_palabra(jugada)

    def _probar_letra(self, letra: str) -> Resultado:
        """Aplica las reglas cuando el jugador escribe UNA letra."""
        if letra not in ALFABETO:
            return Resultado.INVALIDA
        if letra in self.letras_usadas:
            return Resultado.REPETIDA
        self.letras_usadas.add(letra)
        if letra in self.pendientes:
            self.pendientes.remove(letra)
            return Resultado.ACIERTO
        self.errores += 1
        return Resultado.FALLO

    def _arriesgar_palabra(self, palabra: str) -> Resultado:
        """Aplica las reglas cuando el jugador escribe la palabra entera."""
        # Una palabra de otro largo (por ejemplo "aa", escrito por error) se
        # rechaza sin quitar una vida.
        if len(palabra) != len(self.clave) or not es_palabra_valida(palabra):
            return Resultado.INVALIDA
        if palabra in self.palabras_falladas:
            return Resultado.REPETIDA
        if palabra == self.clave:
            self.pendientes.clear()  # se descubren todas las letras
            return Resultado.PALABRA_CORRECTA
        self.palabras_falladas.add(palabra)
        self.errores += 1
        return Resultado.PALABRA_INCORRECTA

    # --- Estado de la partida ------------------------------------------------

    def gano(self) -> bool:
        """Gana cuando ya no queda ninguna letra por descubrir."""
        return len(self.pendientes) == 0

    def perdio(self) -> bool:
        """Pierde al llegar al máximo de errores: el dibujo está completo."""
        return self.errores >= MAX_ERRORES

    def termino(self) -> bool:
        """La partida termina cuando el jugador gana o pierde."""
        return self.gano() or self.perdio()

    def vidas(self) -> int:
        """Errores que todavía puede cometer antes de perder."""
        return MAX_ERRORES - self.errores

    def palabra_oculta(self) -> str:
        """La palabra con "_" en las letras que faltan: "C A _ I Ó _"."""
        casillas = []
        for original, comparable in zip(self.palabra, self.clave):
            if comparable in self.pendientes:
                casillas.append("_")
            else:
                casillas.append(original)
        return " ".join(casillas)

    def aciertos(self) -> list[str]:
        """Letras usadas que SÍ están en la palabra, en orden alfabético."""
        letras = self.letras_usadas & self.letras_palabra  # intersección
        return sorted(letras, key=ALFABETO.index)

    def fallos(self) -> list[str]:
        """Letras usadas que NO están en la palabra, en orden alfabético."""
        letras = self.letras_usadas - self.letras_palabra  # diferencia
        return sorted(letras, key=ALFABETO.index)
