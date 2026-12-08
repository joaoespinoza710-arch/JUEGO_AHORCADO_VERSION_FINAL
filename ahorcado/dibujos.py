r"""Dibujos en arte ASCII: el título del juego y las etapas del ahorcado.

Solo se usan caracteres ASCII para que se vean bien en cualquier consola,
también en la de Windows. Las cadenas que empiezan con r (cadenas "raw")
muestran la barra invertida \ tal cual, sin tratarla como un carácter
especial.
"""

TITULO = r"""
     _    _   _  ___  ____   ____    _    ____   ___
    / \  | | | |/ _ \|  _ \ / ___|  / \  |  _ \ / _ \
   / _ \ | |_| | | | | |_) | |     / _ \ | | | | | | |
  / ___ \|  _  | |_| |  _ <| |___ / ___ \| |_| | |_| |
 /_/   \_\_| |_|\___/|_| \_\\____/_/   \_\____/ \___/
"""

# AHORCADO[n] es el dibujo con n errores: de 0 (solo la horca) a 6 (completo).
AHORCADO = (
    r"""
      +---+
      |   |
          |
          |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
          |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========""",
)

# Dibujo de la victoria: la horca quedó vacía y el jugador celebra.
SALVADO = r"""
      +---+
      |   |
          |      \O/
          |       |
          |      / \
          |
    ========="""
