#!/usr/bin/env python3
"""
Build everything that ships from tools/presets.py.

    python3 tools/generate_samples.py   # synthesize WAVs into build/samples/
    python3 tools/build.py              # disks, FX refs, zips, docs
    python3 tools/validate.py           # check it all against the EP-2350 rules

Outputs per pack:
    <Pack>/fx-mic-disk/   config.json + 1.wav-4.wav   (copy these to the drive root)
    <Pack>/FX/            one preset JSON per effect
    <Pack>/Samples/       the four samples with descriptive names
    dist/<PACK>.zip       ready-to-copy pack: config.json, 1-4.wav, README.md
    dist/HOUSE_MUSIC_COLLECTION.zip   both packs + docs + licence
    Documentation/FX-Reference.md
"""
import json
import os
import shutil
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from presets import PACKS, PRESETS, SAMPLES  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE_SRC = os.path.join(ROOT, "build", "samples")
HUB_PAGE = "https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/house-music.html"
REPO = "https://github.com/SammiBabe666/EP2350-HOUSE-MUSIC-FX-COLLECTION"
ZIP_DATE = (2026, 12, 1, 0, 0, 0)  # fixed timestamp → byte-identical zips


def pack_presets(pack_key):
    return sorted((p for p in PRESETS if p["pack"] == pack_key), key=lambda p: p["slot"])


def slug(name):
    return name.lower().replace(" ", "-")


def preset_json(p):
    out = {"pos": p["slot"] - 1, "name": p["name"], "comment": p["comment"],
           "list": p["chain"], "handle": p["handle"], "shake": p["shake"]}
    if p.get("lfo"):
        out["lfo"] = p["lfo"]
    out["trigger"] = p["trigger"]
    return out


def config_for(pack_key):
    return {
        "name": PACKS[pack_key]["title"],
        "samples": [{"pos": s["pos"], "file": f"{s['pos'] + 1}.wav",
                     "playmode": s["playmode"]} for s in SAMPLES[pack_key]],
        "presets": [preset_json(p) for p in pack_presets(pack_key)],
    }


def config_text(pack_key):
    return json.dumps(config_for(pack_key), indent=2) + "\n"


def dump(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)
        f.write("\n")


MODE_TEXT = {"oneshot": "one-shot", "startstop": "start/stop loop", "hold": "hold"}


