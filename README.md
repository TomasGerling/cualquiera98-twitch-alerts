# El Reino de Cualquiera

Alertas medievales en pixel art, mascota interactiva, emotes y emblemas para el canal **Cualquiera98**. Los personajes hablan con texto progresivo y sonidos cortos de RPG. La mascota funciona de manera independiente.

**[Galería interactiva del canal](https://tomasgerling.github.io/cualquiera98-twitch-alerts/)** · [Probar los 25 canjes](https://tomasgerling.github.io/cualquiera98-twitch-alerts/?ver=canjes) · [Amanecer](https://tomasgerling.github.io/cualquiera98-twitch-alerts/?ver=final) · [Transiciones](https://tomasgerling.github.io/cualquiera98-twitch-alerts/?ver=transiciones) · [Petshop](https://tomasgerling.github.io/cualquiera98-twitch-alerts/?ver=petshop)

**[Probar las alertas y copiar el widget](https://tomasgerling.github.io/cualquiera98-twitch-alerts/streamelements/)** · [Descargar las seis melodías](https://tomasgerling.github.io/cualquiera98-twitch-alerts/Reino-de-Cualquiera.zip) · [Probar la mascota](https://tomasgerling.github.io/cualquiera98-twitch-alerts/streamelements/monito/preview.html)

## C98 Stream Manager · 0.8.7

**[Taller de canjes](https://tomasgerling.github.io/cualquiera98-twitch-alerts/?ver=canjes)** · [Instalación y catálogo de puntos](stream-manager/README.md#canjes)

Las cinco tandas reúnen 25 animaciones. Probá la pesca, el duelo o el despertar del dragón sobre Gaming, Petshop, Starting Soon, Ending Soon o fondo transparente. Podés cambiar la velocidad, saltar a un momento de la animación y cargar una captura local. La demo simula los mensajes de Kualqui y funciona sin iniciar sesión en Twitch.

En directo, Stream Manager sigue la escena de Programa, adapta la posición del mono al recorte de Gaming y al modo de atención del Petshop, y gestiona la cola de canjes. Las visitas y los capítulos del reino se configuran en Aventuras.

[Instalación y versiones](stream-manager/README.md) · [Starting Soon](stream-manager/escenas/starting-soon/README.md) · [Petshop](stream-manager/escenas/petshop/README.md) · [Gaming](stream-manager/escenas/gaming/README.md) · [Ending Soon](stream-manager/escenas/ending-soon/README.md)

El servidor local de Windows recibe los eventos de Twitch y sigue la escena de Programa en OBS. Incluye las alertas medievales, las cuatro escenas y el bot Kualqui con 685 frases. Gaming muestra los últimos tres mensajes con emotes animados de Twitch y un pergamino para las alertas. Kualqui puede comentar en directo según la actividad del chat, las palabras clave y las animaciones del monito. Los widgets de StreamElements siguen disponibles como respaldo.

**Ending Soon** cierra el directo al amanecer con créditos dinámicos, tiempo de aventura y un barco que lleva a Kualqui de raid. Para anticipar la animación usá `!barco canal`.

## Transiciones del reino

[Guía de OBS](transiciones/README.md) · [Exportador de 11 transiciones](transiciones/C98-Reino-OBS.html) · [Script aleatorio v2](transiciones/C98-Aleatorias-v2.lua)

Los videos se generan localmente desde el exportador. Configurá un Stinger llamado **C98** con un corte a los **800 ms**. La versión 2 prepara el siguiente video después del cambio de escena para evitar la doble reproducción.

## Alertas medievales

Cada personaje tiene tres poses. El cuadro mide 360 × 80 píxeles de base y se escala con fondo transparente. Los nombres, los meses y las cantidades provienen de los eventos de StreamElements.

| Evento | Personaje | Acción | MP3 |
| --- | --- | --- | --- |
| Follow | Tabernero | Levanta la jarra para dar la bienvenida | [follow.mp3](assets/reino/follow.mp3) |
| Sub | Rey | Nombra caballero al espectador | [sub.mp3](assets/reino/sub.mp3) |
| Resub | Escribano | Consulta los meses en su libro | [resub.mp3](assets/reino/resub.mp3) |
| Subs regaladas | Mago | Conjura un regalo | [gift.mp3](assets/reino/gift.mp3) |
| Bits | Herrero | Golpea la gema al ritmo de La forja | [bits.mp3](assets/reino/bits.mp3) |
| Raid | Guardia | Avisa desde la muralla | [raid.mp3](assets/reino/raid.mp3) |

El [ZIP](Reino-de-Cualquiera.zip) contiene solo las melodías en MP3 mono a 44,1 kHz y 192 kbps. El widget incluye los mismos audios y genera el sonido de escritura por separado. Los eventos entran en una cola. Una tanda de regalos comunitarios se anuncia una vez mediante el evento inicial.

## Instalar en StreamElements y OBS

1. Abrí la [página de instalación](https://tomasgerling.github.io/cualquiera98-twitch-alerts/streamelements/). Elegí un personaje para simular el evento con nombre y cantidad de prueba.
2. En StreamElements, abrí el overlay y agregá un **Custom Widget** de **900 × 200 px** o **720 × 160 px**. Dejá el widget de la mascota como está.
3. En **Open Editor**, vaciá HTML y CSS o usá [widget.html](streamelements/widget.html) y [widget.css](streamelements/widget.css). Reemplazá todo el contenido de **JS** con [widget.js](streamelements/widget.js) y el de **Fields** con [fields.json](streamelements/fields.json). Los botones de la página de instalación copian el contenido completo.
4. Guardá con **Done** y **Save**. En las opciones del widget hay seis botones de prueba. Probá también **Emulate**. Configurá el volumen de melodía y escritura por separado, la duración de 5 a 12 segundos y el sonido opcional de apertura y cierre.
5. Cuando funcione, ocultá o desactivá la fuente anterior de alertas para evitar duplicados. Usá en OBS la URL del **overlay de StreamElements**. Si ya está agregado, actualizá la caché de la fuente. La página de prueba de GitHub solo simula eventos.

Cada diálogo admite dos líneas opcionales. Usá `@` para el nombre y `#` para la cantidad. Por ejemplo, `¡Gracias, @!` y `¡Llegaron # refuerzos!`. Para recuperar el texto original, dejá el campo vacío. Usá frases cortas y probá también un nombre de 25 caracteres. Si modificás el código en GitHub, volvé a copiarlo en StreamElements para actualizar la versión instalada.

## Gaming · Casa del árbol

**30 de diciembre de 2026 · Beta 1** — Tomás probó el widget en StreamElements. [Abrir el simulador y copiar el código](https://tomasgerling.github.io/cualquiera98-twitch-alerts/streamelements/casa-del-arbol/) · [Instalación, recortes de OBS y comandos](streamelements/casa-del-arbol/README.md)

El juego ocupa los 1920 × 1080 px. Una sola fuente de navegador alimenta cuatro escenas, cada una con un recorte distinto. La cámara de 360 × 240 se espeja en las dos escenas izquierdas. El monito de 136 px conserva sus saludos al cambiar de esquina.

- El marco crece durante dos horas, desde los primeros brotes hasta el farol.
- Siete eventos activan reacciones silenciosas. El monito puede imitar a seis personajes medievales y cambiarse de ropa en una nube de polvo.
- El chat muestra hasta tres mensajes durante seis segundos. Usá `!monoinicio` al empezar el directo y `!marcochat` para mostrar u ocultar los mensajes.

La mascota de gaming tiene su propio historial. En esta escena usá la Casa del árbol junto con las alertas medievales y reservá el monito V4 independiente para las demás escenas.

## Monito de guardia V4

[Instrucciones](streamelements/monito/) · [JS de la mascota](streamelements/monito/widget.js) · [Comando para el bot](streamelements/monito/mono.txt)

Instalá el JS en **otro Custom Widget** de 180 × 180 px. La mascota saluda al primer mensaje de cada persona, reacciona a las alertas, juega, recibe visitas del petshop, encuentra sombreros y se duerme después de tres minutos de silencio.

- **Chat** — `!monito`, `!banana`, `!mate`, `!acariciar`, `!bailar`, `!regalo`, `!despertar` y `!amistad`. La espera compartida es de ocho segundos. Para explicar los comandos, registrá `!mono` con la línea de mono.txt.
- **Canal** — Escribí `!monoinicio` una sola vez al inicio de cada directo. Para hacer pruebas usá `!pruebasaludo`, `!pruebacofre`, `!pruebamascota`, `!pruebaevento` y `!monosiesta`.
- **Memoria** — SE_API.store guarda los identificadores y contadores de amistad de hasta 500 perfiles, además de los participantes del directo. Cada visita suma dos puntos y las primeras tres interacciones válidas suman uno cada una. Hay saludos por regreso y rachas de 5, 10, 25, 50 y 100 directos.

## Emotes del monito V2

**16 diseños y 44 archivos** en [monito-v2](emotes/monito-v2/). Hay 14 diseños en [28](emotes/monito-v2/28/), [56](emotes/monito-v2/56/) y [112](emotes/monito-v2/112/) px, más dos GIF de [440 px](emotes/monito-v2/440/).

### PNG · 112 px

<img alt="Saludo" src="emotes/monito-v2/112/Saludo.png" width="56" height="56"> <img alt="Enojado" src="emotes/monito-v2/112/Enojado.png" width="56" height="56"> <img alt="Amor" src="emotes/monito-v2/112/Amor.png" width="56" height="56"> <img alt="Lurk" src="emotes/monito-v2/112/Lurk.png" width="56" height="56"> <img alt="Sueno" src="emotes/monito-v2/112/Sueno.png" width="56" height="56"> <img alt="Payaso" src="emotes/monito-v2/112/Payaso.png" width="56" height="56"> <img alt="F" src="emotes/monito-v2/112/F.png" width="56" height="56"> <img alt="GG" src="emotes/monito-v2/112/GG.png" width="56" height="56">

[Saludo](emotes/monito-v2/112/Saludo.png) · [Enojado](emotes/monito-v2/112/Enojado.png) · [Amor](emotes/monito-v2/112/Amor.png) · [Lurk](emotes/monito-v2/112/Lurk.png) · [Sueño](emotes/monito-v2/112/Sueno.png) · [Payaso](emotes/monito-v2/112/Payaso.png) · [F](emotes/monito-v2/112/F.png) · [GG](emotes/monito-v2/112/GG.png)

### GIF · 112 px

<img alt="Saludo" src="emotes/monito-v2/112/Saludo.gif" width="56" height="56"> <img alt="Enojado" src="emotes/monito-v2/112/Enojado.gif" width="56" height="56"> <img alt="Baile" src="emotes/monito-v2/112/Baile.gif" width="56" height="56"> <img alt="Musica" src="emotes/monito-v2/112/Musica.gif" width="56" height="56"> <img alt="Spin" src="emotes/monito-v2/112/Spin.gif" width="56" height="56"> <img alt="Fuego" src="emotes/monito-v2/112/Fuego.gif" width="56" height="56">

[Saludo](emotes/monito-v2/112/Saludo.gif) · [Enojado](emotes/monito-v2/112/Enojado.gif) · [Baile](emotes/monito-v2/112/Baile.gif) · [Música](emotes/monito-v2/112/Musica.gif) · [Spin](emotes/monito-v2/112/Spin.gif) · [Fuego](emotes/monito-v2/112/Fuego.gif)

### GIF · 440 px

<img alt="Comiendo" src="emotes/monito-v2/440/Comiendo.gif" width="56" height="56"> <img alt="POG" src="emotes/monito-v2/440/POG.gif" width="56" height="56">

[Comiendo](emotes/monito-v2/440/Comiendo.gif) · [POG](emotes/monito-v2/440/POG.gif)

La [colección clásica](emotes/README.md) y su [ZIP](cualquiera98-twitch-emotes.zip) se conservan por separado.

## Emblemas y versiones anteriores

- [Emblemas de Wrex y Liara](badges/) en PNG de 128 × 128 px y su generador.
- [Demo clásica](https://tomasgerling.github.io/cualquiera98-twitch-alerts/widget/?preview=1) y [widget clásico de StreamElements](streamelements/clasico/). Los recursos originales siguen en [sprites](assets/sprites/) y [sonidos](assets/sounds/).
- [Scripts](scripts/) para generar los recursos clásicos. Para comprobar la cola, los eventos y los disparadores de audio del widget medieval, ejecutá `node scripts/test-reino.cjs` desde la raíz con Node 18 o posterior. La prueba usa un navegador simulado.
