#!/usr/bin/env python3
"""
Synthesize the eight original samples for the collection.

Deterministic (fixed seed) so the WAVs are reproducible. 22.05 kHz, 16-bit mono,
peaks at -3 dBFS, TPDF dither, loops wrap their tails so they repeat without a
click. Well under the EP-2350's ~1 MB disk limit per pack.

    python3 tools/generate_samples.py          # writes into build/samples/
"""
import os
import wave

import numpy as np

SR = 22050
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "build", "samples")
rng = np.random.default_rng(2350)


def t(sec):
    return np.arange(int(sec * SR)) / SR


def env(n, attack=0.002, decay=0.2):
    x = np.arange(n) / SR
    a = np.clip(x / max(attack, 1e-6), 0, 1)
    return a * np.exp(-x / decay)


def onepole_lp(x, cutoff):
    """Simple one-pole low-pass; cutoff in Hz (scalar or array)."""
    cutoff = np.broadcast_to(cutoff, x.shape)
    y = np.zeros_like(x)
    prev = 0.0
    k = 1 - np.exp(-2 * np.pi * cutoff / SR)
    for i in range(len(x)):
        prev += k[i] * (x[i] - prev)
        y[i] = prev
    return y


def hp(x, cutoff):
    return x - onepole_lp(x, cutoff)


def kick(length=0.45, f0=150, f1=48, punch=0.03, decay=0.18):
    x = t(length)
    freq = f1 + (f0 - f1) * np.exp(-x / punch)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    return np.sin(phase) * env(len(x), 0.001, decay)


def clap(length=0.3, tone=1800):
    n = int(length * SR)
    noise = rng.standard_normal(n)
    body = hp(onepole_lp(noise, tone * 2), tone * 0.5)
    e = np.zeros(n)
    for off in (0.0, 0.011, 0.022):  # the classic triple-flam onset
        s = int(off * SR)
        e[s:] += env(n - s, 0.0005, 0.012)
    e += env(n, 0.03, 0.09) * 0.6
    return body * e


def hat(length=0.12, decay=0.04):
    n = int(length * SR)
    return hp(rng.standard_normal(n), 6000) * env(n, 0.0005, decay)


def place(buf, sound, at_sec, gain=1.0, wrap=False):
    s = int(at_sec * SR)
    e = min(len(buf), s + len(sound))
    buf[s:e] += sound[: e - s] * gain
    rest = sound[e - s:]
    if wrap and len(rest):  # loop: tails continue at the start of the loop
        buf[: len(rest)] += rest * gain


def normalize(x, peak=0.708):  # -3 dBFS
    m = np.max(np.abs(x))
    return x if m == 0 else x / m * peak


def fade(x, ms=4):
    n = int(ms / 1000 * SR)
    x = x.copy()
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