def pack_readme(pack_key):
    pk = PACKS[pack_key]
    lines = [
        f"# {pk['title']} — {pk['tagline']}",
        "",
        "HOUSE MUSIC collection by Nola Drift · custom FX pack for the teenage engineering "
        "EP-2350 FX MIC.",
        "",
        f"**{pk['genre']}**",
        "",
        pk["description"],
        "",
        "## The four presets (orange button)",
        "",
        "The orange button cycles **clean → 1 → 2 → 3 → 4**. Clean is the mic's built-in "
        "no-effect position: always completely unaffected.",
        "",
    ]
    for p in pack_presets(pack_key):
        lines += [
            f"### {p['slot']}. {p['name']}",
            "",
            p["purpose"],
            "",
            f"- **Handle:** {p['handle_text']} ({p['handle_min'].split(':')[0]} → "
            f"{p['handle_max'].split(':')[0]})",
            f"- **Shake:** {p['shake_text']}",
            f"- **LFO:** {p['lfo_text']}",
            f"- **Try it on:** {p['sources']}",
            "",
        ]
    lines += ["## The four samples (white picks, grey plays)", ""]
    for s in SAMPLES[pack_key]:
        lines.append(f"{s['pos'] + 1}. **{s['label']}** ({MODE_TEXT[s['playmode']]}): {s['desc']}")
    lines += [
        "",
        "Every chain starts with the SAMPLE block, so the samples run through whichever "
        "effect is active.",
        "",
        "## Install",
        "",
        "1. Update the mic to the latest firmware (teenage.engineering/downloads). "
        "Reload-on-eject needs firmware 1.0.5 or newer.",
        "2. Remove the lower lid, connect USB-C to your computer and press the handle to "
        "power on. The **fx-mic disk** drive appears.",
        "3. **Back up** everything already on the drive into a folder on your computer.",
        "4. Copy the five files in this folder (`config.json`, `1.wav`, `2.wav`, `3.wav`, "
        "`4.wav`) to the **root** of the drive, replacing what's there. Copy the files, "
        "not the folder. On a Mac, run `dot_clean \"/Volumes/fx-mic disk\"` before "
        "ejecting.",
        "5. Eject. The mic restarts with the pack.",
        "",
        "Want only the effects? Copy just `config.json`, but then the four WAVs must also "
        "be on the drive: the config names them.",
        "",
        "## Restore your original configuration",
        "",
        "Copy the files you backed up in step 3 back to the root of the drive, replacing "
        "this pack, and eject. teenage engineering doesn't publish a factory config file "
        "or a factory-reset procedure, so your backup is the way back: keep it.",
        "",
        "If the mic won't start after copying, connect it and **hold white + grey while "
        "it powers on**. That lets you reach the drive to fix or replace config.json.",
        "",
        "## Technical limitations",
        "",
        "- The EP-2350 has no gate, compressor, sidechain, resonance control or tempo "
        "sync. Pumps and chops are LFOs on a volume stage; acid resonance is a narrow EQ "
        "peak. They're free-running and tuned to ~124 BPM.",
        "- LFO speed and polarity aren't documented. Every value stays in range under the "
        "worst case (bipolar LFO, handle + shake + LFO stacked), so if your mic reads them "
        "differently, movements are simply smaller.",
        "- The output is line level and has no limiter. Set the volume knob under the lid "
        "with the handle fully pushed.",
        "- Statically validated against the official guide. Not yet confirmed on hardware.",
        "",
        "## Credits",
        "",
        f"Guide: {HUB_PAGE}  ",
        f"Source: {REPO}",
        "",
        "Samples (synthesized from scratch), presets and docs: CC BY 4.0, credit "
        "\"Nola Drift\". Free for any music, including commercial releases. No teenage "
        "engineering factory samples or other proprietary assets are included. Unofficial: "
        "EP-2350 and FX MIC are products of teenage engineering; this pack is not made, "
        "endorsed or supported by them.",
        "",
    ]
    return "\n".join(lines)


def zwrite(z, arcname, path=None, data=None):
    info = zipfile.ZipInfo(arcname, ZIP_DATE)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    if path is not None:
        with open(path, "rb") as f:
            data = f.read()
    z.writestr(info, data)


def build_pack(pack_key):
    pk = PACKS[pack_key]
    base = os.path.join(ROOT, pk["folder"])
    for sub in ("fx-mic-disk", "FX", "Samples"):
        shutil.rmtree(os.path.join(base, sub), ignore_errors=True)

    disk = os.path.join(base, "fx-mic-disk")
    os.makedirs(disk)
    with open(os.path.join(disk, "config.json"), "w") as f:
        f.write(config_text(pack_key))
    for s in SAMPLES[pack_key]:
        src = os.path.join(SAMPLE_SRC, s["name"] + ".wav")
        shutil.copy(src, os.path.join(disk, f"{s['pos'] + 1}.wav"))
        os.makedirs(os.path.join(base, "Samples"), exist_ok=True)
        shutil.copy(src, os.path.join(base, "Samples", f"{s['pos'] + 1}-{s['name']}.wav"))
    with open(os.path.join(base, "README.md"), "w") as f:
        f.write(pack_readme(pack_key))
    for p in pack_presets(pack_key):
        dump(preset_json(p), os.path.join(base, "FX", f"{p['slot']:02d}-{slug(p['name'])}.json"))

    os.makedirs(os.path.join(ROOT, "dist"), exist_ok=True)
    with zipfile.ZipFile(os.path.join(ROOT, "dist", pk["zip"] + ".zip"), "w") as z:
        zwrite(z, f"{pk['zip']}/config.json", os.path.join(disk, "config.json"))
        for i in range(1, 5):
            zwrite(z, f"{pk['zip']}/{i}.wav", os.path.join(disk, f"{i}.wav"))
        zwrite(z, f"{pk['zip']}/README.md", data=pack_readme(pack_key).encode())


