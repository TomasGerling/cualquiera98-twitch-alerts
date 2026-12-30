# Casa del árbol · Gaming

**Beta 1 · 30 de diciembre de 2026.** Primera versión probada por Tomás en StreamElements. Esta carpeta conserva el código instalado y la demo que se usó para copiarlo. No requiere cámara para la prueba.

[Abrir el simulador](https://tomasgerling.github.io/cualquiera98-twitch-alerts/streamelements/casa-del-arbol/) · [HTML](widget.html) · [CSS](widget.css) · [JavaScript](widget.js)

**Probá acá primero.** Tocá «Mensaje de Nico» dos veces para comprobar el saludo único. Cambiá de esquina durante un disfraz. «Ver las cuatro» muestra la salida completa que se recorta en OBS. Son eventos simulados y la cámara es transparente.

## Qué sucede durante el directo

| Tiempo | Cambio acumulativo |
|---|---|
| Inicio | Madera, plataforma, gema y brotes |
| 15 min | Enredaderas |
| 30 min | Flores |
| 1 h | Hongos |
| 1 h 30 min | Luciérnagas |
| 2 h en adelante | Farol encendido |

El monito usa los sprites de V4. Saluda la primera vez que alguien escribe durante la sesión, reconoce visitas habituales, se duerme tras tres minutos de silencio y conserva las animaciones espontáneas. El marco y la mascota reaccionan sin reproducir audio.

| Evento | Disfraz que puede aparecer después | Gesto |
|---|---|---|
| Follow | Tabernero | Brinda y se mancha con espuma |
| Sub | Rey | Saluda y se le cae la corona |
| Resub | Escribano | Escribe y se mancha con tinta |
| Bits | Herrero | Golpea una gema |
| Raid | Guardia | Vigila y se duerme |
| Subs regaladas | Mago | Conjura una bota |
| Donación | Sin disfraz asignado | Recoge monedas |

Los disfraces también aparecen espontáneamente cada 15 a 30 minutos. Un evento compatible puede inspirar un disfraz entre uno y tres minutos después. Otros eventos o saludos pueden cambiar o interrumpir esa secuencia.

## Instalación en una escena de prueba

1. En StreamElements creá un overlay independiente con resolución personalizada de **1280 × 960**. Agregá un Custom Widget del mismo tamaño en X 0, Y 0. Reemplazá HTML, CSS y JS usando los botones de código de la demo. Guardá el overlay y copiá su URL privada.

2. En OBS agregá una fuente de navegador de 1280 × 960 con esa URL. Dejá desactivadas las opciones para cerrar la fuente cuando no sea visible y actualizarla al activar la escena. En las otras escenas usá **Agregar existente**. Evitá combinar esta prueba con la fuente del monito anterior en la misma escena.

3. En cada escena de 1920 × 1080, abrí Transformar → Editar transformación. Usá alineación superior izquierda y escala 1:1. Recortá en esa ventana para que cada escena conserve sus propios valores. El orden de recorte de la tabla es izquierda, arriba, derecha, abajo.

| Escena | Recorte en px | Posición del marco X, Y | Cámara X, Y | Espejo de cámara |
|---|---|---|---|---|
| Arriba izquierda | 0, 0, 640, 480 | 0, 0 | 30, 60 | Sí |
| Arriba derecha | 640, 0, 0, 480 | 1280, 0 | 1530, 60 | No |
| Abajo izquierda | 0, 480, 640, 0 | 0, 600 | 30, 780 | Sí |
| Abajo derecha | 640, 480, 0, 0 | 1280, 600 | 1530, 780 | No |

4. Ubicá tu cámara de **360 × 240** debajo del marco y por encima del juego. En las escenas izquierdas aplicá Voltear horizontalmente solo a la cámara y ajustá su posición después del giro. El juego queda a pantalla completa. Las alertas medievales siguen en su fuente actual.

## Comandos de prueba

Solo el dueño del canal puede iniciar una sesión con `!monoinicio`, alternar el chat con `!marcochat` o probar las etapas con `!marco 0`, `!marco 15`, `!marco 30`, `!marco 60`, `!marco 90` y `!marco 120`. El reloj empieza al cargar por primera vez y se reinicia con `!monoinicio`. Si dejás la fuente abierta entre directos, usá ese comando al empezar.

El chat puede usar `!disfraz`, `!tabernero`, `!rey`, `!escribano`, `!mago`, `!herrero`, `!guardia`, `!regar` y `!reparar`. Comparten dos minutos de espera para espectadores. Los disfraces duran 20 segundos en la beta. Los mensajes visibles duran seis segundos, con un máximo de tres. Los saludos, comandos y alertas pueden interrumpir un disfraz.

Esta versión guarda sus propias visitas de prueba. El historial de la mascota anterior queda separado. Cerrá el editor de StreamElements antes de hacer la prueba en OBS para evitar que otra instancia guarde datos simultáneamente.

## Otros comandos heredados de V4

- Para el chat — `!mate`, `!bailar`, `!regalo`, `!amistad`, `!banana`, `!acariciar`, `!despertar`, `!monito`.
- Para el canal — `!monosiesta`, `!pruebasaludo`, `!pruebacofre`, `!pruebamascota`, `!pruebaevento`.

## Mantenimiento

El simulador incluye una copia del widget y usa eventos locales. Si editás el código, actualizá también el bloque de la demo que permite copiarlo. La clave de almacenamiento de esta beta es `Mono98CasaPrueba1`. La URL privada de OBS se obtiene desde tu cuenta de StreamElements.
