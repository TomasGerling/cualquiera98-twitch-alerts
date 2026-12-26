#!/usr/bin/env python3
"""
Generador de 2 emblemas pixel art 16-bit para Twitch (Cualquiera98) - Mass Effect 3:
- Urdnot Wrex (Krogan)
- Liara T'Soni (Asari)

Requisitos Twitch:
- PNG cuadrado, no animado, transparente
- >= 120x120 px (lienzo base 32x32 escalado exacto 4x nearest-neighbor -> 128x128 px)
- <= 25 KB
"""

import os
from PIL import Image, ImageDraw

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE_DIR, "twitch_ready")
os.makedirs(OUT_DIR, exist_ok=True)

CANVAS = 32
OUT_SIZE = 128  # 32 * 4 = 128 px (exacto, sin blur, cumple >= 120x120)

# Paletas 16-bit inspiradas en Mass Effect 3
C = {
    ".": None,
    # Neutros / contornos
    "K": (20, 14, 18, 255),      # contorno oscuro
    "W": (255, 255, 255, 255),   # brillo blanco
    "g": (148, 163, 184, 255),   # gris claro
    "G": (71, 85, 105, 255),     # gris medio
    "S": (39, 44, 58, 255),      # gris oscuro armadura

    # ---------- WREX (Krogan) ----------
    # Placa craneal / piel rojiza-terracota con tonos grises y cicatrices
    "w1": (214, 108, 72, 255),   # luz placa roja-naranja
    "w2": (176, 68, 44, 255),    # medio placa carmesi
    "w3": (122, 42, 30, 255),    # sombra placa
    "w4": (76, 26, 22, 255),     # sombra profunda
    "ws": (236, 174, 134, 255),  # cicatriz / brillo hueso
    "wh": (154, 118, 92, 255),   # piel hocico/mandibula
    "wd": (108, 78, 58, 255),    # sombra hocico
    "wt": (245, 232, 210, 255),  # colmillos / dientes
    # Ojos krogan brillantes naranja-amarillo
    "ey": (255, 224, 92, 255),
    "eo": (245, 128, 32, 255),
    # Armadura Battle Master roja oscura + metal
    "ar": (158, 32, 36, 255),
    "ad": (98, 20, 24, 255),
    "am": (196, 198, 208, 255),

    # ---------- LIARA (Asari) ----------
    # Piel azul cobalto asari + sombras y marcas
    "l1": (132, 196, 252, 255),  # luz piel celeste
    "l2": (68, 146, 228, 255),   # medio piel azul asari
    "l3": (36, 98, 182, 255),    # sombra piel
    "l4": (22, 58, 124, 255),    # sombra profunda / crestas
    "lm": (46, 116, 204, 255),   # marcas faciales sutiles
    "lb": (162, 142, 214, 255),  # rubor sutil azul-violeta
    # Ojos brillantes celeste cristalino
    "eb": (166, 238, 255, 255),
    "ec": (38, 148, 224, 255),
    # Labios suaves
    "lp": (54, 86, 162, 255),
    "lL": (102, 134, 212, 255),
    # Traje blanco/azul tipo Alliance / Shadow Broker
    "tw": (242, 245, 252, 255),
    "ts": (192, 208, 232, 255),
    "tb": (42, 108, 206, 255),
    "td": (24, 52, 116, 255),
    "tc": (82, 220, 255, 255),   # detalle luz biótica / cuello
}


def new_canvas():
    return Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))


def px(img, x, y, code):
    if code is None or code == ".":
        return
    color = C[code] if isinstance(code, str) else code
    if 0 <= x < CANVAS and 0 <= y < CANVAS:
        img.putpixel((x, y), color)


def paint_grid(img, rows, ox=0, oy=0, legend=None):
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == "." or ch == " ":
                continue
            code = legend[ch] if legend else ch
            px(img, ox + c, oy + r, code)


