# Monito de guardia V4

Creá un Custom Widget aparte del de alertas. Vaciá HTML y CSS, pegá widget.js en JS y guardá. Probá con 180 × 180 px. Mantené una sola instancia activa. Abrí preview.html para simular eventos sin tocar el canal.

Al comenzar cada directo escribí `!monoinicio` una sola vez. Se cuentan los primeros mensajes observados desde el reinicio. Para probar usá `!pruebasaludo`, `!pruebacofre`, `!pruebamascota`, `!pruebaevento` y `!monosiesta`.

## Bot de StreamElements

Copiá el comando de mono.txt al chat. Si ya existe, cambiá add por edit. El widget procesa las interacciones y el bot explica los comandos. Comparten 8 segundos de espera entre juegos.

## Memoria

Las visitas suman 2 puntos y las primeras tres interacciones válidas de cada directo suman 1 cada una. Los niveles empiezan en 0, 6, 15 y 30 puntos. SE_API.store guarda identificadores y contadores de hasta 500 perfiles de amistad y la lista de participantes del directo. Si falla la lectura, la memoria es temporal.

## Emotes

En emotes/monito-v2 hay 8 PNG y 6 GIF en cada tamaño (28, 56 y 112 px), más Comiendo y POG en 440 px.
