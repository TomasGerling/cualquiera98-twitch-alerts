# C98 Stream Manager 0.7.4

Versión en prueba · 31 de diciembre de 2026 · Windows con Node.js 22.4 o posterior. No requiere npm install.

## Archivos y arranque

1. Descargá la carpeta completa y dejá juntos [C98-Twitch-074.cjs](C98-Twitch-074.cjs) e [Iniciar-C98-074.cmd](Iniciar-C98-074.cmd). Los archivos 071 y 072 quedan disponibles como versiones anteriores.
2. Cerrá el servidor anterior con Ctrl+C. Ejecutá `Iniciar-C98-074.cmd`. P abre el panel y M arranca minimizado. Para comprobarlo sin conectar las cuentas, ejecutá `node C98-Twitch-074.cjs --test`.
3. Abrí [el panel](http://127.0.0.1:3098/). En Twitch vinculá Cualquiera98 con el Client ID de una aplicación pública y el código de dispositivo. Comprobá las siete suscripciones en observación.
4. Usá las fuentes de [Starting Soon](escenas/starting-soon/README.md), [Petshop](escenas/petshop/README.md), [Gaming](escenas/gaming/README.md) y [alertas](http://127.0.0.1:3098/alertas) (900 × 200). Reutilizá la misma fuente de alertas. Activá el sonido en el panel. Las simulaciones también aparecen en las fuentes locales abiertas.
5. En OBS activá el servidor WebSocket con autenticación. En la pestaña OBS conectá al puerto local configurado (habitualmente 4455). Asigná mascota y alertas por escena y guardá el automático. Una escena sin asignar o la pérdida de OBS pausa las salidas automáticas. La vista previa de Estudio no cambia el destino. Las salidas manuales desactivan el automático.
6. Para vincular Kualqui, pedí su código y autorizalo con la cuenta del bot en una ventana privada. Probá la vista privada con `!kualqui` y una escena activa antes de publicar. El comando funciona incluso fuera de directo. El modo público se recuerda entre reinicios. Pausá el bot para impedir respuestas.

## Kualqui

Saludos en directo, memoria de visitas y agradecimientos opcionales por raids, subs, regalos y bits. Evitá duplicar comandos en StreamElements. Intervalos de 10 segundos entre publicaciones, 20 entre respuestas al mismo comando y 45 entre saludos. La selección de frases se guarda por categoría. Los ocho comandos de interacción tienen una probabilidad del 50 % de respuesta escrita.

| Grupo | Frases |
|---|---:|
| Nuevos y habituales | 120 |
| Generales | 120 |
| Interacciones | 200 |
| Petshop y Gaming | 80 |
| Eventos | 80 |

## Respaldo

El servidor integra los tres widgets. Las copias de [Petshop](escenas/petshop/widget.js), [Gaming](escenas/gaming/widget.js) y [alertas](escenas/alertas/widget.js) permiten revisar el código por separado. Editarlas no modifica el servidor. Con el servidor 074 en esta carpeta, `node extraer-escenas.cjs` recupera los tres widgets y el [HTML de inicio](escenas/starting-soon/index.html) sin ejecutar la aplicación. No incluye capturas, dispositivos ni una colección de escenas de OBS.

Los tokens y la clave de OBS se protegen con DPAPI del usuario de Windows. Las preferencias, ventas y visitas quedan en archivos locales. No subas la carpeta `%LOCALAPPDATA%\C98StreamManager`, credenciales, registros ni exportaciones personales de OBS.

## Versiones

- 0.2 — Servidor y medición de recursos.
- 0.3–0.5 — Twitch, persistencia, reconexión y audio.
- 0.6 — Seguimiento de escenas por OBS WebSocket.
- 0.7 y 0.7.1 — Cuenta de Kualqui y recuperación del modo.
- 0.7.2 — 600 frases con rotación por categoría.

- 0.7.3 — Escena de inicio con costa, faro, barquito, dragón violeta y saludos. Integración con OBS en `/inicio`.
- 0.7.4 — Kualqui reutiliza animaciones y comandos de Gaming en Starting Soon. El bot usa las frases generales y respeta el modo seleccionado. Probada en OBS por el canal.