def write(name, x):
    os.makedirs(OUT, exist_ok=True)
    tpdf = (rng.random(len(x)) - rng.random(len(x))) / 32768  # TPDF dither, 1 LSB
    data = np.round(np.clip(x + tpdf, -1, 1) * 32767).astype("<i2")
    path = os.path.join(OUT, name + ".wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    return path


# --------------------------- HOUSE OF MOTION ------------------------------

def motion_groove_loop(bpm=124):
    beat = 60 / bpm
    buf = np.zeros(int(beat * 8 * SR))  # exactly 2 bars -> seamless loop
    for b in range(8):
        place(buf, kick(), b * beat, 1.0, True)
        place(buf, hat(0.2, 0.07), b * beat + beat / 2, 0.35, True)       # offbeat open hat
        place(buf, hat(0.05, 0.015), b * beat + beat * 0.25, 0.15, True)  # shuffle tick
        place(buf, hat(0.05, 0.015), b * beat + beat * 0.75, 0.15, True)
        if b % 2 == 1:
            place(buf, clap(), b * beat, 0.55, True)
    return normalize(np.tanh(buf * 1.3))  # gentle glue


def disco_stab():
    x = t(0.7)
    notes = [220.0, 261.63, 329.63, 392.0]  # A minor 7
    s = sum(2 * ((x * f) % 1) - 1 for f in notes)          # saws
    s += sum(2 * ((x * f * 1.004) % 1) - 1 for f in notes)  # detuned layer
    cutoff = 600 + 5000 * np.exp(-x / 0.08)                 # filter blip
    s = onepole_lp(onepole_lp(s, cutoff), cutoff)
    return fade(normalize(s * env(len(x), 0.003, 0.22)))


def dancefloor_riser():
    x = t(4.0)
    n = rng.standard_normal(len(x))
    cutoff = 300 * (40 ** (x / x[-1]))  # 300 Hz -> 12 kHz, exponential
    s = onepole_lp(n, cutoff)
    s = hp(s, 150)
    tone = np.sin(2 * np.pi * np.cumsum(200 * (4 ** (x / x[-1]))) / SR) * 0.25
    amp = (x / x[-1]) ** 1.5
    return fade(normalize((s + tone) * amp), 15)


def clap_roll():
    buf = np.zeros(int(0.9 * SR))
    for i, at in enumerate((0.0, 0.24, 0.42, 0.54, 0.62)):
        place(buf, clap(0.28, 1600 + i * 200), at, 0.6 + i * 0.1)
    return fade(normalize(buf))


# ------------------------ AFTERHOURS TRANSMISSION --------------------------

def warehouse_loop(bpm=122):
    beat = 60 / bpm
    buf = np.zeros(int(beat * 8 * SR))
    rumble = onepole_lp(rng.standard_normal(int(beat * SR)), 90)
    rumble = normalize(rumble, 1.0) * env(len(rumble), 0.05, 0.25)
    for b in range(8):
        place(buf, kick(0.5, 120, 42, 0.025, 0.22), b * beat, 1.0, True)
        place(buf, rumble, b * beat + beat * 0.25, 0.45, True)
        place(buf, metal_tick(), b * beat + beat * 0.5, 0.18, True)
        if b in (3, 7):
            place(buf, metal_tick(), b * beat + beat * 0.75, 0.12, True)
    return normalize(np.tanh(buf * 1.6))


def metal_tick():
    x = t(0.08)
    s = sum(np.sin(2 * np.pi * f * x) for f in (3170, 4410, 5920, 7730))
    return s * env(len(x), 0.0005, 0.015) / 4


def metal_hit():
    x = t(1.6)
    partials = [(187, 1.0), (311, 0.7), (523, 0.6), (839, 0.5), (1297, 0.35), (2117, 0.25)]
    s = sum(a * np.sin(2 * np.pi * f * x) * np.exp(-x / (0.6 / (1 + i * 0.4)))
            for i, (f, a) in enumerate(partials))
    s += hp(rng.standard_normal(len(x)), 3000) * env(len(x), 0.0005, 0.02) * 0.5
    return fade(normalize(np.tanh(s * 1.5)), 10)


def sub_drop():
    x = t(1.8)
    freq = 30 + 90 * np.exp(-x / 0.35)
    s = np.sin(2 * np.pi * np.cumsum(freq) / SR)
    s = np.tanh(s * 1.4) * env(len(x), 0.005, 0.7)
    return fade(normalize(s), 10)


def blackout_drone():
    x = t(4.0)
    s = (np.sin(2 * np.pi * 55 * x) + 0.7 * np.sin(2 * np.pi * 55.6 * x)
         + 0.35 * np.sin(2 * np.pi * 82.4 * x))
    air = onepole_lp(rng.standard_normal(len(x)), 400) * 0.6
    s = np.tanh((s + air) * 0.8)
    swell = np.clip(x / 0.6, 0, 1)
    return fade(normalize(s * swell, 0.6), 30)  # dense, so peak lower


GENERATORS = {
    "motion-groove-loop": motion_groove_loop,
    "disco-stab": disco_stab,
    "dancefloor-riser": dancefloor_riser,
    "clap-roll": clap_roll,
    "warehouse-loop": warehouse_loop,
    "metal-hit": metal_hit,
    "sub-drop": sub_drop,
    "blackout-drone": blackout_drone,
}


def main():
    for name, fn in GENERATORS.items():
        p = write(name, fn())
        print(f"{os.path.getsize(p):>8} bytes  {os.path.relpath(p, ROOT)}")


if __name__ == "__main__":
    main()
