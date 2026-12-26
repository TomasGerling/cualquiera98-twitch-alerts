#!/usr/bin/env python3
"""
Generador de 13 emotes pixel art 16-bit para Twitch (Cualquiera98).
Lienzo base 28x28 px (escala exacta nearest-neighbor 1x=28, 2x=56, 4x=112).
Mismo monito marron y paleta calida de las alertas.
"""

import os
from PIL import Image, ImageDraw

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PNG_DIR = os.path.join(BASE_DIR, "twitch_ready", "png")
GIF_DIR = os.path.join(BASE_DIR, "twitch_ready", "gif")
os.makedirs(PNG_DIR, exist_ok=True)
os.makedirs(GIF_DIR, exist_ok=True)

CANVAS = 28
SIZES = [28, 56, 112]

# Paleta 16-bit identica a las alertas
C = {
    ".": None,
    # Contorno calido
    "O": (43, 24, 16, 255),
    # Pelaje marron
    "d": (82, 48, 28, 255),
    "m": (133, 79, 46, 255),
    "l": (181, 116, 72, 255),
    "h": (209, 144, 96, 255),
    # Piel crema
    "c": (207, 160, 112, 255),
    "s": (243, 211, 170, 255),
    "w": (255, 240, 212, 255),
    # Cara
    "E": (30, 16, 10, 255),
    "W": (255, 255, 255, 255),
    "b": (235, 139, 139, 255),
    "n": (92, 46, 30, 255),
    "t": (224, 98, 98, 255),
    # Rojos / Corazon / F / Payaso / Enojo
    "r": (239, 68, 68, 255),
    "R": (255, 140, 140, 255),
    "D": (165, 28, 28, 255),
    # Verdes / Lurk / GG
    "g": (74, 222, 128, 255),
    "G": (22, 163, 74, 255),
    "k": (15, 110, 50, 255),
    # Amarillos / Fuego / Estrellas / Payaso
    "y": (250, 204, 21, 255),
    "Y": (254, 240, 138, 255),
    "o": (251, 146, 60, 255),
    "M": (194, 65, 12, 255),
    # Azules / Sueño / Musica / Payaso
    "a": (56, 189, 248, 255),
    "A": (186, 230, 253, 255),
    "B": (30, 64, 175, 255),
    # Violeta / Auriculares / Musica
    "v": (192, 132, 252, 255),
    "V": (107, 33, 168, 255),
    # Grises / Metal mechero / Vapor / Cartel
    "p": (248, 246, 240, 255),
    "q": (214, 208, 198, 255),
    "x": (148, 163, 184, 255),
    "X": (71, 85, 105, 255),
    # Rubor enojo suave
    "z": (239, 100, 100, 130),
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


def draw_rect(img, x0, y0, x1, y1, code):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            px(img, x, y, code)


def draw_monkey_bust(
    img,
    ox=0,
    oy=0,
    eyes="normal",
    mouth="smile",
    blush=True,
    show_body=True,
    left_arm=None,
    right_arm=None,
    angry_tint=False,
    look_x=0,
    warm_glow=False,
    tail_phase=None,
):
    """Dibuja primer plano chibi 28x28 del monito."""
    # Cola opcional (para baile/spin)
    if tail_phase is not None:
        tshapes = [
            [(6, 23), (5, 22), (4, 21), (3, 19), (3, 17), (4, 16), (5, 16)],
            [(6, 23), (5, 22), (4, 20), (4, 18), (5, 16), (6, 15)],
        ]
        pts = tshapes[tail_phase % len(tshapes)]
        for x, y in pts:
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                px(img, x + dx + ox, y + dy + oy, "O")
        for i, (x, y) in enumerate(pts):
            px(img, x + ox, y + oy, "l" if i > 3 else "m")

    # Orejas redondas grandes (conectadas a la cabeza)
    ear_l = [
        ".OO..",
        "OlsO.",
        "OcsO.",
        "OdmO.",
        ".OO..",
    ]
    ear_r = [
        "..OO.",
        ".OslO",
        ".OscO",
        ".OmdO",
        "..OO.",
    ]
    stamp(img, ear_l, ox + 4, oy + 10)
    stamp(img, ear_r, ox + 19, oy + 10)

    # Hombros / cuerpo corto (conectados al cuello)
    if show_body:
        body = [
            "...OOOOOOOOOO...",
            "..OdmssssssmdO..",
            "..OdmwsssswmdO..",
            ".OddmcsssscmddO.",
            ".OdmddmmmmddmdO.",
            "..OOOOOOOOOOOO..",
        ]
        stamp(img, body, ox + 6, oy + 18)

    # Cabeza grande y adorable (16x15)
    head = [
        "......OO........",
        "....OOlhlOO.....",
        "..OOlhhllmlOO...",
        ".OlhhlmllmlmlO..",
        ".OlmllllmmlmlO..",
        ".OmmllmlmllmmO..",
        ".OmswwswwswsmO..",
        ".OmswwwwwwwsmO..",
        ".OmswssssswsmO..",
        ".OmswssssswsmO..",
        ".OmsscssssssmO..",
        ".OdmsssssssmdO..",
        "..OdmmccccmddO..",
        "...OOOOOOOOOO...",
    ]
    # Redibujamos centrada en x=6..21 (16 px de ancho)
    head_sym = [
        "......OOOO......",
        "....OOlhhlOO....",
        "..OOlhhllhlmOO..",
        ".OlhhlmllmlmlO..",
        ".OlmllllmmllmO..",
        ".OmmswsmmswsmO..",
        ".OmswwwwwwwwsmO.",
        ".OmswsssssswsmO.",
        ".OmswsssssswsmO.",
        ".OmswsssssswsmO.",
        ".OdmssssssssmdO.",
        "..OdmmccccmmddO.",
        "...OOOOOOOOOO...",
    ]
    # Centrada exacta (14-15 px)
    head_c = [
        "......OO........",
        "....OOlhlOO.....",
        "..OOlhhllmlOO...",
        ".OlhhllmmllmlO..",
        ".OlmllsmmsllmO..",
        ".OmswwsmmswwsmO.",
        ".OmswwwwwwwwsmO.",
        ".OmswsssssswsmO.",
        ".OmswsssssswsmO.",
        ".OmsscsssssssmO.",
        ".OdmssssssssmdO.",
        "..OdmmccccmmddO.",
        "...OOOOOOOOOO...",
    ]
    stamp(img, head_c, ox + 7, oy + 6)
    # Relleno simetrico de borde derecho en y=11..15 para look limpio
    px(img, ox + 20, oy + 11, "m")
    px(img, ox + 21, oy + 11, "O")
    px(img, ox + 20, oy + 12, "m")
    px(img, ox + 21, oy + 12, "O")
    px(img, ox + 20, oy + 13, "m")
    px(img, ox + 21, oy + 13, "O")
    px(img, ox + 20, oy + 14, "m")
    px(img, ox + 21, oy + 14, "O")
    px(img, ox + 20, oy + 15, "m")
    px(img, ox + 21, oy + 15, "O")

    # Suavizar frente de pelaje marron (forma corazon)
    px(img, ox + 13, oy + 10, "m")
    px(img, ox + 14, oy + 10, "m")
    px(img, ox + 13, oy + 11, "l")
    px(img, ox + 14, oy + 11, "l")

    # Tinte sutil de furia o brillo calido del mechero
    if angry_tint:
        draw_rect(img, ox + 9, oy + 11, ox + 18, oy + 15, "z")
    if warm_glow:
        px(img, ox + 18, oy + 12, "Y")
        px(img, ox + 19, oy + 13, "y")

    # Mejillas
    if blush:
        px(img, ox + 9, oy + 15, "b")
        px(img, ox + 10, oy + 15, "b")
        px(img, ox + 17, oy + 15, "b")
        px(img, ox + 18, oy + 15, "b")

    # Ojos
    lx = look_x
    if eyes == "normal":
        draw_rect(img, ox + 10 + lx, oy + 13, ox + 11 + lx, oy + 14, "E")
        px(img, ox + 10 + lx, oy + 13, "W")
        draw_rect(img, ox + 16 + lx, oy + 13, ox + 17 + lx, oy + 14, "E")
        px(img, ox + 16 + lx, oy + 13, "W")
    elif eyes == "wink":
        draw_rect(img, ox + 10, oy + 13, ox + 11, oy + 14, "E")
        px(img, ox + 10, oy + 13, "W")
        px(img, ox + 16, oy + 14, "E")
        px(img, ox + 17, oy + 14, "E")
        px(img, ox + 18, oy + 13, "E")
    elif eyes == "happy":
        px(img, ox + 9, oy + 14, "E")
        px(img, ox + 10, oy + 13, "E")
        px(img, ox + 11, oy + 14, "E")
        px(img, ox + 16, oy + 14, "E")
        px(img, ox + 17, oy + 13, "E")
        px(img, ox + 18, oy + 14, "E")
    elif eyes == "angry":
        # Ojos intensos + cejas en V marcadas
        draw_rect(img, ox + 10, oy + 13, ox + 11, oy + 14, "E")
        px(img, ox + 10, oy + 13, "W")
        draw_rect(img, ox + 16, oy + 13, ox + 17, oy + 14, "E")
        px(img, ox + 16, oy + 13, "W")
        # Cejas enojadas
        px(img, ox + 9, oy + 11, "O")
        px(img, ox + 10, oy + 12, "O")
        px(img, ox + 11, oy + 12, "O")
        px(img, ox + 12, oy + 13, "O")
        px(img, ox + 18, oy + 11, "O")
        px(img, ox + 17, oy + 12, "O")
        px(img, ox + 16, oy + 12, "O")
        px(img, ox + 15, oy + 13, "O")
    elif eyes == "sleepy":
        px(img, ox + 10, oy + 14, "E")
        px(img, ox + 11, oy + 14, "E")
        px(img, ox + 16, oy + 14, "E")
        px(img, ox + 17, oy + 14, "E")
    elif eyes == "sad":
        draw_rect(img, ox + 10, oy + 13, ox + 11, oy + 14, "E")
        px(img, ox + 11, oy + 14, "a")
        draw_rect(img, ox + 16, oy + 13, ox + 17, oy + 14, "E")
        px(img, ox + 16, oy + 14, "a")
        # Cejitas tristes
        px(img, ox + 10, oy + 12, "O")
        px(img, ox + 11, oy + 11, "O")
        px(img, ox + 16, oy + 11, "O")
        px(img, ox + 17, oy + 12, "O")
    elif eyes == "sparkle":
        draw_rect(img, ox + 10, oy + 13, ox + 11, oy + 14, "E")
        px(img, ox + 10, oy + 13, "W")
        px(img, ox + 11, oy + 14, "Y")
        draw_rect(img, ox + 16, oy + 13, ox + 17, oy + 14, "E")
        px(img, ox + 16, oy + 13, "W")
        px(img, ox + 17, oy + 14, "Y")

    # Nariz + boca
    px(img, ox + 13, oy + 15, "n")
    px(img, ox + 14, oy + 15, "n")
    if mouth == "smile":
        px(img, ox + 12, oy + 16, "n")
        px(img, ox + 13, oy + 17, "n")
        px(img, ox + 14, oy + 17, "n")
        px(img, ox + 15, oy + 16, "n")
    elif mouth == "open":
        draw_rect(img, ox + 12, oy + 16, ox + 15, oy + 16, "n")
        px(img, ox + 13, oy + 17, "t")
        px(img, ox + 14, oy + 17, "t")
    elif mouth == "angry":
        px(img, ox + 12, oy + 17, "O")
        px(img, ox + 13, oy + 16, "O")
        px(img, ox + 14, oy + 16, "O")
        px(img, ox + 15, oy + 17, "O")
    elif mouth == "shout":
        draw_rect(img, ox + 12, oy + 16, ox + 15, oy + 17, "O")
        px(img, ox + 13, oy + 16, "W")
        px(img, ox + 14, oy + 16, "W")
        px(img, ox + 13, oy + 17, "t")
        px(img, ox + 14, oy + 17, "t")
    elif mouth == "o":
        px(img, ox + 13, oy + 16, "n")
        px(img, ox + 14, oy + 16, "n")
        px(img, ox + 13, oy + 17, "t")
    elif mouth == "flat":
        px(img, ox + 12, oy + 16, "n")
        px(img, ox + 13, oy + 16, "n")
        px(img, ox + 14, oy + 16, "n")
        px(img, ox + 15, oy + 16, "n")

    # Brazos opcionales
    if left_arm == "up":
        stamp(img, [".OO.", "OssO", "OmsO", "OlO.", ".O.."], ox + 3, oy + 15)
    elif left_arm == "down":
        stamp(img, [".O.", "OlO", "OmO", "OsO", ".O."], ox + 4, oy + 20)
    elif left_arm == "wave":
        stamp(img, [".OO.", "OssO", "OmsO", ".OlO", "..O."], ox + 2, oy + 13)

    if right_arm == "wave":
        stamp(img, [".OO.", "OssO", "OsmO", "OlO.", ".O.."], ox + 22, oy + 13)
    elif right_arm == "up":
        stamp(img, [".OO.", "OssO", "OsmO", ".OlO", "..O."], ox + 21, oy + 15)
    elif right_arm == "down":
        stamp(img, [".O.", "OlO", "OmO", "OsO", ".O."], ox + 21, oy + 20)


# ---------- Props reutilizables ----------

def draw_anger_mark(img, x, y, big=False):
    if big:
        pat = [
            "r.R.r",
            ".r.r.",
            "R...R",
            ".r.r.",
            "r.R.r",
        ]
    else:
        pat = [
            "r.r",
            ".R.",
            "r.r",
        ]
    stamp(img, pat, x, y)


def draw_heart(img, x, y):
    pat = [
        ".OO.OO.",
        "ORrOrRO",
        "ORrrrrO",
        ".OrrrO.",
        "..OrO..",
        "...O...",
    ]
    stamp(img, pat, x, y)


def draw_music_note(img, x, y, col="a"):
    pat = [
        ".OO",
        ".O" + col,
        ".O" + col,
        "O" + col + "O",
        ".O.",
    ]
    stamp(img, pat, x, y)


def draw_headphones(img, ox=0, oy=0):
    # Arco ajustado a la cabeza
    for x in range(ox + 7, ox + 21):
        px(img, x, oy + 7, "O")
        px(img, x, oy + 8, "v" if 9 <= x <= 18 else "X")
    # Laterales del arco bajando a las copas
    for y in range(oy + 8, oy + 12):
        px(img, ox + 6, y, "O")
        px(img, ox + 7, y, "X")
        px(img, ox + 20, y, "X")
        px(img, ox + 21, y, "O")
    # Copas apoyadas sobre las orejas
    cup = [
        "OOO",
        "OvO",
        "OvO",
        "OXO",
        "OOO",
    ]
    stamp(img, cup, ox + 4, oy + 11)
    stamp(img, cup, ox + 20, oy + 11)


def draw_sign_hands(img, x0, y0, w, h):
    # Cartel blanco crema con borde marron oscuro
    draw_rect(img, x0, y0, x0 + w - 1, y0 + h - 1, "O")
    draw_rect(img, x0 + 1, y0 + 1, x0 + w - 2, y0 + h - 2, "p")
    # Sombra inferior
    for x in range(x0 + 1, x0 + w - 1):
        px(img, x, y0 + h - 2, "q")
    # Manitos agarrando los costados
    stamp(img, ["OO", "sO", "OO"], x0 - 1, y0 + h // 2 - 1)
    stamp(img, ["OO", "Os", "OO"], x0 + w - 1, y0 + h // 2 - 1)


def draw_lighter_and_flame(img, x, y, phase=0):
    # Mechero metalico plateado
    stamp(img, [
        "OOOO",
        "OqpO",
        "OxqO",
        "OXxO",
        "OOOO",
    ], x, y)
    # Llama animada arriba del mechero
    if phase % 2 == 0:
        flame = [
            "..Y..",
            ".YyY.",
            "YoYoY",
            ".oYo.",
        ]
    else:
        flame = [
            ".Y...",
            ".YyY.",
            "YoYoY",
            ".oYo.",
        ]
    stamp(img, flame, x, y - 4)


# ---------- 8 Emotes Estaticos (PNG) ----------

def make_saludo():
    img = new_canvas()
    draw_monkey_bust(img, oy=1, eyes="wink", mouth="open", right_arm="wave", left_arm="down")
    px(img, 24, 9, "Y")
    px(img, 25, 10, "W")
    return img


def make_enojado():
    img = new_canvas()
    draw_monkey_bust(img, oy=1, eyes="angry", mouth="angry", angry_tint=True, blush=False)
    draw_anger_mark(img, 20, 3, big=True)
    return img


def make_amor():
    img = new_canvas()
    draw_monkey_bust(img, oy=0, eyes="happy", mouth="smile", blush=True)
    draw_heart(img, 10, 19)
    # Manitos abrazando el corazon
    stamp(img, ["OO", "sO", "OO"], 8, 21)
    stamp(img, ["OO", "Os", "OO"], 17, 21)
    # Corazoncito extra flotando
    stamp(img, ["r.r", "rRr", ".r."], 22, 4)
    return img


def make_lurk():
    img = new_canvas()
    # Monito espiando de reojo detras de un cartel de LURK
    draw_monkey_bust(img, oy=-1, eyes="normal", mouth="flat", show_body=False, look_x=1, blush=False)
    # Hojitas chiquitas asomando atras a los costados para toque sigiloso
    stamp(img, [".O.", "GgO", "GO."], 1, 18)
    stamp(img, [".O.", "OgG", ".OG"], 24, 18)
    # Cartel blanco/crema centrado con borde oscuro (19x9 px)
    draw_sign_hands(img, 4, 17, 20, 10)
    # L U R K (3x5 px c/u + 1px de espacio = 15px de ancho, centrado en x=6..20)
    lurk_txt = [
        "V..V.V.VV..V.V.",
        "V..V.V.V.V.VV..",
        "V..V.V.VV..V.V.",
        "V..V.V.V.V.V.V.",
        "VV..V..V.V.V.V.",
    ]
    # Redibujamos L U R K bien nitida y con sombra suave para maxima lectura en 28x28
    letters = {
        "L": [
            "V..",
            "V..",
            "V..",
            "V..",
            "VVV",
        ],
        "U": [
            "V.V",
            "V.V",
            "V.V",
            "V.V",
            "VVV",
        ],
        "R": [
            "VV.",
            "V.V",
            "VV.",
            "V.V",
            "V.V",
        ],
        "K": [
            "V.V",
            "V.V",
            "VV.",
            "V.V",
            "V.V",
        ],
    }
    lx = 6
    ly = 19
    for ch in "LURK":
        pat = letters[ch]
        for r, row in enumerate(pat):
            for c, p in enumerate(row):
                if p == "V":
                    px(img, lx + c, ly + r + 1, "v")  # brillo violeta sutil abajo
        for r, row in enumerate(pat):
            for c, p in enumerate(row):
                if p == "V":
                    px(img, lx + c, ly + r, "V")
        lx += 4
    return img


def make_sueno():
    img = new_canvas()
    draw_monkey_bust(img, oy=2, eyes="sleepy", mouth="o", blush=True)
    # Z grande y z chica celestes
    z_big = [
        "aaaa",
        "..a.",
        ".a..",
        "aaaa",
    ]
    z_sm = [
        "AAA",
        ".A.",
        "AAA",
    ]
    stamp(img, z_big, 20, 2)
    stamp(img, z_sm, 24, 8)
    return img


def make_payaso():
    img = new_canvas()
    draw_monkey_bust(img, oy=2, eyes="normal", mouth="smile", blush=True)
    # Peluca afro colorida conectada abrazando la cabeza y las orejas
    wig = [
        "....OO..OO..OO....",
        "...OrROOyYOoaAO...",
        "..OrrrOyyyyOaaaO..",
        ".OrrRO.OOOO.OaAAO.",
        "OrrrO........OaaaO",
        "OyyYO........OrrRO",
        "OyyO..........OyyO",
        ".OO............OO.",
    ]
    stamp(img, wig, 5, 4)
    # Nariz roja grande de payaso
    stamp(img, [
        ".OO.",
        "ORrO",
        "OrrO",
        ".OO.",
    ], 12, 14)
    # Moñito colorinche en el cuello
    stamp(img, ["r.y.a", "ryaya", "r.y.a"], 11, 22)
    return img


def make_f():
    img = new_canvas()
    draw_monkey_bust(img, oy=-1, eyes="sad", mouth="flat", blush=False)
    # Cartel blanco con F roja grande
    draw_sign_hands(img, 7, 17, 14, 10)
    f_letter = [
        "RRRRR",
        "r....",
        "rrrr.",
        "r....",
        "r....",
    ]
    stamp(img, f_letter, 12, 19)
    # Hacerla roja solida y super legible
    for dy, row in enumerate(["rrrrr", "r....", "rrrr.", "r....", "r...."]):
        for dx, ch in enumerate(row):
            if ch == "r":
                px(img, 12 + dx, 19 + dy, "r")
                px(img, 13 + dx if dx == 0 else 12 + dx, 19 + dy, "D" if dy == 4 else "r")
    return img


def make_gg():
    img = new_canvas()
    draw_monkey_bust(img, oy=-1, eyes="sparkle", mouth="open", blush=True)
    # Cartel blanco con GG verde grande (#4ade80)
    draw_sign_hands(img, 4, 17, 20, 10)
    gg = [
        ".ggg...ggg.",
        "g...g.g...g",
        "g.ggg.g.ggg",
        "g...g.g...g",
        ".ggg...ggg.",
    ]
    # Borde oscuro suave detras para contraste maximo sobre blanco
    for r, row in enumerate(gg):
        for c, ch in enumerate(row):
            if ch == "g":
                px(img, 8 + c, 19 + r + 1, "k")
    stamp(img, gg, 8, 19)
    return img


# ---------- 5 Emotes Animados (GIF) ----------

def make_baile():
    frames = []
    for i in range(8):
        img = new_canvas()
        ox = [-1, -1, 0, 1, 1, 1, 0, -1][i]
        oy = [0, -1, 0, -1, 0, -1, 0, -1][i]
        la = "up" if i < 4 else "down"
        ra = "down" if i < 4 else "up"
        draw_monkey_bust(
            img,
            ox=ox,
            oy=oy,
            eyes="happy" if i in (1, 5) else "normal",
            mouth="open",
            left_arm=la,
            right_arm=ra,
            tail_phase=i,
        )
        # Estrellitas bailando
        if i % 2 == 0:
            px(img, 4, 4, "Y")
            px(img, 24, 6, "g")
        else:
            px(img, 23, 3, "Y")
            px(img, 3, 7, "a")
        frames.append(img)
    return frames, 120


def make_musica():
    frames = []
    for i in range(8):
        img = new_canvas()
        bob = [0, 1, 0, -1, 0, 1, 0, -1][i]
        draw_monkey_bust(img, oy=bob, eyes="happy", mouth="open", blush=True)
        draw_headphones(img, oy=bob)
        # Notas musicales subiendo
        draw_music_note(img, 2, 10 - (i % 4) * 2, "a")
        draw_music_note(img, 23, 8 - ((i + 2) % 4) * 2, "v")
        frames.append(img)
    return frames, 125


def make_spin():
    """Giro horizontal 360° en 8 frames (espejado/compresion chibi)."""
    base_front = new_canvas()
    draw_monkey_bust(base_front, eyes="happy", mouth="open", blush=True)

    # Espalda del monito
    base_back = new_canvas()
    stamp(base_back, [".OO..", "OmmO.", "OmmO.", "OdmO.", ".OO.."], 2, 10)
    stamp(base_back, ["..OO.", ".OmmO", ".OmmO", ".OmdO", "..OO."], 21, 10)
    stamp(base_back, [
        "...OOOOOOOOOO...",
        "..OdmllllllmdO..",
        "..OdmmmmmmmmddO.",
        ".OddmmmmmmmmddO.",
        ".OdmmddmmddmmdO.",
        "..OOOOOOOOOOOO..",
    ], 6, 20)
    stamp(base_back, [
        "......OO........",
        "....OOlhlOO.....",
        "..OOlhhllmlOO...",
        ".OlhhllmmllmlO..",
        ".OlmllllllllmO..",
        ".OmmllllllllmO..",
        ".OmmllllllllmO..",
        ".OmmmmmmmmmmmO..",
        ".OmmmmmmmmmmmO..",
        ".OdmmmmmmmmmdO..",
        ".OdmmmmmmmmmdO..",
        "..OddmmmmmmddO..",
        "...OOOOOOOOOO...",
    ], 7, 6)
    # Colita visible en la espalda
    stamp(base_back, ["OO", "lO", "mO", "OO"], 13, 22)

    widths = [28, 20, 10, 20, 28, 20, 10, 20]
    sources = [base_front, base_front, base_back, base_back, base_back, base_back, base_front, base_front]
    frames = []
    for i, (w, src) in enumerate(zip(widths, sources)):
        img = new_canvas()
        if i in (2, 6):
            # Perfil super angosto con orejita
            squish = src.resize((w, 28), Image.NEAREST)
        else:
            squish = src.resize((w, 28), Image.NEAREST)
        if i in (3, 4, 5):
            squish = squish.transpose(Image.FLIP_LEFT_RIGHT)
        y_off = -1 if i % 2 == 1 else 0
        img.paste(squish, ((CANVAS - w) // 2, y_off), squish)
        # Lineas de velocidad sutiles en giro
        if i in (2, 6):
            px(img, 4, 14, "W")
            px(img, 5, 14, "a")
            px(img, 22, 12, "W")
            px(img, 23, 12, "a")
        frames.append(img)
    return frames, 95


def make_fuego():
    """Sosteniendo un mechero encendido como en un recital."""
    frames = []
    for i in range(8):
        img = new_canvas()
        sway = [-1, -1, 0, 1, 1, 1, 0, -1][i]
        draw_monkey_bust(img, ox=0, oy=1, eyes="happy", mouth="smile", warm_glow=True, blush=True)
        # Brazo levantando el mechero balanceandose suave
        lx = 21 + sway
        ly = 13
        stamp(img, ["OO", "mO", "lO", "sO"], lx + 1, ly + 4)
        draw_lighter_and_flame(img, lx, ly, phase=i)
        # Chispita extra de concierto
        if i in (1, 5):
            px(img, lx - 1, ly - 3, "Y")
        if i in (3, 7):
            px(img, lx + 4, ly - 4, "o")
        frames.append(img)
    return frames, 130


def make_enojado_gif():
    """Enojado temblando de bronca con vapor saliendo de las orejas."""
    frames = []
    for i in range(8):
        img = new_canvas()
        sx = [-1, 1, -1, 1, 0, -1, 1, 0][i]
        sy = [0, 0, 1, 0, -1, 0, 1, 0][i]
        draw_monkey_bust(
            img,
            ox=sx,
            oy=1 + sy,
            eyes="angry",
            mouth="shout" if i % 2 == 0 else "angry",
            angry_tint=True,
            blush=False,
        )
        # Venita latiendo
        draw_anger_mark(img, 20 + sx, 2 + sy, big=(i % 2 == 0))
        # Vapor blanco saliendo por los costados
        steam_off = i % 3
        px(img, 2, 10 - steam_off, "W")
        px(img, 1, 9 - steam_off, "q")
        px(img, 25, 10 - steam_off, "W")
        px(img, 26, 9 - steam_off, "q")
        frames.append(img)
    return frames, 80


def make_saludo_gif():
    """Monito saludando feliz con la manito de lado a lado, guiño y colita."""
    frames = []
    for i in range(8):
        img = new_canvas()
        oy = [0, -1, 0, -1, 0, -1, 0, -1][i]
        wink = i in (2, 3, 6, 7)
        eyes = "wink" if wink else "normal"
        mouth = "open" if i in (1, 2, 5, 6) else "smile"
        draw_monkey_bust(
            img,
            ox=-2,
            oy=1 + oy,
            eyes=eyes,
            mouth=mouth,
            left_arm="down",
            right_arm=None,
            tail_phase=i,
        )
        # Brazo derecho bien visible saludando claramente de un lado al otro
        phase = i % 4
        if phase == 0:  # mano al medio-alto
            stamp(img, [
                "..OO..",
                ".OssO.",
                ".OcsO.",
                "OlmO..",
                "OO....",
            ], 21, 13 + oy)
            px(img, 24, 9 + oy, "Y")
        elif phase == 1:  # mano inclinada afuera (hola!)
            stamp(img, [
                "...OO.",
                "..OssO",
                ".OcsO.",
                "OlmO..",
                "OO....",
            ], 21, 12 + oy)
            px(img, 22, 10 + oy, "W")
            px(img, 26, 9 + oy, "Y")
        elif phase == 2:  # mano al medio-bajo
            stamp(img, [
                "..OO..",
                ".OssO.",
                ".OcsO.",
                "OlmO..",
                "OO....",
            ], 21, 14 + oy)
            px(img, 25, 11 + oy, "W")
        else:  # mano inclinada adentro
            stamp(img, [
                ".OO...",
                ".OssO.",
                ".OcsO.",
                "OlmO..",
                "OO....",
            ], 21, 13 + oy)
            px(img, 26, 11 + oy, "Y")
        frames.append(img)
    return frames, 115


# ---------- Export ----------

STATIC_EMOTES = [
    ("saludo", make_saludo),
    ("enojado", make_enojado),
    ("amor", make_amor),
    ("lurk", make_lurk),
    ("sueno", make_sueno),
    ("payaso", make_payaso),
    ("f", make_f),
    ("gg", make_gg),
]

ANIM_EMOTES = [
    ("saludo_gif", make_saludo_gif),
    ("baile", make_baile),
    ("musica", make_musica),
    ("spin", make_spin),
    ("fuego", make_fuego),
    ("enojado_gif", make_enojado_gif),
]


def save_gif(frames_scaled, path, duration):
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


def main():
    preview_items = []

    for name, fn in STATIC_EMOTES:
        im = fn()
        for sz in SIZES:
            out = im if sz == CANVAS else im.resize((sz, sz), Image.NEAREST)
            path = os.path.join(PNG_DIR, f"{name}_{sz}.png")
            out.save(path, "PNG")
        preview_items.append((name, "PNG", im))
        print(f"[OK] PNG {name}: 28/56/112")

    for name, fn in ANIM_EMOTES:
        frames, dur = fn()
        for sz in SIZES:
            scaled = frames if sz == CANVAS else [f.resize((sz, sz), Image.NEAREST) for f in frames]
            path = os.path.join(GIF_DIR, f"{name}_{sz}.gif")
            save_gif(scaled, path, dur)
        preview_items.append((name, "GIF", frames[0]))
        print(f"[OK] GIF {name}: {len(frames)} frames, {dur}ms -> 28/56/112")

    # Hoja de contacto mostrando fondo oscuro de Twitch (#18181b) y fondo claro (#ffffff)
    cols = 5
    rows = (len(preview_items) + cols - 1) // cols
    cell_w, cell_h = 180, 150
    pad = 16
    sheet = Image.new("RGBA", (cols * cell_w + pad * 2, rows * cell_h + pad * 2), (24, 24, 27, 255))
    draw = ImageDraw.Draw(sheet)

    for idx, (name, kind, im) in enumerate(preview_items):
        r, c = divmod(idx, cols)
        x0 = pad + c * cell_w
        y0 = pad + r * cell_h
        # Fondo oscuro chat Twitch
        draw.rectangle([x0 + 6, y0 + 6, x0 + 114, y0 + 114], fill=(24, 24, 27, 255), outline=(63, 63, 70, 255))
        up_big = im.resize((84, 84), Image.NEAREST)
        sheet.paste(up_big, (x0 + 18, y0 + 18), up_big)
        # Muestra real 28x28 en fondo claro
        draw.rectangle([x0 + 122, y0 + 20, x0 + 162, y0 + 60], fill=(247, 247, 248, 255))
        sheet.paste(im, (x0 + 128, y0 + 26), im)
        # Muestra real 28x28 en fondo oscuro
        draw.rectangle([x0 + 122, y0 + 68, x0 + 162, y0 + 108], fill=(14, 14, 16, 255), outline=(63, 63, 70, 255))
        sheet.paste(im, (x0 + 128, y0 + 74), im)
        draw.text((x0 + 10, y0 + 122), f"{name.upper()} ({kind})", fill=(244, 244, 245, 255))

    sheet_path = os.path.join(BASE_DIR, "preview_emotes.png")
    sheet.save(sheet_path)
    print(f"[OK] Preview saved: {sheet_path}")


if __name__ == "__main__":
    main()
