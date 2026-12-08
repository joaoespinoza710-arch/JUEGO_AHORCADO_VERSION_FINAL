"""Capa de PRESENTACIÓN: todo lo que el jugador ve y escribe.

Aquí están el menú, las pantallas y los mensajes. Las reglas NO están aquí:
cada jugada se le pasa a la clase Partida (logica.py), que responde con un
Resultado, y esta capa solo decide cómo mostrarlo.
"""

import os
import random
import sys

from ahorcado import dibujos
from ahorcado.banco_palabras import DIFICULTADES, BancoPalabras, cargar_banco
from ahorcado.logica import MAX_ERRORES, Partida, Resultado, normalizar

# --- Colores -----------------------------------------------------------------
# Solo se usan en una consola real y si no se desactivaron con NO_COLOR.
USAR_COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ
if USAR_COLOR and os.name == "nt":
    os.system("")  # en Windows, esto activa los colores de la consola

VERDE, ROJO, AMARILLO, CIAN = "92", "91", "93", "96"  # códigos ANSI


def color(texto: str, codigo: str) -> str:
    """Pinta el texto con un color ANSI (si los colores están activos)."""
    if not USAR_COLOR:
        return texto
    return f"\033[{codigo}m{texto}\033[0m"


# Qué mensaje y qué color corresponden a cada Resultado. El diccionario
# reemplaza a una larga cadena de if/elif: el mensaje se busca por su clave.
MENSAJES = {
    Resultado.ACIERTO: (VERDE, "¡Bien! La {jugada} está en la palabra."),
    Resultado.FALLO: (ROJO, "La {jugada} no está. Pierdes una vida."),
    Resultado.PALABRA_CORRECTA: (VERDE, "¡Adivinaste la palabra completa!"),
    Resultado.PALABRA_INCORRECTA: (ROJO, "No es {jugada}. Pierdes una vida."),
    Resultado.REPETIDA: (AMARILLO, "Ya probaste {jugada}. No pierdes vida."),
    Resultado.INVALIDA: (AMARILLO, "Escribe UNA letra o la palabra entera."),
}

INSTRUCCIONES = """
  CÓMO SE JUEGA

  1. Elige una categoría y una dificultad: el juego piensa una palabra.
  2. En cada turno escribe una letra. Si está, aparece en todos sus lugares;
     si no está, pierdes una vida y se dibuja una parte del ahorcado.
  3. Si crees saber la palabra, escríbela completa. Si fallas, pierdes una
     vida.
  4. Las tildes no importan: la A también descubre la Á. La Ñ es una letra
     distinta de la N.
  5. Ganas si descubres la palabra antes de completar el dibujo (6 errores).
  6. Escribe 0 durante la partida para rendirte y volver al menú.
"""


# --- Entrada y salida por la consola -----------------------------------------

def limpiar_pantalla() -> None:
    """Borra la consola para que cada turno se vea como una pantalla nueva."""
    if sys.stdout.isatty():  # solo en una consola real, no en las pruebas
        os.system("cls" if os.name == "nt" else "clear")


def encabezado(subtitulo: str = "") -> None:
    """Limpia la pantalla y muestra el título del juego."""
    limpiar_pantalla()
    print(color(dibujos.TITULO, CIAN))
    if subtitulo:
        print(f"  {subtitulo}\n")


def pedir_numero(pregunta: str, maximo: int) -> int:
    """Repite la pregunta hasta recibir un número entre 1 y maximo."""
    while True:
        respuesta = input(f"\n  {pregunta} (1-{maximo}): ").strip()
        if respuesta.isdecimal() and 1 <= int(respuesta) <= maximo:
            return int(respuesta)
        aviso = f"  Opción no válida: escribe un número del 1 al {maximo}."
        print(color(aviso, AMARILLO))


def elegir(titulo: str, opciones: list[str]) -> str:
    """Muestra una lista numerada y devuelve la opción que se elija."""
    print(f"  {titulo}")
    for numero, opcion in enumerate(opciones, start=1):
        print(f"    {numero}. {opcion}")
    return opciones[pedir_numero("Elige una opción", len(opciones)) - 1]


def preguntar_si_no(pregunta: str) -> bool:
    """True si el jugador responde S o SÍ; False si responde N o NO."""
    while True:
        respuesta = normalizar(input(f"\n  {pregunta} (S/N): "))
        if respuesta in ("S", "SI"):
            return True
        if respuesta in ("N", "NO"):
            return False
        print(color("  Responde S o N.", AMARILLO))


# --- Pantallas del juego -----------------------------------------------------

