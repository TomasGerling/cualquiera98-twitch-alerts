# Gaming · Casa del árbol

Lienzo de 1920 × 1080. Reutilizá una fuente de navegador de **1280 × 960** con http://127.0.0.1:3098/gaming. Recortá cada instancia en Editar transformación. Los lados omitidos quedan en cero.

| Posición | Recortes en píxeles |
|---|---|
| Superior izquierda | Derecha 640 y abajo 480 |
| Superior derecha | Izquierda 640 y abajo 480 |
| Inferior izquierda | Derecha 640 y arriba 480 |
| Inferior derecha | Izquierda 640 y arriba 480 |

Colocá el resultado de 640 × 480 en la esquina correspondiente. La cámara de 360 × 240 se espeja horizontalmente solo a la izquierda. Asigná Gaming a las cuatro escenas. Probá `!monoinicio` al iniciar un directo nuevo y `!marcochat` para cambiar la visibilidad del chat.

[Guía original y alternativa en StreamElements](../../../streamelements/casa-del-arbol/README.md) · [Panel local](../../README.md)

## Chat en Stream Manager 0.7.9

La fuente `/gaming` mantiene los últimos tres mensajes en bloques de 400 px con hasta dos líneas. Oculta comandos y enlaces. El chat se limpia al cambiar de escena y refleja los borrados de moderación de Twitch.

Durante una alerta, el pergamino ocupa el espacio del chat durante 6,5 segundos. Al cerrarse aparecen los últimos mensajes, incluidos los que llegaron mientras se veía el pergamino. Desde la cuenta del canal, usá `!pergamino` para probarlo.

Para verificar la animación, actualizá la caché de la fuente en OBS y enviá un emote animado de Twitch. La vista previa del panel puede mostrarlo estático. Se conservan las cuatro posiciones y los recortes anteriores.
