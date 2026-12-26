#!/usr/bin/env python3
"""
Sintetizador de efectos de sonido chiptune 16-bit (.wav) para las alertas de Twitch.
Usa solo la librería estándar de Python (wave, struct, math, random).
"""

import math
import os
import random
import struct
import wave

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE_DIR, "assets", "sounds")
os.makedirs(OUT_DIR, exist_ok=True)

SR = 44100


def note_freq(name):
    notes = {
        "C": -9, "C#": -8, "D": -7, "D#": -6, "E": -5, "F": -4,
        "F#": -3, "G": -2, "G#": -1, "A": 0, "A#": 1, "B": 2,
    }
    if name[-1].isdigit():
        octave = int(name[-1])
        pitch = name[:-1]
    else:
        raise ValueError(name)
    semitones = notes[pitch] + (octave - 4) * 12
    return 440.0 * (2.0 ** (semitones / 12.0))


def osc(phase, kind="pulse25"):
    p = phase % 1.0
    if kind == "square":
        return 1.0 if p < 0.5 else -1.0
    elif kind == "pulse25":
        return 1.0 if p < 0.25 else -1.0
    elif kind == "pulse12":
        return 1.0 if p < 0.125 else -1.0
    elif kind == "tri":
        return 4.0 * abs(p - 0.5) - 1.0
    elif kind == "sine":
        return math.sin(2.0 * math.pi * p)
    elif kind == "noise":
        return random.uniform(-1.0, 1.0)
    return 0.0


def adsr(t, dur, a=0.01, d=0.06, s=0.65, r=0.08):
    if t < a:
        return t / max(a, 1e-6)
    if t < a + d:
        return 1.0 - (1.0 - s) * ((t - a) / max(d, 1e-6))
    if t < dur - r:
        return s
    rem = max(0.0, dur - t)
    return s * (rem / max(r, 1e-6))


def render_notes(notes_spec, total_dur=None):
    """
    notes_spec: lista de dicts {start, dur, freq, end_freq?, wave, vol, vibrato?}
    """
    if total_dur is None:
        total_dur = max(n["start"] + n["dur"] for n in notes_spec) + 0.06
    n_samples = int(total_dur * SR)
    buf = [0.0] * n_samples

    for spec in notes_spec:
        start_i = int(spec["start"] * SR)
        dur = spec["dur"]
        len_i = int(dur * SR)
        f0 = spec["freq"]
        f1 = spec.get("end_freq", f0)
        kind = spec.get("wave", "pulse25")
        vol = spec.get("vol", 0.32)
        vib = spec.get("vibrato", 0.0)
        a = spec.get("a", 0.008)
        d = spec.get("d", 0.04)
        s = spec.get("s", 0.65)
        r = spec.get("r", min(0.08, dur * 0.45))
        phase = 0.0

        for j in range(len_i):
            idx = start_i + j
            if idx >= n_samples:
                break
            t = j / SR
            frac = t / max(dur, 1e-6)
            freq = f0 + (f1 - f0) * frac
            if vib:
                freq *= 1.0 + vib * math.sin(2.0 * math.pi * 6.5 * t)
            phase += freq / SR
            env = adsr(t, dur, a=a, d=d, s=s, r=r)
            buf[idx] += osc(phase, kind) * env * vol

    # Filtro pasa-bajos suave (1 polo) para sonar cálido tipo 16-bit SNES/GBA
    alpha = 0.32
    y = 0.0
    for i in range(n_samples):
        y = y + alpha * (buf[i] - y)
        buf[i] = y

    # Normalizar con headroom seguro (-1.5 dB)
    peak = max((abs(x) for x in buf), default=1.0)
    target = 0.84
    if peak > 0:
        gain = min(target / peak, 1.2)
        buf = [max(-0.99, min(0.99, x * gain)) for x in buf]
    return buf