def make_wrex():
    """
    Retrato pixel art 16-bit de Urdnot Wrex (Krogan, Mass Effect 3).
    Placa craneal ancha roja con cicatriz, ceño feroz, ojos naranja,
    hocico ancho con colmillos y cuello blindado rojo/gris.
    """
    img = new_canvas()
    # Leyenda compacta de 1 caracter para dibujar el retrato con precision
    L = {
        "K": "K",
        "1": "w1",  # luz placa roja
        "2": "w2",  # medio placa
        "3": "w3",  # sombra placa
        "4": "w4",  # sombra profunda
        "c": "ws",  # cicatriz
        "h": "wh",  # piel hocico
        "d": "wd",  # sombra hocico
        "t": "wt",  # colmillos
        "y": "ey",  # brillo ojo amarillo
        "o": "eo",  # iris ojo naranja
        "W": "W",
        "a": "ar",  # armadura roja
        "b": "ad",  # sombra armadura
        "m": "am",  # metal claro
        "G": "G",   # metal medio
        "S": "S",   # metal oscuro
    }
    grid = [
        "................................",  # 0
        "................................",  # 1
        ".........KKKKKKKKKKKKKK.........",  # 2
        "......KKK32211111122223KKK......",  # 3  cresta superior ancha
        "....KK32111112221111c11223KK....",  # 4  cicatriz en frente derecha
        "...K322112222333222c11111223K...",  # 5
        "..K3211223333444333c222211223K..",  # 6
        ".K321122332222222222c332211223K.",  # 7  crestas laterales krogan
        ".K3222233222211112222c33222223K.",  # 8
        ".K43223322211111111222c3322234K.",  # 9
        ".K4333322211223322112223333334K.",  # 10 ceño fruncido
        "..K43332233334444333322233334K..",  # 11
        "..K4333344KKKK44KKKK443333334K..",  # 12 cejas pesadas
        "...K43344KoyWK44KoyWK4433344K...",  # 13 ojos naranjas feroces
        "...K43334KKKK3333KKKK4333334K...",  # 14
        "...K443333333hhhh33333333344K...",  # 15 puente hocico
        "....K44333hhhhhhhhhh3333344K....",  # 16
        "....K4433hhhddhhddhhh33344K.....",  # 17 fosas nasales
        "....K4433hhhhhhhhhhhh33344K.....",  # 18
        ".....K443hhKKtKKtKKhh3344K......",  # 19 boca con colmillos
        "...KKK4433dKKKKKKKKd3344KKK.....",  # 20
        "..KaaGK4433dddddddd3344KGaaK....",  # 21 mandibula + hombreras
        ".KaaaGKK4443dddddd3444KKGaaaK...",  # 22
        ".KaaamSGKK4444444444KKGSmabaK...",  # 23 cuello blindado
        "KaaabmSSGGKKKKKKKKKKGGSSmbabaK..",  # 24
        "KaaabbmSSGGGaaGGaaGGGSSmbbabaK..",  # 25 armadura Battle Master
        "KaaabbmSSGGGaaaaaaGGGSSmbbabaK..",  # 26
        ".KbbbbmSSGGGGaaaaGGGGSSmbbbbK...",  # 27
        ".KbbbbbSSGGGGGGGGGGGGSSbbbbbK...",  # 28
        "..KKKKKSSSSSSSSSSSSSSSSKKKKK....",  # 29
        "................................",  # 30
        "................................",  # 31
    ]
    paint_grid(img, grid, legend=L)
    # Toque extra: ajustar simetria minima en borde derecho inferior y cicatriz visible
    px(img, 20, 12, "ws")
    px(img, 20, 13, "w3")
    px(img, 21, 14, "ws")
    # Destello nítido en ambos ojos
    px(img, 10, 13, "eo")
    px(img, 11, 13, "ey")
    px(img, 12, 13, "W")
    px(img, 17, 13, "eo")
    px(img, 18, 13, "ey")
    px(img, 19, 13, "W")
    return img


