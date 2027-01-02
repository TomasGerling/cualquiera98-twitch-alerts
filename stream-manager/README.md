# C98 Stream Manager 0.8.0

Gaming probado en OBS por Cualquiera98 · Windows con Node.js 22.4 o posterior. No requiere npm install.

## Archivos y arranque

1. Para una instalación nueva solo necesitás descargar y dejar juntos [C98-Twitch-080.cjs](C98-Twitch-080.cjs) e [Iniciar-C98-080.cmd](Iniciar-C98-080.cmd). Las 685 frases están integradas en el servidor. `Kualqui-600.cjs` solo se usa para regenerar la versión 0.7.2 desde la 0.7.1.
2. Cerrá el servidor anterior con Ctrl+C. Ejecutá `Iniciar-C98-080.cmd`. P abre el panel y M arranca minimizado. Para comprobarlo sin conectar las cuentas, ejecutá `node C98-Twitch-080.cjs --test`.
3. Abrí [el panel](http://127.0.0.1:3098/). En Twitch vinculá Cualquiera98 con el Client ID de una aplicación pública y el código de dispositivo. Comprobá las 13 suscripciones en observación.
4. Usá las fuentes de [Starting Soon](escenas/starting-soon/README.md), [Petshop](escenas/petshop/README.md), [Gaming](escenas/gaming/README.md), [Ending Soon](escenas/ending-soon/README.md) y [alertas](http://127.0.0.1:3098/alertas) (900 × 200). Reutilizá la misma fuente de alertas. Activá el sonido en el panel. Las simulaciones también aparecen en las fuentes locales abiertas.
5. En OBS activá el servidor WebSocket con autenticación. En la pestaña OBS conectá al puerto local configurado (habitualmente 4455). Asigná mascota y alertas por escena y guardá el automático. Una escena sin asignar o la pérdida de OBS pausa las salidas automáticas. La vista previa de Estudio no cambia el destino. Las salidas manuales desactivan el automático.
6. Para vincular Kualqui, pedí su código y autorizalo con la cuenta del bot en una ventana privada. Probá la vista privada con `!kualqui` y una escena activa antes de publicar. El comando funciona incluso fuera de directo. El modo público se recuerda entre reinicios. Pausá el bot para impedir respuestas.

## Kualqui

Saludos en directo, memoria de visitas y agradecimientos opcionales por raids, subs, regalos y bits. Evitá duplicar comandos en StreamElements. Los comandos y agradecimientos mantienen 10 segundos entre publicaciones, 20 entre respuestas al mismo comando y 20 entre agradecimientos.

Los saludos escritos tienen su propio ritmo. Kualqui reúne visitantes durante 5 segundos desde el primer mensaje sin comando. Durante los 90 segundos posteriores a una raid agrupa durante 15 segundos. Menciona hasta tres nombres y desde cuatro personas saluda al grupo. Distingue nuevos, habituales y grupos mixtos. Registra cada visita cuando Twitch confirma el envío. Los globos visuales siguen funcionando por separado.

 La selección de frases se guarda por categoría. Los ocho comandos de interacción tienen una probabilidad del 50 % de respuesta escrita.

| Grupo | Frases |
|---|---:|
| Nuevos y habituales | 120 |
| Generales | 120 |
| Interacciones | 200 |
| Petshop y Gaming | 80 |
| Eventos | 80 |
| Saludos grupales y de raid | 85 |
| **Total** | **685** |

### Intervenciones opcionales en directo

En el panel de Kualqui, marcá las opciones que quieras y elegí **Aplicar en vista privada**. Cuando quieras que escriba en el chat, elegí **Aplicar y publicar en Twitch**.

- **Comentarios espontáneos**. En Gaming, el intervalo depende de los mensajes recibidos en los últimos diez minutos. Sin mensajes es de 6 a 12 minutos. Con 1 a 7 es de 8 a 15, con 8 a 29 es de 15 a 25 y con 30 o más es de 25 a 40. En Petshop los intervalos se acortan un 15 %.
- **Palabras clave**. Hay un 20 % de probabilidad de reaccionar a mensajes elegibles sobre mate, comida, sueño, trabajo, Steam, muerte o una mención a Kualqui.
- **Animaciones de Gaming**. Hay un 15 % de probabilidad de comentar acciones como abrir un cofre, bailar o ponerse un disfraz.

Estas intervenciones requieren un directo activo en Gaming o Petshop y respetan una pausa compartida de al menos 90 segundos. Solo el dueño puede usar `!silencio 15` para suspenderlas durante 15 minutos o `!silencio 0` para reanudarlas. Los saludos, agradecimientos y comandos siguen disponibles.

## Respaldo

El servidor integra los tres widgets. Las copias de [Petshop](escenas/petshop/widget.js), [Gaming](escenas/gaming/widget.js) y [alertas](escenas/alertas/widget.js) permiten revisar el código por separado. Editarlas no modifica el servidor. Con el servidor 080 en esta carpeta, `node extraer-escenas.cjs` recupera los tres widgets y los HTML de [inicio](escenas/starting-soon/index.html) y [cierre](escenas/ending-soon/index.html) sin ejecutar la aplicación. No incluye capturas, dispositivos ni una colección de escenas de OBS.

Los tokens y la clave de OBS se protegen con DPAPI del usuario de Windows. Las preferencias, ventas y visitas quedan en archivos locales. No subas la carpeta `%LOCALAPPDATA%\C98StreamManager`, credenciales, registros ni exportaciones personales de OBS.

## Versiones

- 0.2 — Servidor y medición de recursos.
- 0.3–0.5 — Twitch, persistencia, reconexión y audio.
- 0.6 — Seguimiento de escenas por OBS WebSocket.
- 0.7 y 0.7.1 — Cuenta de Kualqui y recuperación del modo.
- 0.7.2 — 600 frases con rotación por categoría.

- 0.7.3 — Escena de inicio con costa, faro, barquito, dragón violeta y saludos. Integración con OBS en `/inicio`.
- 0.7.4 — Kualqui reutiliza animaciones y comandos de Gaming en Starting Soon. El bot usa las frases generales y respeta el modo seleccionado. Probada en OBS por el canal.
- 0.7.5 — 85 frases adicionales y saludos agrupados independientes del tiempo de espera de los comandos.
- 0.7.6 — Tres mensajes persistentes, moderación del chat, pergamino, emotes de Twitch e intervenciones opcionales de Kualqui.
- 0.7.7 — Dos líneas por mensaje con ajuste por palabras y puntos suspensivos.
- 0.7.8 — Ancho fijo de 400 px, fondo más oscuro y nombres visibles sin el recorte de 11 caracteres.
- 0.7.9 — Emotes nativos animados en la fuente Gaming de OBS con respaldo estático. El iniciador del repositorio usa directamente el servidor 079.
- 0.8.0 — [Amanecer](escenas/ending-soon/README.md) en `/final`, créditos por directo, duración, despedida opcional y animación de raid. Las [transiciones aleatorias](../transiciones/README.md) se configuran por separado en OBS.
