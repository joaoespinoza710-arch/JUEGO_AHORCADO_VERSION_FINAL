"""Juego del Ahorcado - versión final.

Para jugar:              python main.py     (en Windows también: py main.py)
Para correr las pruebas: python -m unittest

Este archivo solo arranca el juego. El código está en la carpeta ahorcado/,
organizado en tres capas: datos, lógica y presentación.
"""

from ahorcado.interfaz import main

# El juego empieza solo cuando se ejecuta este archivo (no al importarlo).
if __name__ == "__main__":
    main()
