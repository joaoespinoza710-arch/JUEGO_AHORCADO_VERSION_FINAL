# Guion del video: explicación del código

Video: `explicacion_del_codigo.mp4` · duración **5:12** · narración de Ayrton Chiliquinga.

Cada tiempo indica cuándo aparece esa parte en el video. La narración sigue este guion.

## 1. Portada (0:00 – 0:15)

| Tiempo | Lo que dices |
|---|---|
| 0:00 | Hola, soy Ayrton Chiliquinga. Les presento el código de la versión final del Juego del Ahorcado, mi proyecto integrador de Lógica de la programación. |
| 0:09 | Es un juego en español para practicar vocabulario y ortografía, en cualquier computadora con Python. |

## 2. El juego funcionando (0:15 – 1:02)

| Tiempo | Lo que dices |
|---|---|
| 0:15 | Así funciona. Al iniciar aparece el menú principal con el marcador de la sesión. |
| 0:20 | Elijo Jugar y después una de las cinco categorías; en este caso, Ecuador. |
| 0:26 | Luego la dificultad: fácil, normal o difícil. |
| 0:29 | El tablero muestra la horca, la palabra oculta, los aciertos, los fallos y las vidas. |
| 0:35 | Si la letra no está, pierdo una vida y se dibuja una parte del ahorcado. |
| 0:39 | Si está, aparece en todos sus lugares, sin importar las tildes: la A descubre la Á. |
| 0:46 | Una letra repetida o un número no quitan vidas; el juego solo avisa. |
| 0:52 | Si ya sé la palabra, la escribo completa, aunque sea sin tilde, y gano. |
| 0:59 | Y el marcador suma la victoria. |

## 3. Estructura del código (1:02 – 1:31)

| Tiempo | Lo que dices |
|---|---|
| 1:02 | El código está organizado en tres capas, cada una en su propio archivo. |
| 1:07 | `banco_palabras` es la capa de datos: lee las palabras del archivo JSON. |
| 1:14 | `logica` tiene las reglas; no imprime nada ni lee el teclado. |
| 1:19 | `interfaz` es la presentación: el menú, las pantallas y los mensajes. |
| 1:23 | `main.py` solo arranca el juego, y `tests` guarda las pruebas. |

## 4. datos/palabras.json (1:31 – 1:41)

| Tiempo | Lo que dices |
|---|---|
| 1:31 | Las ciento cincuenta palabras están en este archivo JSON, por categoría y dificultad. Para agregar palabras no hay que tocar el código. |

## 5. banco_palabras.py · cargar_banco (1:41 – 1:59)

| Tiempo | Lo que dices |
|---|---|
| 1:41 | La función `cargar_banco` lee el archivo una sola vez, al iniciar. Con `with`, el archivo se cierra solo, aunque ocurra un error. |
| 1:50 | Y con `try` y `except`, si el archivo falta o está dañado, se usa un banco de respaldo y el juego sigue funcionando. |

## 6. banco_palabras.py · elegir_palabra (1:59 – 2:18)

| Tiempo | Lo que dices |
|---|---|
| 1:59 | `elegir_palabra` arma la lista de las que todavía no han salido, y si ya salieron todas, la reinicia. |
| 2:08 | Después escoge una al azar con `random.choice` y la anota, para no repetir palabras. |

## 7. logica.py · tildes y Ñ (2:18 – 2:47)

| Tiempo | Lo que dices |
|---|---|
| 2:18 | `ALFABETO` tiene las veintisiete letras del español, y `MAX_ERRORES` vale seis, una por cada parte del dibujo. |
| 2:27 | `quitar_tilde` usa `unicodedata` para separar la letra de su tilde. La Ñ no se toca, porque es otra letra. |
| 2:39 | `normalizar` convierte camión en CAMION, pero niño sigue siendo NIÑO. |

## 8. logica.py · clase Partida (2:47 – 3:08)

| Tiempo | Lo que dices |
|---|---|
| 2:47 | La clase `Partida` guarda el estado de una partida: `palabra`, para mostrar con tildes, y `clave`, para comparar sin ellas. |
| 2:57 | Las letras se guardan en conjuntos: saber si una letra está en uno es inmediato, sin recorrer la palabra en cada turno. |

## 9. logica.py · intentar (3:08 – 3:33)

| Tiempo | Lo que dices |
|---|---|
| 3:08 | `intentar` recibe la jugada: si es una letra, la prueba como letra; si no, como palabra completa. |
| 3:16 | Probar una letra es una cadena de condicionales: si no es letra, es inválida; si ya se usó, repetida; si está pendiente, acierto; si no, suma un error. |
| 3:29 | Cada caso devuelve un `Resultado`, una enumeración. |

## 10. logica.py · gano, perdio y palabra_oculta (3:33 – 3:50)

| Tiempo | Lo que dices |
|---|---|
| 3:33 | `gano` y `perdio` deciden el final: se gana cuando no quedan letras pendientes y se pierde al llegar a seis errores. |
| 3:42 | Y `palabra_oculta` usa un ciclo `for` que pone un guion bajo en cada letra que falta. |

## 11. interfaz.py · jugar_partida (3:50 – 4:13)

| Tiempo | Lo que dices |
|---|---|
| 3:50 | En la `interfaz`, `jugar_partida` es el ciclo principal: mientras la partida no termine, muestra el tablero y pide una jugada. |
| 4:02 | Con cero, el jugador se rinde y `break` corta el ciclo. |
| 4:07 | Si no, la jugada pasa a la lógica con `intentar`, y el resultado decide el mensaje. |

## 12. interfaz.py · MENSAJES (4:13 – 4:21)

| Tiempo | Lo que dices |
|---|---|
| 4:13 | Los mensajes salen de este diccionario: cada `Resultado` tiene su color y su texto, sin una larga cadena de `if` y `elif`. |

## 13. interfaz.py · main (4:21 – 4:36)

| Tiempo | Lo que dices |
|---|---|
| 4:21 | `main` carga las palabras una vez y muestra el menú con un ciclo `while` hasta elegir Salir. |
| 4:28 | `if` y `elif` deciden cada opción, y `try` y `except` permiten cerrar con Control C sin errores. |

## 14. Pruebas automáticas (4:36 – 4:52)

| Tiempo | Lo que dices |
|---|---|
| 4:36 | Hay treinta pruebas automáticas con `unittest`; algunas simulan el teclado y juegan partidas completas. |
| 4:43 | Todas pasan. Usé Python, Visual Studio Code, y Git con GitHub para el control de versiones. |

## 15. Impacto y cierre (4:52 – 5:12)

| Tiempo | Lo que dices |
|---|---|
| 4:52 | Este proyecto muestra cómo la tecnología puede enseñar jugando: ortografía y vocabulario, incluso de nuestro país, sin internet. |
| 5:01 | Y como el código está separado en capas, puede crecer, por ejemplo a una versión web, sin cambiar sus reglas. Gracias por su atención. |