def mostrar_tablero(partida: Partida, categoria: str, dificultad: str,
                    mensaje: str) -> None:
    """Dibuja un turno: el ahorcado, la palabra, las letras y las vidas."""
    encabezado(f"Categoría: {categoria}   |   Dificultad: {dificultad}")
    print(dibujos.AHORCADO[partida.errores])
    largo = len(partida.palabra)
    print(f"\n  Palabra:   {color(partida.palabra_oculta(), CIAN)}"
          f"   ({largo} letras)")
    print(f"  Aciertos:  {color(' '.join(partida.aciertos()) or '-', VERDE)}")
    print(f"  Fallos:    {color(' '.join(partida.fallos()) or '-', ROJO)}")
    print(f"  Vidas:     {partida.vidas()} de {MAX_ERRORES}")
    print(f"\n  {mensaje}")


def mostrar_final(partida: Partida, categoria: str, dificultad: str) -> None:
    """Pantalla de cierre: muestra si el jugador ganó o perdió."""
    encabezado(f"Categoría: {categoria}   |   Dificultad: {dificultad}")
    if partida.gano():
        print(color(dibujos.SALVADO, VERDE))
        print(color(f"\n  ¡GANASTE! La palabra era {partida.palabra}.", VERDE))
    else:
        print(color(dibujos.AHORCADO[-1], ROJO))
        final = "PERDISTE" if partida.perdio() else "TE RENDISTE"
        print(color(f"\n  {final}. La palabra era {partida.palabra}.", ROJO))
    print(f"  Errores: {partida.errores} de {MAX_ERRORES}")


def mostrar_instrucciones() -> None:
    """Muestra las reglas y espera Enter para volver al menú."""
    encabezado()
    print(INSTRUCCIONES)
    input("  Presiona Enter para volver al menú...")


# --- Flujo del juego ---------------------------------------------------------

def jugar_partida(partida: Partida, categoria: str, dificultad: str) -> bool:
    """Ciclo de UNA partida: mostrar, pedir la jugada y aplicar las reglas.

    Se repite hasta que el jugador gane, pierda o se rinda con 0.
    Devuelve True si ganó.
    """
    mensaje = "Escribe una letra o la palabra completa (0 para rendirte)."
    while not partida.termino():
        mostrar_tablero(partida, categoria, dificultad, mensaje)
        entrada = input("\n  Tu jugada: ")
        if entrada.strip() == "0":
            break  # el jugador se rinde: cuenta como derrota
        resultado = partida.intentar(entrada)
        codigo, plantilla = MENSAJES[resultado]
        mensaje = color(plantilla.format(jugada=normalizar(entrada)), codigo)
    mostrar_final(partida, categoria, dificultad)
    return partida.gano()


def jugar(banco: BancoPalabras, marcador: dict[str, int]) -> None:
    """Pide categoría y dificultad, y juega partidas seguidas.

    Al terminar cada partida pregunta si se quiere otra con las mismas
    opciones; si la respuesta es no, se vuelve al menú principal.
    """
    encabezado("NUEVA PARTIDA")
    elegida = elegir("Categoría:", banco.categorias() + ["Aleatoria"])
    print()
    dificultad = elegir("Dificultad:", list(DIFICULTADES))
    otra_vez = True
    while otra_vez:
        if elegida == "Aleatoria":
            categoria = random.choice(banco.categorias())
        else:
            categoria = elegida
        palabra = banco.elegir_palabra(categoria, dificultad)
        if jugar_partida(Partida(palabra), categoria, dificultad):
            marcador["victorias"] += 1
        else:
            marcador["derrotas"] += 1
        otra_vez = preguntar_si_no("¿Otra partida con las mismas opciones?")


def main() -> None:
    """Punto de entrada: carga las palabras una vez y muestra el menú."""
    banco = cargar_banco()
    marcador = {"victorias": 0, "derrotas": 0}
    try:
        while True:
            encabezado(f"Victorias: {marcador['victorias']}   |   "
                       f"Derrotas: {marcador['derrotas']}")
            if banco.es_respaldo:
                print(color("  Aviso: no se pudo leer datos/palabras.json; "
                            "se usan palabras de respaldo.\n", AMARILLO))
            opcion = elegir("MENÚ PRINCIPAL",
                            ["Jugar", "Instrucciones", "Salir"])
            if opcion == "Jugar":
                jugar(banco, marcador)
            elif opcion == "Instrucciones":
                mostrar_instrucciones()
            else:
                break
    except (KeyboardInterrupt, EOFError):
        print()  # Ctrl+C o fin de la entrada: se sale sin mostrar errores
    print(color("\n  ¡Gracias por jugar! Hasta pronto.\n", CIAN))
