#!/usr/bin/env python3
"""
Check every fx-mic disk in the repo against the EP-2350 rules from
teenage.engineering/guides/ep-2350. Exit code 1 on any error.

Checks: strict JSON, required keys, pos 0-3 unique, known effect names,
once-per-chain effects, documented parameter ranges (including the value a
handle at 100% or a shake would reach), handle/shake/lfo/trigger rows exist,
sample files named 1-4.wav, valid WAV format, and total disk size ≈1 MB.
"""
import glob
import json
import os
import sys
import wave

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISK_LIMIT = 1_000_000

RANGES = {
    "DIST": {"amount": (0, 40), "lowpass-cutoff": (0, 1), "highpass-cutoff": (0, 1),
             "mix": (0, 1)},
    "LOWPASS": {"cutoff": (0, 1)},
    "HIGHPASS": {"cutoff": (0, 1)},
    "DELAY": {"time": (0, 1.1), "lowpass-cutoff": (0, 1), "highpass-cutoff": (0, 1),
              "wet-level": (0, 1), "dry-level": (0, 1), "echo": (0, 1),
              "cross-feed": (0, 1), "balance": (0, 1)},
    "REVERB": {"dry-level": (0, 1), "wet-level": (0, 1), "time": (0, 1),
               "spring-mix": (0, 1), "highpass-cutoff": (0, 1)},
    "EQUALISER": {"CUTOFF": (0, 1), "Q": (0, 1), "GAIN": (-1, 1)},
    "HARMONY": {"dry-level": (0, 1), "pitch": (0.5, 2.0)},
    "SAMPLE": {"speed": (0, 4), "pitch": (-24, 24), "level": (0, 1), "balance": (0, 1)},
    "SPRING-MIX": {"highpass-cutoff": (0, 1)},
    "RING": {"frequency": (0, 20000), "mix": (0, 1)},
    "SSB": {"frequency": (-20000, 20000)},
}
ONCE = {"DELAY", "REVERB", "HARMONY", "SSB"}
PLAYMODES = {"oneshot", "hold", "startstop"}
LFO_SHAPES = {"sine", "square", "sawtooth", "random"}

errors, warnings = [], []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def check_mod(where, block, chain, kind):
    if block is None:
        return
    if kind == "handle" and block.get("target") == "lfo":
        if block.get("param") != "speed":
            warnings.append(f"{where} handle→lfo param '{block.get('param')}' is undocumented")
        return
    row = block.get("row")
    if not isinstance(row, int) or not 0 <= row < len(chain):
        err(where, f"{kind} row {row} not in chain")
        return
    fx = chain[row]["effect"]
    param = block.get("param")
    if kind == "trigger":
        return
    if param not in RANGES.get(fx, {}):
        err(where, f"{kind} param '{param}' not valid for {fx}")
        return
    lo, hi = RANGES[fx][param]
    base = chain[row].get(param)
    depth = block.get("depth", 0)
    if base is not None and kind in ("handle", "shake"):
        reach = base + depth
        if not lo - 1e-9 <= reach <= hi + 1e-9:
            err(where, f"{kind} drives {fx}.{param} to {reach:.3f}, outside {lo}..{hi}")
    if kind == "lfo" and block.get("shape") not in LFO_SHAPES:
        err(where, f"lfo shape '{block.get('shape')}'")


def check_disk(disk):
    where = os.path.relpath(disk, ROOT)
    cfg_path = os.path.join(disk, "config.json")
    try:
        with open(cfg_path) as f:
            cfg = json.load(f)
    except Exception as e:  # noqa: BLE001
        err(where, f"config.json does not parse: {e}")
        return
    for key in ("name", "presets"):
        if key not in cfg:
            err(where, f"missing '{key}'")

    seen = set()
    for p in cfg.get("presets", []):
        pw = f"{where} [{p.get('name')}]"
        pos = p.get("pos")
        if pos not in range(4) or pos in seen:
            err(pw, f"bad or duplicate pos {pos}")
        seen.add(pos)
        chain = p.get("list", [])
        counts = {}
        for e in chain:
            fx = e.get("effect")
            if fx not in RANGES:
                err(pw, f"unknown effect '{fx}'")
                continue
            counts[fx] = counts.get(fx, 0) + 1
            for k, v in e.items():
                if k in ("effect", "BUS"):
                    continue
                if k not in RANGES[fx]:
                    err(pw, f"{fx} has unknown param '{k}'")
                    continue
                lo, hi = RANGES[fx][k]
                if not lo <= v <= hi:
                    err(pw, f"{fx}.{k}={v} outside {lo}..{hi}")
        for fx in ONCE:
            if counts.get(fx, 0) > 1:
                err(pw, f"{fx} used more than once")
        for kind in ("handle", "shake", "lfo", "trigger"):
            check_mod(pw, p.get(kind), chain, kind)

    total = 0
    for s in cfg.get("samples", []):
        fn = s.get("file", "")
        if fn not in {f"{i}.wav" for i in range(1, 5)}:
            err(where, f"sample file '{fn}' must be 1.wav-4.wav")
        if s.get("playmode") not in PLAYMODES:
            err(where, f"sample {fn} playmode '{s.get('playmode')}'")
        path = os.path.join(disk, fn)
        if not os.path.exists(path):
            err(where, f"missing {fn}")
            continue
        try:
            with wave.open(path) as w:
                if w.getnchannels() not in (1, 2) or w.getframerate() > 96000:
                    err(where, f"{fn} format not allowed")
        except wave.Error as e:
            err(where, f"{fn} unreadable: {e}")
    for fn in os.listdir(disk):
        total += os.path.getsize(os.path.join(disk, fn))
    if total > DISK_LIMIT:
        err(where, f"disk is {total} bytes, over ~1 MB")
    print(f"  {where}: {len(cfg.get('presets', []))} presets, {total / 1000:.0f} KB")


def main():
    disks = sorted(glob.glob(os.path.join(ROOT, "*", "fx-mic-disk-*")))
    if not disks:
        sys.exit("no fx-mic disks found — run tools/build.py")
    print("Validating EP-2350 disks:")
    for d in disks:
        check_disk(d)
    for w in warnings:
        print("  warning:", w)
    if errors:
        print("\nERRORS:")
        for e in errors:
            print("  ", e)
        sys.exit(1)
    print("All disks pass.")


if __name__ == "__main__":
    main()
