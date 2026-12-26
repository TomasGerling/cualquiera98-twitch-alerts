#!/usr/bin/env python3
"""
Generador de sprites pixel art 16-bit para alertas de Twitch del monito.
Crea animaciones transparentes (GIF y APNG) escaladas nearest-neighbor a 320x320,
sprite sheets individuales y una hoja de contacto (preview_sheet.png).
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE_DIR, "assets", "sprites")
os.makedirs(OUT_DIR, exist_ok=True)

CANVAS = 32
SCALE = 10  # 32 * 10 = 320px

# Paleta 16-bit cálida (estilo Stardew Valley / GBA)
C = {
    ".": None,  # transparente
    # Contorno cálido marrón oscuro
    "O": (43, 24, 16, 255),
    # Pelaje marrón
    "d": (82, 48, 28, 255),     # sombra
    "m": (133, 79, 46, 255),    # medio
    "l": (181, 116, 72, 255),   # luz
    "h": (209, 144, 96, 255),   # brillo
    # Piel crema (cara, panza, orejas)
    "c": (207, 160, 112, 255),  # sombra crema
    "s": (243, 211, 170, 255),  # crema base
    "w": (255, 240, 212, 255),  # crema luz
    # Detalles cara
    "E": (30, 16, 10, 255),     # ojo
    "W": (255, 255, 255, 255),  # brillo blanco
    "b": (235, 139, 139, 255),  # mejilla sonrojada
    "n": (92, 46, 30, 255),     # nariz / boca
    "t": (224, 98, 98, 255),    # lengüita
    # Sombra en el piso
    "S": (30, 18, 24, 95),
    # Accesorios - Corazón / Follow
    "r": (239, 68, 68, 255),
    "R": (255, 140, 140, 255),
    "g": (74, 222, 128, 255),
    "G": (22, 163, 74, 255),
    # Accesorios - Banana & Corona (Sub)
    "y": (250, 204, 21, 255),
    "Y": (254, 240, 138, 255),
    "k": (180, 120, 12, 255),
    # Accesorios - Fiesta (Resub)
    "o": (251, 146, 60, 255),
    "P": (244, 114, 182, 255),
    # Accesorios - Regalo (Gift)
    "p": (236, 72, 153, 255),
    "q": (251, 207, 232, 255),
    # Accesorios - Bits / Anteojos
    "a": (56, 189, 248, 255),
    "A": (186, 230, 253, 255),
    "B": (14, 116, 144, 255),
    # Accesorios - Raid / Bandana & Polvo
    "v": (192, 132, 252, 255),
    "V": (126, 34, 206, 255),
    "u": (235, 226, 214, 220),
    "U": (190, 178, 166, 180),
}


def new_canvas():
    return Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))


def px(img, x, y, code):
    if code is None:
        return
    color = C[code] if isinstance(code, str) else code
    if color is None:
        return
    xi, yi = int(round(x)), int(round(y))
    if 0 <= xi < CANVAS and 0 <= yi < CANVAS:
        # Alpha composite simple para respetar sombras translúcidas
        bg = img.getpixel((xi, yi))
        if color[3] == 255 or bg[3] == 0:
            img.putpixel((xi, yi), color)
        else:
            a = color[3] / 255.0
            out = (
                int(color[0] * a + bg[0] * (1 - a)),
                int(color[1] * a + bg[1] * (1 - a)),
                int(color[2] * a + bg[2] * (1 - a)),
                min(255, int(color[3] + bg[3] * (1 - a))),
            )
            img.putpixel((xi, yi), out)


def stamp(img, pattern, ox, oy):
    for r, row in enumerate(pattern):
        for c, ch in enumerate(row):
            if ch != ".":
                px(img, ox + c, oy + r, ch)


def draw_shadow(img, cx=16, cy=28, rx=6):
    for dx in range(-rx, rx + 1):
        px(img, cx + dx, cy, "S")
    for dx in range(-rx + 2, rx - 1):
        px(img, cx + dx, cy + 1, "S")


def draw_tail(img, dx=0, dy=0, phase=0, side="left"):
    # Cola rizada simpática
    if side == "left":
        shapes = [
            [(9, 24), (8, 24), (7, 23), (6, 22), (5, 20), (5, 18), (6, 17), (7, 17), (7, 18)],
            [(9, 24), (8, 24), (7, 23), (6, 21), (5, 19), (6, 17), (7, 16), (8, 16), (8, 17)],
            [(9, 24), (8, 23), (7, 22), (6, 21), (6, 19), (6, 17), (7, 16), (8, 17), (8, 18)],
        ]
        pts = shapes[phase % len(shapes)]
        # Contorno primero
        for x, y in pts:
            for ox, oy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                px(img, x + ox + dx, y + oy + dy, "O")
        for i, (x, y) in enumerate(pts):
            px(img, x + dx, y + dy, "l" if i > 5 else ("m" if i > 2 else "d"))


def draw_monkey_base(
    img,
    ox=0,
    oy=0,
    squash=0,
    wink=False,
    mouth="smile",
    right_arm="down",
    left_arm="down",
    leg_phase=0,
    tail_phase=0,
    show_tail=True,
    eyes_open=True,
    look_x=0,
    blush=True,
):
    """Dibuja al monito base chibi 16-bit centrado alrededor de x=16, y=8..28."""
    # Ajuste squash (cuando aterriza baja 1px la cabeza)
    head_dy = oy + (1 if squash > 0 else 0)
    body_dy = oy

    # 1. Cola detrás
    if show_tail:
        draw_tail(img, dx=ox, dy=body_dy, phase=tail_phase)

    # 2. Orejas (con contorno)
    ear_left = [
        ".OO.",
        "OlsO",
        "OcsO",
        ".OO.",
    ]
    ear_right = [
        ".OO.",
        "OslO",
        "OscO",
        ".OO.",
    ]
    stamp(img, ear_left, ox + 6, head_dy + 11)
    stamp(img, ear_right, ox + 21, head_dy + 11)

    # 3. Pies / Patitas
    if leg_phase == 0:  # quieto
        stamp(img, ["OO", "mO"], ox + 12, body_dy + 25)
        stamp(img, ["OO", "Om"], ox + 17, body_dy + 25)
        px(img, ox + 11, body_dy + 26, "O")
        px(img, ox + 12, body_dy + 26, "s")
        px(img, ox + 13, body_dy + 26, "s")
        px(img, ox + 14, body_dy + 26, "O")
        px(img, ox + 17, body_dy + 26, "O")
        px(img, ox + 18, body_dy + 26, "s")
        px(img, ox + 19, body_dy + 26, "s")
        px(img, ox + 20, body_dy + 26, "O")
        px(img, ox + 12, body_dy + 27, "O")
        px(img, ox + 13, body_dy + 27, "O")
        px(img, ox + 18, body_dy + 27, "O")
        px(img, ox + 19, body_dy + 27, "O")
    elif leg_phase == 1:  # salto feliz
        stamp(img, [".OO.", "OssO", ".OO."], ox + 10, body_dy + 24)
        stamp(img, [".OO.", "OssO", ".OO."], ox + 17, body_dy + 24)
    elif leg_phase == 2:  # correr A
        stamp(img, [".OO.", "OssO", ".OO."], ox + 10, body_dy + 24)
        stamp(img, [".OO.", "OssO", ".OO."], ox + 18, body_dy + 25)
    elif leg_phase == 3:  # correr B
        stamp(img, [".OO.", "OssO", ".OO."], ox + 11, body_dy + 25)
        stamp(img, [".OO.", "OssO", ".OO."], ox + 17, body_dy + 24)

    # 4. Cuerpo + panza crema
    body = [
        "..OOOOOOOO..",
        ".OdmssssmdO.",
        ".OdmwswsmdO.",
        ".OdmssssmdO.",
        ".OdmcsssmdO.",
        ".OddmllmddO.",
        "..OOOOOOOO..",
    ]
    stamp(img, body, ox + 10, body_dy + 19)

    # 5. Brazos
    if left_arm == "down":
        stamp(img, [".O.", "OlO", "OmO", "OsO", ".O."], ox + 8, body_dy + 19)
    elif left_arm == "up":
        stamp(img, [".O.", "OsO", "OmO", "OlO", ".O."], ox + 7, body_dy + 16)
    elif left_arm == "hold":
        stamp(img, [".OO.", "OlsO", "OmO.", ".O.."], ox + 7, body_dy + 19)

    if right_arm == "down":
        stamp(img, [".O.", "OlO", "OmO", "OsO", ".O."], ox + 20, body_dy + 19)
    elif right_arm == "wave_hi":
        stamp(img, [".O..", "OsO.", "OmsO", ".OlO", "..O."], ox + 22, body_dy + 15)
    elif right_arm == "wave_mid":
        stamp(img, ["..O.", ".OsO", "OmsO", "OlO.", ".O.."], ox + 22, body_dy + 16)
    elif right_arm == "up":
        stamp(img, [".O.", "OsO", "OmO", "OlO", ".O."], ox + 22, body_dy + 16)
    elif right_arm == "hold":
        stamp(img, [".OO.", "OslO", ".OmO", "..O."], ox + 21, body_dy + 19)

    # 6. Cabeza (redondita con mechoncito arriba)
    head = [
        "......O.........",
        ".....OmOO.......",
        "...OOlhlmOO.....",
        "..OlhhllmlmO....",
        ".OllmllllmlmO...",
        ".OmmswOswsmmO...",  # se sobreescribe la cara
        ".OmswwwwwwsmO...",
        ".OmswsssswsmO...",
        ".OmswsssswsmO...",
        ".OmsscsssssmO...",
        ".OdmssssssmdO...",
        "..OdmmssmmddO...",
        "...OOOOOOOOO....",
    ]
    # Redibujamos la cabeza limpia y simétrica
    head_clean = [
        "......OO......",
        "....OOlhlOO...",
        "..OOlhhllmlO..",
        ".OlhhlmllmlmO.",
        ".OlmllllmmlmO.",
        ".OmmswswssmmO.",
        ".OmswwwwwwsmO.",
        ".OmswsssswsmO.",
        ".OmswsssswsmO.",
        ".OmssssssssmO.",
        ".OdmssssssmdO.",
        "..OdmmccmmddO.",
        "...OOOOOOOO...",
    ]
    # Ajustar frente en corazón típica de monito
    stamp(img, head_clean, ox + 9, head_dy + 6)
    # Frente con piquito marrón simpático
    px(img, ox + 15, head_dy + 11, "m")
    px(img, ox + 16, head_dy + 11, "m")
    px(img, ox + 15, head_dy + 12, "l")
    px(img, ox + 16, head_dy + 12, "l")

    # 7. Mejillas sonrojadas
    if blush:
        px(img, ox + 11, head_dy + 15, "b")
        px(img, ox + 12, head_dy + 15, "b")
        px(img, ox + 19, head_dy + 15, "b")
        px(img, ox + 20, head_dy + 15, "b")

    # 8. Ojos
    if eyes_open:
        # Ojo izquierdo
        px(img, ox + 12 + look_x, head_dy + 13, "E")
        px(img, ox + 13 + look_x, head_dy + 13, "E")
        px(img, ox + 12 + look_x, head_dy + 14, "E")
        px(img, ox + 13 + look_x, head_dy + 14, "E")
        px(img, ox + 12 + look_x, head_dy + 13, "W")  # brillo

        # Ojo derecho (o guiño)
        if wink:
            px(img, ox + 18 + look_x, head_dy + 14, "E")
            px(img, ox + 19 + look_x, head_dy + 14, "E")
            px(img, ox + 20 + look_x, head_dy + 13, "E")
        else:
            px(img, ox + 18 + look_x, head_dy + 13, "E")
            px(img, ox + 19 + look_x, head_dy + 13, "E")
            px(img, ox + 18 + look_x, head_dy + 14, "E")
            px(img, ox + 19 + look_x, head_dy + 14, "E")
            px(img, ox + 18 + look_x, head_dy + 13, "W")  # brillo
    else:
        # Ojos felices cerrados ^ ^
        px(img, ox + 12, head_dy + 14, "E")
        px(img, ox + 13, head_dy + 13, "E")
        px(img, ox + 14, head_dy + 14, "E")
        px(img, ox + 17, head_dy + 14, "E")
        px(img, ox + 18, head_dy + 13, "E")
        px(img, ox + 19, head_dy + 14, "E")

    # 9. Nariz + Boquita
    px(img, ox + 15, head_dy + 15, "n")
    px(img, ox + 16, head_dy + 15, "n")
    if mouth == "smile":
        px(img, ox + 14, head_dy + 16, "n")
        px(img, ox + 15, head_dy + 17, "n")
        px(img, ox + 16, head_dy + 17, "n")
        px(img, ox + 17, head_dy + 16, "n")
    elif mouth == "open":
        px(img, ox + 14, head_dy + 16, "n")
        px(img, ox + 15, head_dy + 16, "n")
        px(img, ox + 16, head_dy + 16, "n")
        px(img, ox + 17, head_dy + 16, "n")
        px(img, ox + 15, head_dy + 17, "t")
        px(img, ox + 16, head_dy + 17, "t")
    elif mouth == "wow":
        px(img, ox + 15, head_dy + 16, "n")
        px(img, ox + 16, head_dy + 16, "n")
        px(img, ox + 15, head_dy + 17, "t")
    elif mouth == "munch":
        px(img, ox + 15, head_dy + 16, "n")
        px(img, ox + 16, head_dy + 16, "t")


def draw_heart(img, x, y, small=False):
    if small:
        pat = [
            "r.r",
            "rRr",
            ".r.",
        ]
    else:
        pat = [
            ".OO.OO.",
            "ORrOrRO",
            "ORrrrrO",
            ".OrrrO.",
            "..OrO..",
            "...O...",
        ]
    stamp(img, pat, x, y)


def draw_sparkle(img, x, y, color="Y", size=1):
    px(img, x, y, color)
    if size >= 2:
        px(img, x - 1, y, "W")
        px(img, x + 1, y, "W")
        px(img, x, y - 1, "W")
        px(img, x, y + 1, "W")


def draw_crown(img, x, y):
    pat = [
        "O...O...O",
        "Oy.OyO.yO",
        "OyOYyYOyO",
        "OkYyyyYkO",
        "OkrYBYrkO",
        ".OOOOOOO.",
    ]
    stamp(img, pat, x, y)


def draw_banana(img, x, y, tilted=False):
    if not tilted:
        pat = [
            "..Ok",
            ".OyO",
            "OYyO",
            "OykO",
            "Okk.",
            ".O..",
        ]
    else:
        pat = [
            "Ok...",
            "OyOO.",
            "OYyyO",
            ".OkYO",
            "..OO.",
        ]
    stamp(img, pat, x, y)


def draw_party_hat(img, x, y):
    pat = [
        "...O...",
        "..OWO..",
        "..OoO..",
        ".OyyYO.",
        ".OPPPo.",
        "OoYYYYO",
        "OOOOOOO",
    ]
    stamp(img, pat, x, y)


def draw_gift(img, x, y, small=False):
    if small:
        pat = [
            "OyOyO",
            "OpqPO",
            "OyyyO",
            "OpqPO",
            "OOOOO",
        ]
    else:
        pat = [
            ".Oy.yO.",
            ".OOOOO.",
            "OqqyqqO",
            "OyyyyyO",
            "OppyppO",
            "OppyppO",
            ".OOOOO.",
        ]
    stamp(img, pat, x, y)


def draw_bit_gem(img, x, y):
    pat = [
        "..O..",
        ".OAO.",
        "OAaBO",
        ".OBO.",
        "..O..",
    ]
    stamp(img, pat, x, y)


def draw_sunglasses(img, x, y):
    # Anteojos de sol facha con marco oscuro y reflejo celeste
    pat = [
        "OOOOOOOOOO",
        "OEAO..OEAO",
        "OEEO..OEEO",
        ".OO....OO.",
    ]
    stamp(img, pat, x, y)
    # Reflejo brillante diagonal en ambos lentes
    px(img, x + 2, y + 1, "A")
    px(img, x + 1, y + 2, "a")
    px(img, x + 8, y + 1, "A")
    px(img, x + 7, y + 2, "a")


def draw_bandana(img, x, y, flutter=0):
    # Banda roja de aventura en la frente
    for dx in range(12):
        px(img, x + dx, y, "O")
        px(img, x + dx, y + 1, "R" if dx in (2, 3, 6) else "r")
        px(img, x + dx, y + 2, "O")
    # Colitas flotando a la izquierda
    if flutter % 2 == 0:
        px(img, x - 1, y + 1, "r")
        px(img, x - 2, y + 2, "r")
        px(img, x - 3, y + 1, "R")
    else:
        px(img, x - 1, y + 1, "r")
        px(img, x - 2, y + 1, "r")
        px(img, x - 3, y + 2, "R")


def draw_mini_monkey(img, x, y, phase=0):
    # Mini monito compañero para la Raid
    pat = [
        "..OOO..",
        ".OmlmO.",
        "OmswsmO",
        "OmEnEmO",
        ".OsssmO",
        "..O.O..",
    ]
    stamp(img, pat, x, y - (phase % 2))


def draw_leaf(img, x, y):
    pat = [
        ".OO..",
        "OGgO.",
        "OgGO.",
        ".OGO.",
        "..O..",
    ]
    stamp(img, pat, x, y)


# ------------------------------------------------------------------
# Generadores de cada animación (8 frames cada una)
# ------------------------------------------------------------------

def make_follow():
    frames = []
    for i in range(8):
        img = new_canvas()
        bounce = [0, -1, -2, -1, 0, 0, -1, 0][i]
        squash = 1 if i == 4 else 0
        wink = i in (2, 3)
        wave = "wave_hi" if i in (1, 2, 5, 6) else "wave_mid"
        draw_shadow(img, rx=6 if bounce == 0 else 5)
        draw_monkey_base(
            img,
            oy=bounce,
            squash=squash,
            wink=wink,
            mouth="open" if i in (2, 3, 6) else "smile",
            right_arm=wave,
            left_arm="down",
            tail_phase=i,
        )
        # Hojita brote conectada a la cabecita
        draw_leaf(img, 14, 3 + bounce)
        # Corazón flotante
        hx, hy = 24, 6 - (i % 4)
        if i in (1, 2, 3, 4, 5, 6):
            draw_heart(img, hx, hy, small=(i in (1, 6)))
        if i in (3, 7):
            draw_sparkle(img, 5, 9 - (i % 2), "g", size=1)
        frames.append(img)
    return frames, 125


def make_sub():
    frames = []
    for i in range(8):
        img = new_canvas()
        jump = [0, -2, -3, -2, 0, -1, -2, -1][i]
        squash = 1 if i == 4 else 0
        eyes_open = i not in (2, 6)
        draw_shadow(img, rx=5 if jump < -1 else 6)
        draw_monkey_base(
            img,
            oy=jump,
            squash=squash,
            mouth="munch" if i in (1, 5) else "open",
            right_arm="up" if i in (2, 3, 6, 7) else "hold",
            left_arm="up" if i in (2, 3, 6, 7) else "hold",
            leg_phase=1 if jump < -1 else 0,
            tail_phase=i,
            eyes_open=eyes_open,
        )
        # Corona dorada
        draw_crown(img, 11, 2 + jump)
        # Banana feliz al costado
        draw_banana(img, 24, 15 + jump + (i % 2), tilted=(i % 2 == 1))
        # Estrellitas doradas
        if i % 2 == 0:
            draw_sparkle(img, 5, 8, "Y", size=2)
            draw_sparkle(img, 27, 6, "y", size=1)
        else:
            draw_sparkle(img, 7, 5, "y", size=1)
            draw_sparkle(img, 26, 9, "Y", size=2)
        frames.append(img)
    return frames, 115


def make_resub():
    frames = []
    confetti_colors = ["o", "y", "P", "a", "g"]
    confetti_pos = [
        (4, 3), (8, 1), (24, 2), (27, 5), (5, 11), (26, 12),
    ]
    for i in range(8):
        img = new_canvas()
        sway_x = [0, 1, 1, 0, 0, -1, -1, 0][i]
        bounce = [0, -1, 0, -1, 0, -1, 0, -1][i]
        draw_shadow(img, cx=16 + sway_x, rx=6)
        draw_monkey_base(
            img,
            ox=sway_x,
            oy=bounce,
            mouth="open" if i % 2 == 0 else "smile",
            left_arm="up" if i < 4 else "down",
            right_arm="down" if i < 4 else "up",
            tail_phase=i,
            wink=(i in (1, 5)),
        )
        # Gorrito de fiesta
        draw_party_hat(img, 12 + sway_x, 1 + bounce)
        # Confeti cayendo
        for idx, (cx, cy) in enumerate(confetti_pos):
            yy = (cy + i * 2 + idx) % 26
            col = confetti_colors[(idx + i) % len(confetti_colors)]
            px(img, cx, yy, col)
            if idx % 2 == 0:
                px(img, cx + 1, yy, col)
        frames.append(img)
    return frames, 125


def make_gift():
    frames = []
    for i in range(8):
        img = new_canvas()
        bounce = [0, -1, -2, -1, 0, -1, 0, 0][i]
        draw_shadow(img, rx=6 if bounce == 0 else 5)
        draw_monkey_base(
            img,
            oy=bounce,
            mouth="open" if i in (2, 3, 4) else "smile",
            left_arm="hold" if i in (0, 7) else "up",
            right_arm="hold" if i in (0, 7) else "up",
            tail_phase=i,
            eyes_open=(i not in (3,)),
        )
        # Regalo: en la panza en reposo (0, 7) y sobre la cabeza en el salto (1..6)
        if i in (0, 7):
            draw_gift(img, 12, 19 + bounce, small=False)
        else:
            gy = [0, 3, 1, 0, 1, 3, 0, 0][i]
            draw_gift(img, 12, gy, small=False)
        # Mini regalitos flotando a los costados
        if i in (2, 3, 4, 5):
            draw_gift(img, 3, 12 - (i - 2), small=True)
            draw_gift(img, 24, 14 - (i - 2), small=True)
        draw_sparkle(img, 6, 6 + (i % 3), "q", size=1)
        draw_sparkle(img, 25, 6 + ((i + 1) % 3), "Y", size=1)
        frames.append(img)
    return frames, 120


def make_bits():
    frames = []
    for i in range(8):
        img = new_canvas()
        bounce = [0, -1, -2, -1, 0, -2, -1, 0][i]
        draw_shadow(img, rx=6 if bounce == 0 else 5)
        draw_monkey_base(
            img,
            oy=bounce,
            mouth="wow" if i in (2, 5) else "smile",
            left_arm="up" if i % 2 == 1 else "down",
            right_arm="up" if i % 2 == 0 else "down",
            leg_phase=1 if bounce < -1 else 0,
            tail_phase=i,
        )
        # Anteojos de sol facha
        draw_sunglasses(img, 11, 13 + bounce)
        # Gemas de bits girando/brillando
        draw_bit_gem(img, 3, 10 - (i % 3) * 2)
        draw_bit_gem(img, 24, 8 + (i % 3) * 2)
        if i in (1, 2, 5, 6):
            draw_bit_gem(img, 13, 1 + (i % 2))
        if i % 2 == 0:
            draw_sparkle(img, 7, 5, "A", size=2)
            draw_sparkle(img, 26, 17, "a", size=1)
        else:
            draw_sparkle(img, 26, 5, "A", size=2)
            draw_sparkle(img, 5, 18, "a", size=1)
        frames.append(img)
    return frames, 110


def make_raid():
    frames = []
    for i in range(8):
        img = new_canvas()
        bob = [0, -1, 0, -1, 0, -1, 0, -1][i]
        leg = 2 if i % 2 == 0 else 3
        draw_shadow(img, cx=17, rx=6)
        # Mini monito acompañante corriendo atrás
        draw_mini_monkey(img, 1, 20, phase=i)
        # Monito principal corriendo con bandana
        draw_monkey_base(
            img,
            ox=1,
            oy=bob,
            mouth="open",
            left_arm="up" if i % 2 == 0 else "down",
            right_arm="down" if i % 2 == 0 else "up",
            leg_phase=leg,
            tail_phase=i,
            show_tail=False,
        )
        draw_bandana(img, 11, 9 + bob, flutter=i)
        # Nubecitas de polvo atrás
        px(img, 8 - (i % 2), 26, "u")
        px(img, 7 - (i % 2), 26, "u")
        px(img, 6 - (i % 3), 25, "U")
        # Destello épico violeta
        if i % 2 == 0:
            draw_sparkle(img, 27, 8, "v", size=2)
            draw_sparkle(img, 4, 12, "V", size=1)
        else:
            draw_sparkle(img, 26, 12, "V", size=1)
            draw_sparkle(img, 5, 8, "v", size=2)
        frames.append(img)
    return frames, 100


ALERTS = [
    ("follow", make_follow),
    ("sub", make_sub),
    ("resub", make_resub),
    ("gift", make_gift),
    ("bits", make_bits),
    ("raid", make_raid),
]


def save_gif(frames_scaled, path, duration):
    # Convertimos a paleta adaptativa preservando transparencia exacta
    gif_frames = []
    for im in frames_scaled:
        alpha = im.split()[3]
        rgb = Image.new("RGB", im.size, (0, 0, 0))
        rgb.paste(im, mask=alpha)
        p_im = rgb.convert("P", palette=Image.ADAPTIVE, colors=255)
        mask = Image.eval(alpha, lambda a: 255 if a <= 64 else 0)
        p_im.paste(255, mask)
        p_im.info["transparency"] = 255
        gif_frames.append(p_im)

    gif_frames[0].save(
        path,
        save_all=True,
        append_images=gif_frames[1:],
        duration=duration,
        loop=0,
        disposal=2,
        transparency=255,
        optimize=False,
    )


def save_apng(frames_scaled, path, duration):
    frames_scaled[0].save(
        path,
        format="PNG",
        save_all=True,
        append_images=frames_scaled[1:],
        duration=duration,
        loop=0,
        disposal=1,
    )


def main():
    preview_rows = []

    for name, builder in ALERTS:
        frames, duration = builder()
        scaled = [f.resize((CANVAS * SCALE, CANVAS * SCALE), Image.NEAREST) for f in frames]

        # Sprite sheet horizontal (tamaño original y escalado preview)
        sheet = Image.new("RGBA", (CANVAS * len(frames), CANVAS), (0, 0, 0, 0))
        for idx, f in enumerate(frames):
            sheet.paste(f, (idx * CANVAS, 0))
        sheet.save(os.path.join(OUT_DIR, f"{name}_sheet.png"))

        # GIF y APNG transparentes
        save_gif(scaled, os.path.join(OUT_DIR, f"{name}.gif"), duration)
        save_apng(scaled, os.path.join(OUT_DIR, f"{name}.apng"), duration)

        # PNG estático de portada (frame 2 o 3) para inspección/miniaturas
        scaled[2].save(os.path.join(OUT_DIR, f"{name}_preview.png"))

        preview_rows.append((name, frames))
        print(f"[OK] {name}: {len(frames)} frames, {duration}ms/frame -> gif + apng + sheet")

    # Hoja de contacto grande con fondo cuadriculado sutil para revisión visual
    cell = 96
    pad = 16
    label_w = 110
    n_frames = 8
    w = label_w + n_frames * cell + pad * 2
    h = len(preview_rows) * cell + pad * 2
    contact = Image.new("RGBA", (w, h), (28, 24, 38, 255))
    draw = ImageDraw.Draw(contact)

    for row_i, (name, frames) in enumerate(preview_rows):
        y0 = pad + row_i * cell
        draw.text((pad + 10, y0 + 38), name.upper(), fill=(240, 236, 250, 255))
        for col_i, f in enumerate(frames):
            x0 = label_w + pad + col_i * cell
            # Checkerboard sutil
            bg = (42, 36, 56, 255) if (row_i + col_i) % 2 == 0 else (34, 29, 46, 255)
            draw.rectangle([x0 + 2, y0 + 2, x0 + cell - 2, y0 + cell - 2], fill=bg)
            up = f.resize((cell - 12, cell - 12), Image.NEAREST)
            contact.paste(up, (x0 + 6, y0 + 6), up)

    contact_path = os.path.join(BASE_DIR, "assets", "preview_sheet.png")
    contact.save(contact_path)
    print(f"[OK] Hoja de contacto guardada en {contact_path}")


if __name__ == "__main__":
    main()
