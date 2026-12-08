# Juego del Ahorcado

Juego del Ahorcado para la consola, escrito en **Python 3**. Es el proyecto integrador de la asignatura *Lógica de la programación*: «El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas».

| | |
|---|---|
| **Institución** | Universidad Internacional del Ecuador |
| **Asignatura** | Lógica de la programación |
| **Integrantes** | Ayrton Joao Chiliquinga Maceira |
| **Docente** | Lilian Marlene Aman Ramos |
| **Fecha** | 8 de diciembre de 2026 |
| **Estado** | Versión final |

## Objetivo del sistema

Ofrecer un juego del ahorcado en español que funcione sin internet, en cualquier computadora con Python, para practicar vocabulario y ortografía (tildes y Ñ) de forma entretenida. El proyecto aplica lo visto en la asignatura: estructuras de control, funciones, organización del código, pruebas y control de versiones.

## Funcionalidades

- **Menú principal** con Jugar, Instrucciones y Salir, y un **marcador** de victorias y derrotas de la sesión.
- **5 categorías** (Animales, Frutas, Países, Tecnología y Ecuador) y una opción **Aleatoria**.
- **3 dificultades** (Fácil, Normal y Difícil), cada una con su propia lista de palabras.
- **Banco de 150 palabras** en `datos/palabras.json`: se pueden agregar o quitar palabras sin tocar el código. Si el archivo falta o está dañado, el juego usa un banco de respaldo y sigue funcionando.
- **Tildes, diéresis y Ñ**: la A descubre también la Á, la U descubre la Ü, y la Ñ es una letra distinta de la N.
- **Arriesgar la palabra completa**, con o sin tildes. Si no es la palabra, se pierde una vida.
- **Dibujo del ahorcado** en 6 etapas: se pierde al completarlo.
- Las **letras repetidas** y las **entradas inválidas** (números, símbolos, texto vacío) no quitan vidas: el juego avisa y vuelve a pedir la jugada.
- **Sin palabras repetidas** en la misma sesión, hasta agotar la lista.
- **Jugar otra vez** con las mismas opciones, **rendirse** con 0 y salir con Ctrl+C sin mensajes de error.
- **Colores** en la consola; se desactivan solos si la consola no los admite (o con la variable `NO_COLOR`).
- **30 pruebas automáticas** con `unittest`.

## Cómo jugar

```bash
python main.py        # en Windows también: py main.py
```

Necesita Python 3.9 o más nuevo y solo usa la biblioteca estándar, así que no hay que instalar nada más. Probado con Python 3.9, 3.10, 3.11, 3.12 y 3.13.

1. Elige **Jugar**, una categoría y una dificultad.
2. Escribe una letra y presiona Enter. Si está en la palabra, aparece en todas sus posiciones; si no está, pierdes una vida.
3. Si crees saber la palabra, escríbela completa.
4. Ganas si descubres la palabra antes de cometer 6 errores.

```text
  Categoría: Ecuador   |   Dificultad: Normal

      +---+
      |   |
      O   |
          |
          |
          |
    =========

  Palabra:   _ _ _ _ Á _   (6 letras)
  Aciertos:  A
  Fallos:    E
  Vidas:     5 de 6

  ¡Bien! La A está en la palabra.

  Tu jugada:
```

## Pruebas automáticas

```bash
python -m unittest
```

| Archivo | Pruebas | Qué revisa |
|---|---|---|
| `tests/test_logica.py` | 18 | Reglas: aciertos, fallos, repetidas, inválidas, tildes, Ñ, ganar y perder. |
| `tests/test_banco_palabras.py` | 6 | Lectura del JSON, banco de respaldo y que no se repitan palabras. |
| `tests/test_interfaz.py` | 6 | Partidas completas con el teclado simulado, el menú y Ctrl+C. |

## Cómo está hecho

El código está organizado en **tres capas**, cada una en su propio archivo:

```text
juego-del-ahorcado/
├── main.py                    # punto de entrada: python main.py
├── ahorcado/
│   ├── banco_palabras.py      # capa de DATOS: lee datos/palabras.json
│   ├── logica.py              # capa de LÓGICA: las reglas (sin print ni input)
│   ├── interfaz.py            # capa de PRESENTACIÓN: menú, pantallas y mensajes
│   └── dibujos.py             # arte ASCII: título y etapas del ahorcado
├── datos/
│   └── palabras.json          # 150 palabras por categoría y dificultad
├── tests/                     # 30 pruebas automáticas (unittest)
├── docs/
│   ├── video/                 # video explicativo del código y su guion
│   ├── diseno_unidad1.pdf     # diseño de la Unidad 1
│   └── bitacora_de_desarrollo.md
└── diagramas/                 # diagrama de flujo en RAPTOR de la primera versión
```