def save_wav(samples, path):
    with wave.open(path, "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        frames = bytearray()
        for s in samples:
            frames.extend(struct.pack("<h", int(s * 32767)))
        wf.writeframes(frames)


def sfx_follow():
    # Chime alegre ascendente de 3 notas + armonía suave
    n = [
        {"start": 0.00, "dur": 0.14, "freq": note_freq("E5"), "wave": "pulse25", "vol": 0.34},
        {"start": 0.11, "dur": 0.14, "freq": note_freq("G5"), "wave": "pulse25", "vol": 0.34},
        {"start": 0.22, "dur": 0.38, "freq": note_freq("C6"), "wave": "pulse25", "vol": 0.38, "vibrato": 0.008},
        {"start": 0.22, "dur": 0.38, "freq": note_freq("E5"), "wave": "tri", "vol": 0.30},
    ]
    return render_notes(n)


def sfx_sub():
    # Fanfarria 16-bit tipo level-up
    n = [
        {"start": 0.00, "dur": 0.11, "freq": note_freq("C5"), "wave": "pulse25", "vol": 0.32},
        {"start": 0.10, "dur": 0.11, "freq": note_freq("E5"), "wave": "pulse25", "vol": 0.32},
        {"start": 0.20, "dur": 0.11, "freq": note_freq("G5"), "wave": "pulse25", "vol": 0.34},
        {"start": 0.31, "dur": 0.16, "freq": note_freq("C6"), "wave": "square", "vol": 0.30},
        {"start": 0.45, "dur": 0.10, "freq": note_freq("G5"), "wave": "pulse25", "vol": 0.28},
        {"start": 0.54, "dur": 0.52, "freq": note_freq("C6"), "wave": "pulse25", "vol": 0.38, "vibrato": 0.01},
        # Acorde base triangular
        {"start": 0.54, "dur": 0.52, "freq": note_freq("C4"), "wave": "tri", "vol": 0.34},
        {"start": 0.54, "dur": 0.52, "freq": note_freq("E4"), "wave": "tri", "vol": 0.25},
        {"start": 0.54, "dur": 0.52, "freq": note_freq("G4"), "wave": "tri", "vol": 0.25},
    ]
    return render_notes(n)


def sfx_resub():
    # Arpegio festivo cálido
    seq = ["D5", "F#5", "A5", "D6", "B5", "A5", "D6"]
    n = []
    t = 0.0
    for i, pitch in enumerate(seq):
        dur = 0.11 if i < len(seq) - 1 else 0.46
        n.append({
            "start": t,
            "dur": dur,
            "freq": note_freq(pitch),
            "wave": "pulse25",
            "vol": 0.34,
            "vibrato": 0.008 if i == len(seq) - 1 else 0.0,
        })
        if i % 2 == 0:
            n.append({"start": t, "dur": dur + 0.06, "freq": note_freq("D4"), "wave": "tri", "vol": 0.24})
        t += 0.095 if i < len(seq) - 1 else 0.0
    return render_notes(n)


def sfx_gift():
    # Cajita mágica / doble moneda chispeante
    n = [
        {"start": 0.00, "dur": 0.09, "freq": note_freq("B5"), "wave": "pulse12", "vol": 0.28},
        {"start": 0.07, "dur": 0.18, "freq": note_freq("E6"), "wave": "pulse12", "vol": 0.32},
        {"start": 0.24, "dur": 0.09, "freq": note_freq("B5"), "wave": "pulse12", "vol": 0.28},
        {"start": 0.31, "dur": 0.22, "freq": note_freq("F#6"), "wave": "pulse12", "vol": 0.32},
        {"start": 0.48, "dur": 0.42, "freq": note_freq("B6"), "wave": "pulse25", "vol": 0.30, "vibrato": 0.012},
        {"start": 0.48, "dur": 0.42, "freq": note_freq("E5"), "wave": "tri", "vol": 0.30},
    ]
    return render_notes(n)


def sfx_bits():
    # Tintineo cristalino de gemas rápido
    pitches = ["E6", "G6", "B6", "E7", "G6", "C7", "E7"]
    n = []
    for i, p in enumerate(pitches):
        n.append({
            "start": i * 0.065,
            "dur": 0.14 if i < len(pitches) - 1 else 0.32,
            "freq": note_freq(p),
            "wave": "pulse12" if i % 2 == 0 else "tri",
            "vol": 0.28,
        })
    return render_notes(n)


def sfx_raid():
    # Redoble épico + acorde heroico retro
    random.seed(42)
    n = []
    # Redoble cortito
    for i in range(6):
        n.append({
            "start": i * 0.075,
            "dur": 0.055,
            "freq": 120,
            "wave": "noise",
            "vol": 0.14 + i * 0.025,
            "a": 0.002, "d": 0.02, "s": 0.3, "r": 0.03,
        })
    # Ascenso de aventura
    bass = [("C3", 0.45), ("G3", 0.56), ("C4", 0.68)]
    for p, st in bass:
        n.append({"start": st, "dur": 0.14, "freq": note_freq(p), "wave": "tri", "vol": 0.36})
    # Acorde final épico
    lead = [
        (0.76, "C5", "pulse25", 0.30),
        (0.76, "E5", "pulse25", 0.26),
        (0.76, "G5", "square", 0.24),
        (0.88, "C6", "pulse25", 0.36),
        (0.76, "C3", "tri", 0.40),
    ]
    for st, p, w, v in lead:
        n.append({"start": st, "dur": 0.62, "freq": note_freq(p), "wave": w, "vol": v, "vibrato": 0.01})
    return render_notes(n)


SOUNDS = [
    ("follow", sfx_follow),
    ("sub", sfx_sub),
    ("resub", sfx_resub),
    ("gift", sfx_gift),
    ("bits", sfx_bits),
    ("raid", sfx_raid),
]


def main():
    import shutil
    import subprocess

    ffmpeg = shutil.which("ffmpeg")
    for name, fn in SOUNDS:
        samples = fn()
        path = os.path.join(OUT_DIR, f"{name}.wav")
        save_wav(samples, path)
        dur = len(samples) / SR
        peak = max(abs(x) for x in samples)
        extra = ""
        if ffmpeg:
            mp3_path = os.path.join(OUT_DIR, f"{name}.mp3")
            ogg_path = os.path.join(OUT_DIR, f"{name}.ogg")
            subprocess.run(
                [ffmpeg, "-y", "-i", path, "-codec:a", "libmp3lame", "-b:a", "192k", "-loglevel", "error", mp3_path],
                check=True,
            )
            subprocess.run(
                [ffmpeg, "-y", "-i", path, "-codec:a", "libvorbis", "-q:a", "6", "-loglevel", "error", ogg_path],
                check=True,
            )
            extra = f" + mp3 ({os.path.getsize(mp3_path)} B) + ogg ({os.path.getsize(ogg_path)} B)"
        print(f"[OK] {name}.wav -> {dur:.2f}s, peak={peak:.2f}, size={os.path.getsize(path)} bytes{extra}")


if __name__ == "__main__":
    main()
