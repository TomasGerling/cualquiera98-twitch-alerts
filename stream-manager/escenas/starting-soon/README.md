# Starting Soon · Ya arrancamos

Escena de inicio de Cualquiera98 con Kualqui junto a la fogata, faro, velero y un homenaje al dragón violeta. El fondo es silencioso y no hay cuenta regresiva. Cambiá de escena cuando quieras empezar.

## Configurar OBS

1. Ejecutá [Stream Manager 0.7.4](../../README.md).
2. Agregá una fuente de navegador de 1920 × 1080 a 30 FPS con [http://127.0.0.1:3098/inicio](http://127.0.0.1:3098/inicio). Dejá desmarcado **Archivo local**. Si ya usabas la 0.7.3, actualizá la fuente.
3. En el panel, abrí **OBS**, seleccioná **Starting Soon** para tu escena de inicio y guardá el automático. También podés seleccionar la salida manual desde **Twitch**.
4. La música va en otra fuente. Si querés diálogos medievales además de las reacciones del mono, reutilizá la fuente de alertas y activala para esta escena.

## Interacciones

- El monito saluda en pantalla, se duerme tras 75 segundos de inactividad y reacciona a follows, suscripciones, regalos, bits y raids.
- Probá `!mate`, `!banana`, `!acariciar`, `!bailar`, `!amistad`, `!regalo`, `!despertar` y `!monito`. Para el vestuario, usá `!disfraz` o `!mago`. El canal puede probar `!pruebacofre` y `!monosiesta`.
- El saludo visual se reinicia al cambiar de salida. El bot conserva su propia memoria entre escenas. Con `!kualqui` elige entre 120 frases generales.
- **El modo público puede responder incluso fuera de directo.** Para ensayar sin publicar mensajes, elegí la vista privada o pausá el bot.

[El HTML](index.html) es una copia del código integrado. El chat requiere la ruta local del servidor. Para volver a extraerlo, ejecutá `node extraer-escenas.cjs` en la carpeta de Stream Manager.