def make_liara():
    """
    Retrato pixel art 16-bit de Liara T'Soni (Asari, Mass Effect 3).
    Piel azul cobalto, crestas craneales asari hacia atras con marcas oscuras,
    ojos celestes brillantes, cejas finas, sonrisa serena y cuello blanco/azul.
    """
    img = new_canvas()
    L = {
        "K": "K",
        "1": "l1",  # luz piel celeste
        "2": "l2",  # medio piel asari
        "3": "l3",  # sombra piel
        "4": "l4",  # sombra profunda crestas
        "m": "lm",  # marcas faciales sutiles
        "b": "lb",  # rubor sutil
        "c": "ec",  # iris celeste
        "e": "eb",  # luz ojo celeste claro
        "W": "W",
        "p": "lp",  # sombra labio
        "L": "lL",  # brillo labio
        "w": "tw",  # traje blanco
        "s": "ts",  # sombra traje
        "u": "tb",  # detalle azul traje
        "d": "td",  # azul oscuro traje
        "z": "tc",  # luz biotica cuello
    }
    grid = [
        "................................",  # 0
        "................................",  # 1
        "............KKKKKKKK............",  # 2
        "..........KK43222234KK..........",  # 3  cresta superior central
        "........KK432211112234KK........",  # 4
        ".......K4322111111112234K.......",  # 5
        "......K432211223322112234K......",  # 6  separacion crestas asari
        ".....K43222233444433222234K.....",  # 7
        "....K4322233422112243322234K....",  # 8  frente azul suave
        "....K4322342111111112432234K....",  # 9
        "...K432234211111111112432234K...",  # 10
        "...K432342111111111111243234K...",  # 11
        "...K43234211KKK11KKK11243234K...",  # 12 cejas delicadas
        "...K4323421KceWK1KceWK1243234K..",  # 13 ojos celestes brillantes
        "...K4323421KceKK1KceKK1243234K..",  # 14
        "....K433421m11111111m124334K....",  # 15 marcas asari en pomulos
        "....K433421b11133111b124334K....",  # 16 nariz fina + rubor suave
        ".....K43421111111111112434K.....",  # 17
        ".....K43432111pppp11123434K.....",  # 18 sonrisa serena
        "......K4432211LLLL1122344K......",  # 19
        "......K443322111111223344K......",  # 20 menton delicado
        ".......K4443322222233444K.......",  # 21
        "........KKK4332222334KKK........",  # 22 cuello
        "......KKdddK33222233KdddKK......",  # 23 cuello alto Shadow Broker / Alliance
        "....KKdduuuKK332233KKuuuddKK....",  # 24
        "...KdduuwwwssKK33KKsswwwuuddK...",  # 25
        "..KdduuwwwwwwsszzsswwwwwwuuddK..",  # 26 broche luz biotica
        "..KddsuwwwwwwwsssswwwwwwwusddK..",  # 27
        "..KdssuwwwwwwwwsswwwwwwwwussdK..",  # 28
        "...KKKKKKKKKKKKKKKKKKKKKKKKKK...",  # 29
        "................................",  # 30
        "................................",  # 31
    ]
    paint_grid(img, grid, legend=L)
    # Asegurar simetria exacta en el lado derecho del rostro en y=13..14
    for x in range(22, 31):
        px(img, x, 13, ".")
        px(img, x, 14, ".")
    # Espejar contorno exacto del lado izquierdo (x=3..9 -> x=28..22)
    for y in (13, 14):
        for lx in range(3, 10):
            rx = 31 - lx
            img.putpixel((rx, y), img.getpixel((lx, y)))

    # Recolocar ojo derecho y cejas con simetria cristalina (x=10..13 y x=18..21)
    for y in range(12, 15):
        for x in range(10, 22):
            px(img, x, y, "l1")
    # Cejas finas arqueadas
    px(img, 10, 12, "l4")
    px(img, 11, 12, "l4")
    px(img, 12, 12, "l3")
    px(img, 19, 12, "l3")
    px(img, 20, 12, "l4")
    px(img, 21, 12, "l4")
    # Ojo izquierdo
    px(img, 10, 13, "K")
    px(img, 11, 13, "ec")
    px(img, 12, 13, "eb")
    px(img, 13, 13, "W")
    px(img, 10, 14, "l3")
    px(img, 11, 14, "K")
    px(img, 12, 14, "ec")
    px(img, 13, 14, "K")
    # Ojo derecho
    px(img, 18, 13, "K")
    px(img, 19, 13, "ec")
    px(img, 20, 13, "eb")
    px(img, 21, 13, "W")
    px(img, 18, 14, "K")
    px(img, 19, 14, "ec")
    px(img, 20, 14, "K")
    px(img, 21, 14, "l3")
    return img


def main():
    badges = [
        ("wrex", make_wrex()),
        ("liara", make_liara()),
    ]

    for name, im in badges:
        up = im.resize((OUT_SIZE, OUT_SIZE), Image.NEAREST)
        out_path = os.path.join(OUT_DIR, f"{name}_128.png")
        up.save(out_path, "PNG", optimize=True)
        sz = os.path.getsize(out_path)
        print(f"[OK] {name}_128.png -> {up.size}, mode={up.mode}, size={sz} bytes ({sz/1024:.1f} KB)")

    # Hoja de contacto mostrando 128x128, 56x56 y 28x28 en fondo oscuro y claro de Twitch
    sheet = Image.new("RGBA", (540, 260), (24, 24, 27, 255))
    draw = ImageDraw.Draw(sheet)

    for idx, (name, im) in enumerate(badges):
        ox = 20 + idx * 260
        # 128x128 sobre fondo oscuro
        draw.rectangle([ox, 20, ox + 140, 160], fill=(24, 24, 27, 255), outline=(63, 63, 70, 255))
        up128 = im.resize((128, 128), Image.NEAREST)
        sheet.paste(up128, (ox + 6, 26), up128)
        # 56x56 sobre fondo claro
        draw.rectangle([ox + 152, 20, ox + 220, 88], fill=(247, 247, 248, 255))
        up56 = im.resize((56, 56), Image.NEAREST)
        sheet.paste(up56, (ox + 158, 26), up56)
        # 28x28 y 18x18 sobre fondo oscuro (tamaño emblema chat)
        draw.rectangle([ox + 152, 100, ox + 220, 160], fill=(14, 14, 16, 255), outline=(63, 63, 70, 255))
        up28 = im.resize((28, 28), Image.NEAREST)
        up18 = im.resize((18, 18), Image.NEAREST)
        sheet.paste(up28, (ox + 160, 116), up28)
        sheet.paste(up18, (ox + 194, 121), up18)

        draw.text((ox, 174), f"{name.upper()} - 128x128 / 56 / 28 / 18", fill=(244, 244, 245, 255))

    preview_path = os.path.join(BASE_DIR, "preview_badges.png")
    sheet.save(preview_path)
    print(f"[OK] Preview saved: {preview_path}")


if __name__ == "__main__":
    main()