| Capa | Archivo | Qué hace |
|---|---|---|
| Datos | `banco_palabras.py` | `cargar_banco()` lee el JSON una sola vez (con `with` y `try/except`) y `elegir_palabra()` elige una palabra al azar sin repetir. |
| Lógica | `logica.py` | `normalizar()` quita las tildes sin tocar la Ñ. La clase `Partida` guarda el estado de la partida e `intentar()` aplica las reglas y devuelve un `Resultado`. |
| Presentación | `interfaz.py` | `main()` muestra el menú, `jugar_partida()` repite los turnos y el diccionario `MENSAJES` convierte cada `Resultado` en un texto con color. |

La capa de lógica no imprime nada ni lee el teclado. Por eso se puede probar de forma automática y se podría usar con otra interfaz (una ventana, una página web o una app) sin cambiar las reglas.

### Estructuras de control

- **Condicionales** (`if / elif / else`): validar cada jugada, decidir si es acierto o fallo, elegir la opción del menú y decidir si se ganó o se perdió.
- **Repetitivas**: `while` para el menú, para cada partida y para las preguntas que se repiten hasta recibir una respuesta válida; `for` para recorrer la palabra, las opciones y las letras.
- **Manejo de errores** (`try / except`): para el archivo de palabras y para salir con Ctrl+C.

### Eficiencia

- Las letras se guardan en **conjuntos** (`set`): saber si una letra ya se usó o si está en la palabra es inmediato, sin recorrer listas.
- La palabra secreta se **normaliza una sola vez**, al empezar la partida, y no en cada turno.
- El banco de palabras se **lee una sola vez**, al iniciar el programa.

## Herramientas

| Herramienta | Para qué se usa |
|---|---|
| Python 3 | Lenguaje del juego. Solo biblioteca estándar: `random`, `json`, `unicodedata`, `pathlib`, `enum` y `unittest`. |
| Visual Studio Code + extensión *Python* | Editar, ejecutar y probar el código. |
| Git y GitHub | Control de versiones y entrega del proyecto. |
| RAPTOR | Diagrama de flujo de la primera versión (`diagramas/`). |

## Relación con el impacto de la tecnología

Las nuevas tecnologías cambiaron la forma de aprender: un juego puede reforzar la ortografía y el vocabulario mientras entretiene. Este proyecto lleva esa idea a algo pequeño y accesible: funciona sin internet, en computadoras sencillas y en español, con tildes, Ñ y palabras de nuestro país. Al separar las reglas de la pantalla, la misma lógica podría llegar más adelante a una versión web o móvil sin reescribir el juego. Las pruebas automáticas y el código ordenado muestran además el lado responsable del desarrollo: un software que se puede comprobar, entender y mejorar.

**Limitaciones:** es un juego de consola para una sola persona, el marcador se reinicia al cerrar el programa y el banco tiene 150 palabras (se amplía editando el JSON).

## Video

[`docs/video/explicacion_del_codigo.mp4`](docs/video/explicacion_del_codigo.mp4) (5:12, con narración) muestra el juego funcionando y explica el código parte por parte. El guion de la narración, con el tiempo en que aparece cada parte, está en [`docs/video/guion.md`](docs/video/guion.md).

## Avance por pasos

- [x] **Paso 1.** Repositorio y entorno; primera versión jugable con una lista fija de palabras; diagrama de flujo en RAPTOR.
- [x] **Paso 2 (versión final).** Menú, categorías y dificultad, banco de palabras en un archivo, tildes y Ñ, arriesgar la palabra completa, dibujo del ahorcado, instrucciones, jugar de nuevo y salir; código organizado en capas, con 30 pruebas automáticas y un video explicativo.

Las decisiones de desarrollo y las fuentes consultadas están en [`docs/bitacora_de_desarrollo.md`](docs/bitacora_de_desarrollo.md).
#   J U E G O _ A H O R C A D O _ V E R S I O N _ F I N A L  
 