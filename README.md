# Alertas de Twitch — Cualquiera98 (Monito Pixel Art 16-bit) 🐒

Pack completo de **6 alertas animadas** estilo *Stardew Valley / GBA / SNES* con **cuadro de diálogo RPG retro**, sonidos chiptune 16-bit y textos en español de Argentina.

- **Preview en vivo (GitHub Pages)**: https://tomasgerling.github.io/cualquiera98-twitch-alerts/

## Cómo ponerlas en StreamElements CON el cuadro RPG retro (Recomendado)
1. En StreamElements → **Streaming Tools** → **Overlays** → editá tu overlay.
2. Hacé clic en **`+`** → **Static / Custom** → **Custom Widget**.
3. Hacé clic en **OPEN EDITOR** y pegá cada archivo de la carpeta [`streamelements/`](streamelements/) en su pestaña:
   - **HTML** ← `streamelements/widget.html`
   - **CSS** ← `streamelements/widget.css`
   - **JS** ← `streamelements/widget.js`
   - **Fields** ← `streamelements/fields.json`
4. Hacé clic en **DONE**, después **Save**.
5. Tamaño recomendado del widget: **`760 × 260`** px.
6. ¡Probalo con **Emulate** (Follow / Sub / Gift / Cheer / Raid)!
   - Desde la pestaña **Settings** del widget vas a poder cambiar volumen, duración y todos los textos sin tocar código.

> Tip: si usás este Custom Widget, apagá el AlertBox común para que no salgan alertas duplicadas.

## Estructura del repo
- `assets/sprites/` — `follow`, `sub`, `resub`, `gift`, `bits`, `raid` (`.apng`, `.gif`, `_preview.png`, `_sheet.png`)
- `assets/sounds/` — 6 efectos chiptune 16-bit (`.mp3`, `.ogg`, `.wav`)
- `streamelements/` — **Custom Widget listo para pegar en StreamElements** con el cuadro RPG retro
- `widget/` — versión standalone / OBS Browser Source (`widget/index.html?preview=1`)
- `scripts/` — generadores Python reproducibles (`generate_sprites.py` y `generate_sounds.py`)