def build_collection_zip():
    top = "HOUSE_MUSIC_COLLECTION"
    with zipfile.ZipFile(os.path.join(ROOT, "dist", top + ".zip"), "w") as z:
        for fn in ("README.md", "LICENSE"):
            zwrite(z, f"{top}/{fn}", os.path.join(ROOT, fn))
        for d in [PACKS[k]["folder"] for k in PACKS] + ["Documentation"]:
            for dirpath, _, files in sorted(os.walk(os.path.join(ROOT, d))):
                for fn in sorted(files):
                    full = os.path.join(dirpath, fn)
                    zwrite(z, f"{top}/{os.path.relpath(full, ROOT)}", full)


def fmt(b):
    return "none" if not b else "`" + json.dumps(b) + "`"


def write_reference():
    lines = [
        "# FX Reference — all 8 presets",
        "",
        "_Generated by `tools/build.py` from `tools/presets.py`. Edit the source, not "
        "this file._",
        "",
        "Clean is the orange button's built-in no-effect position on both packs: "
        "completely unaffected, and no config can change it. Presets 1–4 are config "
        "positions 0–3.",
        "",
        "Handle values assume the documented mapping (value = base + depth × handle "
        "position). LFO speed is treated as cycles per second at 124 BPM; the official "
        "guide gives no range.",
        "",
    ]
    for pack_key, pk in PACKS.items():
        lines += [f"## {pk['title']} — {pk['tagline']}", "", f"*{pk['genre']}*", "",
                  pk["description"], ""]
        for p in pack_presets(pack_key):
            chain = " → ".join(
                e["effect"] + (" (" + ", ".join(f"{k} {v}" for k, v in e.items()
                                                if k != "effect") + ")" if len(e) > 1 else "")
                for e in p["chain"])
            lines += [
                f"### {p['slot']}. {p['name']}",
                "",
                f"*{p['status']}*",
                "",
                f"1. **Effect name:** {p['name']}",
                f"2. **Musical purpose:** {p['purpose']}",
                f"3. **Sonic description:** {p['sonic']}",
                f"4. **Technical processing chain:** {p['processing']}",
                f"5. **EP-2350 parameters used:** {chain}. Handle {fmt(p['handle'])}; "
                f"shake {fmt(p['shake'])}; LFO {fmt(p.get('lfo'))}; trigger row 0.",
                "6. **Handle behaviour:**",
                f"   - Minimum: {p['handle_min']}",
                f"   - Midpoint: {p['handle_mid']}",
                f"   - Maximum: {p['handle_max']}",
                f"   - Curve: {p['curve']}",
                f"   - Live: {p['live']}",
                f"7. **Shake behaviour:** {p['shake_text']}",
                f"8. **Recommended source material:** {p['sources']}",
                f"9. **Recommended performance application:** {p['application']}",
                f"10. **Potential technical limitations:** {p['limits']}",
                "",
            ]
    with open(os.path.join(ROOT, "Documentation", "FX-Reference.md"), "w") as f:
        f.write("\n".join(lines))


def main():
    missing = [s["name"] for v in SAMPLES.values() for s in v
               if not os.path.exists(os.path.join(SAMPLE_SRC, s["name"] + ".wav"))]
    if missing:
        sys.exit("Run tools/generate_samples.py first (missing: " + ", ".join(missing) + ")")
    shutil.rmtree(os.path.join(ROOT, "dist"), ignore_errors=True)
    for key in PACKS:
        build_pack(key)
    write_reference()
    build_collection_zip()
    print("built: fx-mic disks, FX JSON, READMEs, zips, Documentation/FX-Reference.md")


if __name__ == "__main__":
    main()
