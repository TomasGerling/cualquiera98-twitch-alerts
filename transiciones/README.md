# Transiciones del reino para OBS

Si ya tenés los 11 videos, conservá los MOV. En **Herramientas → Scripts**, quitá la versión anterior y cargá únicamente [C98-Aleatorias-v2.lua](C98-Aleatorias-v2.lua) desde la carpeta de los videos.

## Instalación nueva

1. Descargá [C98-Reino-OBS.html](C98-Reino-OBS.html) con el botón de descarga de GitHub y abrilo en Chrome o Edge de escritorio. Probá las animaciones con la barra espaciadora o elegí una en el selector.
2. Pulsá **Exportar para OBS**, elegí una carpeta y esperá a que termine. El navegador genera una subcarpeta con 11 MOV transparentes de 1920 × 1080, sin audio, el script v2 y un archivo de instrucciones. Cada video dura 1,6 segundos a 30 FPS.
3. En el panel **Transiciones de escena** de OBS, pulsá **+ → Stinger**. Llamalo exactamente **C98**. Abrí `Jungla_800ms.mov`, elegí **Tiempo** y fijá el punto de transición en **800 ms**. Dejá desactivada la pista mate. Probá la vista previa y aceptá.
4. Dejá seleccionado **C98**. En **Herramientas → Scripts → +**, cargá `C98-Aleatorias-v2.lua` de la misma carpeta. Podés cerrar el navegador. Las transiciones funcionan independientemente de Stream Manager.
5. Fuera de directo, cambiá de escena y esperá al menos tres segundos antes del siguiente cambio. Deberías ver un solo video por cambio.

## Rotación

El script mezcla Jungla, Castillo, Puerto, Mapa, Taberna, Bosque, Tesoro, Nubes, Armería y Kualqui. La Legendaria tiene un 1 % de probabilidad salvo inmediatamente después de haber salido.

La versión 2 espera 2,2 segundos desde el último cambio de escena de Programa antes de preparar el siguiente archivo. Si cambiás muy rápido, puede repetirse el video que ya estaba cargado. Si ves dos animaciones seguidas, comprobá que el script anterior no siga activo y que hayas cargado una sola copia de la v2.
