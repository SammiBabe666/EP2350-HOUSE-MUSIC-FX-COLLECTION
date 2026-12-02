#!/usr/bin/env python3
"""
Publish the collection into the Unofficial TE FX-MIC Hub repo.

    python3 tools/export_hub.py /path/to/unofficial-TE-FX-mic-hub

Writes (and overwrites only these):
    house-music.html                         the collection page
    house-music/<pack>/config.json, 1-4.wav, fx/NN-name.json
    house-music/<PACK>.zip, HOUSE_MUSIC_COLLECTION.zip
    house-music/docs/*.md, LICENSE.txt
and replaces the "house" entries in build.html's pack-builder catalog.

Run tools/build.py first. The shared hub CSS is read from the hub's own
dream-eater.html so the page always matches the site's design language.
"""
import hashlib
import math
import html
import json
import os
import re
import shutil
import sys
import wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from presets import PACKS, PRESETS, SAMPLES  # noqa: E402
from build import pack_presets, preset_json, slug, ROOT  # noqa: E402

COLL = "house-music"
PAGE = "house-music.html"
REPO = "https://github.com/SammiBabe666/EP2350-HOUSE-MUSIC-FX-COLLECTION"
DESC = ("Two approaches to the dance floor. From the warmth and energy of classic house "
        "to the hypnotic darkness of underground afterhours, these EP-2350 FX collections "
        "are designed to make every performance move.")
KEYS = {"house-of-motion": ("download-house-of-motion", "houseofmotion", "Download: House of Motion"),
        "afterhours-transmission": ("download-afterhours-transmission", "afterhours",
                                    "Download: Afterhours Transmission")}
ALL_KEY = ("download-house-music", "housemusic", "Download: House Music")
GLYPH = {"house-of-motion": "◉", "afterhours-transmission": "≋"}
CLS = {"house-of-motion": "hm", "afterhours-transmission": "at"}
MODE = {"oneshot": "one‑shot", "startstop": "start/stop loop", "hold": "hold"}
USE = {"oneshot": "press grey to fire it once.",
       "startstop": "press grey to start the loop, again to stop.",
       "hold": "plays while you hold grey; let go to cut it."}

e = html.escape


def lo(t):
    """Hub prose is lowercase. Keep code spans as written."""
    parts = re.split(r"(`[^`]*`)", t)
    return "".join(f"<code>{e(p[1:-1])}</code>" if p.startswith("`") else e(p.lower())
                   for p in parts)


def ver(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


def kb(path):
    return f"{round(os.path.getsize(path) / 1024):,} kb"


def num(v):
    return f"{v:g}" if isinstance(v, (int, float)) else str(v)


# ---------------------------------------------------------------- artwork
def art_motion(size=290, cls="art"):
    rays = "".join(
        f'<path d="M145 300 L{145 + 420 * math.cos(a):.0f} '
        f'{300 - 420 * math.sin(a):.0f} L'
        f'{145 + 420 * math.cos(a + .09):.0f} '
        f'{300 - 420 * math.sin(a + .09):.0f}Z" fill="#fff" opacity=".09"/>'
        for a in [i * 0.2 + 0.25 for i in range(14)])
    grooves = "".join(f'<circle cx="145" cy="168" r="{r}" fill="none" stroke="#2b2b2b" '
                      f'stroke-width=".8"/>' for r in range(40, 100, 6))
    dots = "".join(f'<rect x="{x}" y="{y}" width="5" height="5" rx="1" fill="#fff" '
                   f'opacity="{o}"/>' for x, y, o in
                   [(52, 40, .9), (62, 52, .5), (44, 58, .6), (236, 34, .8), (226, 50, .45),
                    (246, 60, .6), (30, 108, .4), (258, 112, .5)])
    return (f'<svg class="{cls}" viewBox="0 0 290 290" role="img" aria-label="House of Motion '
            f'artwork: a spinning vinyl record under a disco sunburst">'
            '<defs><linearGradient id="hmsky" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#ffb347"/><stop offset=".45" stop-color="#ff5a1f"/>'
            '<stop offset="1" stop-color="#5b1a8f"/></linearGradient>'
            '<radialGradient id="hmlab" cx=".4" cy=".35" r=".7"><stop offset="0" '
            'stop-color="#ffd08a"/><stop offset="1" stop-color="#ff7a1a"/></radialGradient>'
            '</defs><rect width="290" height="290" rx="18" fill="url(#hmsky)"/>'
            f'{rays}{dots}'
            '<ellipse cx="145" cy="268" rx="120" ry="10" fill="#2a0b45" opacity=".55"/>'
            '<circle cx="145" cy="168" r="100" fill="#121212"/>'
            f'{grooves}'
            '<path d="M80 120 A80 80 0 0 1 150 90" stroke="#fff" stroke-opacity=".22" '
            'stroke-width="3" fill="none" stroke-linecap="round"/>'
            '<circle cx="145" cy="168" r="34" fill="url(#hmlab)"/>'
            '<circle cx="145" cy="168" r="34" fill="none" stroke="#5b1a8f" stroke-width="3"/>'
            '<circle cx="145" cy="168" r="4" fill="#121212"/>'
            '<text x="145" y="160" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" '
            'font-size="7" fill="#5b1a8f" letter-spacing=".5">HOUSE OF</text>'
            '<text x="145" y="183" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" '
            'font-size="7" fill="#5b1a8f" letter-spacing=".5">MOTION</text></svg>')


def art_after(size=290, cls="art"):
    slats = "".join(f'<rect x="20" y="{y}" width="250" height="3" fill="#1d1a20"/>'
                    for y in range(28, 270, 9))
    rings = "".join(f'<circle cx="145" cy="160" r="{r}" fill="none" stroke="#b3122e" '
                    f'stroke-opacity="{op:.2f}" stroke-width="1.6"/>'
                    for r, op in [(r, 1 - r / 120) for r in range(14, 112, 12)])
    return (f'<svg class="{cls}" viewBox="0 0 290 290" role="img" aria-label="Afterhours '
            f'Transmission artwork: hypnotic red rings behind warehouse shutters in violet light">'
            '<defs><radialGradient id="atglow" cx=".5" cy=".55" r=".55"><stop offset="0" '
            'stop-color="#5a0b18"/><stop offset="1" stop-color="#0b0a0c"/></radialGradient>'
            '<linearGradient id="atbeam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" '
            'stop-color="#7d6aa6" stop-opacity=".55"/><stop offset="1" stop-color="#7d6aa6" '
            'stop-opacity="0"/></linearGradient></defs>'
            '<rect width="290" height="290" rx="18" fill="#0b0a0c"/>'
            '<rect x="20" y="20" width="250" height="250" fill="url(#atglow)"/>'
            f'{slats}{rings}'
            '<circle cx="145" cy="160" r="9" fill="#e0213f"/>'
            '<path d="M96 0 L194 0 L170 290 L120 290Z" fill="url(#atbeam)" opacity=".55"/>'
            '<rect x="20" y="20" width="250" height="250" fill="none" stroke="#2a2530"/>'
            '<text x="28" y="262" font-family="ui-monospace,Menlo,monospace" font-size="8" '
            'fill="#7d6aa6" letter-spacing="1">03:00 · TRANSMISSION</text></svg>')


def art_hero():
    return ('<svg class="art" viewBox="0 0 290 290" role="img" aria-label="House Music artwork: '
            'a warm disco record and a dark red warehouse signal, split diagonally">'
            '<defs><clipPath id="hctl"><path d="M0 0H290L0 290Z"/></clipPath>'
            '<clipPath id="hcbr"><path d="M290 0V290H0Z"/></clipPath></defs>'
            '<g clip-path="url(#hctl)">' + art_motion(cls="x").split('>', 1)[1].rsplit('</svg>', 1)[0]
            .replace('id="hmsky"', 'id="hhsky"').replace('url(#hmsky)', 'url(#hhsky)')
            .replace('id="hmlab"', 'id="hhlab"').replace('url(#hmlab)', 'url(#hhlab)') + '</g>'
            '<g clip-path="url(#hcbr)">' + art_after(cls="x").split('>', 1)[1].rsplit('</svg>', 1)[0]
            .replace('id="atglow"', 'id="hhglow"').replace('url(#atglow)', 'url(#hhglow)')
            .replace('id="atbeam"', 'id="hhbeam"').replace('url(#atbeam)', 'url(#hhbeam)') + '</g>'
            '<path d="M290 0L0 290" stroke="#f2f2ef" stroke-width="3"/></svg>')


# ---------------------------------------------------------------- page parts
def dl_attrs(key):
    a, _, t = key
    return f'data-goatcounter-click="{a}" data-goatcounter-title="{t}"'


def mod_code(p, kind):
    m = p.get(kind)
    if not m:
        return ""
    row = p["chain"][m["row"]]
    fx, prm = row["effect"].lower(), m["param"]
    base = row.get(prm)
    if kind == "lfo":
        return f"{fx} {prm} ±{num(m['depth'])} · {m['shape']} · speed {num(m['speed'])}"
    return f"{fx} {prm} {num(base)} → {num(round(base + m['depth'], 4))}"


def preset_card(p, pack_key, rel):
    chips = '<span class="arr">→</span>'.join(
        f'<span class="chip">{i} {x["effect"].lower()}'
        f'{"<span class=\"once\">1×</span>" if x["effect"] in ("DELAY","REVERB","HARMONY","SSB") else ""}'
        f'</span>' for i, x in enumerate(p["chain"]))
    rows = "".join(
        f'<tr><td>{i}</td><td>{x["effect"].lower()}</td><td>'
        + (", ".join(f"{k} {num(v)}" for k, v in x.items() if k != "effect")
           or "defaults (plays the samples)") + "</td></tr>"
        for i, x in enumerate(p["chain"]))
    fxfile = f"{COLL}/{PACKS[pack_key]['slug']}/fx/{p['slot']:02d}-{slug(p['name'])}.json"
    lfo = (f'<dt>lfo</dt><dd>{lo(p["lfo_text"])}<code>{e(mod_code(p, "lfo"))}</code></dd>'
           if p.get("lfo") else f'<dt>lfo</dt><dd class="mute">{lo(p["lfo_text"])}</dd>')
    badge = ('' if p["status"] == "Achievable"
             else '<span class="approx" title="built from the ep-2350\'s real effects">approximation</span>')
    return (
        f'<article class="preset" id="{slug(p["name"])}">'
        f'<header><span class="slot"><span class="btn orange"></span>fx {p["slot"]}</span>{badge}'
        f'<span class="tag">{e(PACKS[pack_key]["title"].lower())}</span></header>'
        f'<h3>{e(p["name"].lower())}</h3><p class="desc">{lo(p["purpose"])}</p><dl>'
        f'<dt>sound</dt><dd>{lo(p["sonic"])}</dd>'
        f'<dt>handle</dt><dd>{lo(p["handle_text"])}<code>{e(mod_code(p, "handle"))}</code></dd>'
        f'<dt>shake</dt><dd>{lo(p["shake_text"])}<code>{e(mod_code(p, "shake"))}</code></dd>'
        f'{lfo}'
        f'<dt>how</dt><dd>{lo(p["limits"])}</dd>'
        f'<dt>try</dt><dd>{lo(p["live"])}</dd>'
        f'<dt>use on</dt><dd>{lo(p["sources"])}</dd>'
        f'</dl><div class="chain">{chips}</div>'
        f'<details><summary>technical · every parameter · handle min / mid / max</summary>'
        f'<table class="mini"><tr><th>row</th><th>effect</th><th>settings</th></tr>{rows}</table>'
        f'<table class="mini"><tr><th>handle</th><th>what you hear</th></tr>'
        f'<tr><td>0%</td><td>{lo(p["handle_min"])}</td></tr>'
        f'<tr><td>50%</td><td>{lo(p["handle_mid"])}</td></tr>'
        f'<tr><td>100%</td><td>{lo(p["handle_max"])}</td></tr></table>'
        f'<p class="mute">preset <code>pos {p["slot"] - 1}</code> · trigger row 0 · samples run '
        f'through this chain (sample is row 0) · {lo(p["status"])} · '
        f'<a href="{fxfile}?v={ver(os.path.join(rel, fxfile))}" download>this fx as json ↓</a></p>'
        f'</details></article>')


def sample_card(pack_key, s, rel):
    pslug = PACKS[pack_key]["slug"]
    f = f"{COLL}/{pslug}/{s['pos'] + 1}.wav"
    path = os.path.join(rel, f)
    with wave.open(path) as w:
        dur = w.getnframes() / w.getframerate()
        sr = w.getframerate()
    v = ver(path)
    return (
        f'<div class="sound smp" id="{s["name"]}"><button class="play" data-src="{f}?v={v}" '
        f'aria-label="play {e(s["label"])}"><span class="tri"></span></button>'
        f'<div class="sinfo"><div class="sname"><span class="btn white"></span>{s["pos"] + 1} · '
        f'<b>{e(s["label"])}</b><span class="mode">{MODE[s["playmode"]]}</span></div>'
        f'<div class="sdesc">{lo(s["desc"])}</div><div class="sdesc"><span class="mute">use:</span> '
        f'{USE[s["playmode"]]}</div><div class="bar"><i></i></div>'
        f'<div class="spec">{dur:.2f} s · wav · {sr / 1000:g} khz · 16‑bit · mono · {kb(path)} '
        f'<a href="{f}?v={v}" download="{pslug}-{s["pos"] + 1}-{s["name"]}.wav">download ↓</a>'
        f'</div></div></div>')


def pack_section(i, pack_key, rel):
    pk = PACKS[pack_key]
    z = f"{COLL}/{pk['zip']}.zip"
    cfg = f"{COLL}/{pk['slug']}/config.json"
    doc = f"{COLL}/docs/{pk['folder']}.md"
    a, k, _ = KEYS[pack_key]
    presets = "".join(preset_card(p, pack_key, rel) for p in pack_presets(pack_key))
    samples = "".join(sample_card(pack_key, s, rel) for s in SAMPLES[pack_key])
    art = art_motion if pack_key == "house-of-motion" else art_after
    return (
        f'<section class="pack {CLS[pack_key]}" id="{pk["slug"]}">'
        f'<div class="packhead"><div class="phead2"><div>'
        f'<div class="eyebrow">pack {i} of 2 · {e(pk["genre"].lower())}</div>'
        f'<h2>{e(pk["title"].lower())}</h2>'
        f'<p class="cline">{e(pk["tagline"].lower())} {e(pk["role"])}.</p>'
        f'<p class="lead">{lo(pk["description"])}</p>'
        f'<p class="ident">{lo(pk["identity"])}</p>'
        f'<div class="cta"><a class="button primary" href="{z}?v={ver(os.path.join(rel, z))}" '
        f'{dl_attrs(KEYS[pack_key])}>download {e(pk["title"].lower())} ({kb(os.path.join(rel, z))}) ↓</a>'
        f'<a class="button" href="{cfg}?v={ver(os.path.join(rel, cfg))}" '
        f'download="{pk["slug"]}-config.json">config.json ↓</a>'
        f'<a class="button" href="{doc}">pack guide (md)</a></div>'
        f'<p class="note" data-dlwrap hidden><b data-dl="{k}">0</b> lifetime downloads</p></div>'
        f'{art(cls="packart")}</div></div>'
        f'<h4>clean + the four fx · orange button</h4>'
        f'<div class="callout"><span class="btn orange"></span><b>clean</b> is the orange button\'s '
        f'built‑in no‑effect position: your completely unaffected mic. it\'s part of the hardware, '
        f'so no config can colour it. fx 1–4 below are presets <code>pos 0–3</code>.</div>'
        f'<div class="presets">{presets}</div>'
        f'<h4>the four samples · white button picks, grey plays</h4>'
        f'<div class="samples">{samples}</div>'
        f'<p class="note">every chain starts with <code>SAMPLE</code>, so each sound runs through '
        f'whichever fx is active. start the loop, then move through fx 1–4.</p></section>')


def overview_card(pack_key, rel):
    pk = PACKS[pack_key]
    z = f"{COLL}/{pk['zip']}.zip"
    art = art_motion if pack_key == "house-of-motion" else art_after
    items = "".join(f'<li>{e(p["name"].lower())}</li>' for p in pack_presets(pack_key))
    return (
        f'<article class="{CLS[pack_key]} card">{art(cls="cardart")}'
        f'<div class="cat">{e(pk["genre"].lower())}</div>'
        f'<h3>{GLYPH[pack_key]} {e(pk["title"].lower())}</h3>'
        f'<p class="ctag">{e(pk["tagline"].lower())}</p>'
        f'<p class="cdesc">{lo(pk["description"].split(". Designed")[0] + ".")}</p>'
        f'<ul>{items}</ul><div class="count">4 presets · 4 samples · {e(pk["role"])}</div>'
        f'<div class="cta"><a class="button primary" href="{z}?v={ver(os.path.join(rel, z))}" '
        f'{dl_attrs(KEYS[pack_key])}>download ↓</a>'
        f'<a class="button" href="#{pk["slug"]}">view details →</a></div></article>')


PAGE_CSS = """
.pack{scroll-margin-top:70px}.preset{scroll-margin-top:80px}
.packhead{border-radius:18px;padding:26px 26px 22px;margin-bottom:6px;position:relative;overflow:hidden}
.phead2{display:grid;grid-template-columns:minmax(0,1fr) 200px;gap:28px;align-items:center}
.packart{width:100%;max-width:200px;border-radius:14px;display:block;justify-self:end}
.cardart{width:100%;height:auto;border-radius:12px;display:block;margin-bottom:14px}
.tag{font:11px var(--mono);color:var(--o);margin-left:auto}
.approx{font:10px var(--mono);border:1px solid var(--o);color:var(--o);border-radius:4px;padding:1px 5px}
.preset h3{margin:0 0 2px;text-transform:lowercase}
.samples{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:6px}
.smp{margin:0;background:var(--paper);border:1px solid var(--line);scroll-margin-top:80px}
.spec{font:11px var(--mono);color:var(--mute);margin-top:8px}.spec a{color:var(--o);margin-left:6px;white-space:nowrap}
.ovw{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:22px}
.ovw .card{border-radius:18px;padding:18px;display:flex;flex-direction:column}
.ovw .card h3{margin:6px 0 2px;text-transform:lowercase}.ovw .cat{font:11px var(--mono);opacity:.8}
.ovw .ctag{font:12px var(--mono);margin:0 0 8px}.ovw .cdesc{font-size:14px;margin:0 0 10px}
.ovw ul{list-style:none;padding:0;margin:0 0 10px;font:12px/1.9 var(--mono)}.ovw li::before{content:"— "}
.ovw .count{font:12px var(--mono);opacity:.75;margin-bottom:14px}.ovw .cta{margin-top:auto}
.ovw .button{padding:10px 14px;font-size:12px}
.ident{font:12px var(--mono);margin:0 0 14px}
.docs h3{margin-top:30px}.docs p,.docs li{font-size:14.5px;max-width:760px}
.docs ul{padding-left:20px}.docs li{margin:4px 0}
.fileslist td:last-child{white-space:nowrap}.fileslist a{color:var(--o)}
@media(max-width:980px){.samples,.ovw{grid-template-columns:minmax(0,1fr)!important}}
@media(max-width:700px){.phead2{grid-template-columns:minmax(0,1fr)}.packart{justify-self:start;max-width:160px}}
@media(max-width:560px){.packhead{padding:20px 16px 18px}.tag{display:none}}
.btn.orange{background:#ff5a1f!important}
/* HOUSE OF MOTION: warm orange, disco sunset, deep purple */
.hm{--o:#e8620c}
.hm .packhead{background:linear-gradient(135deg,#ffb347 0%,#ff5a1f 45%,#5b1a8f 100%);color:#fff;border:1px solid #d9520f}
.hm .packhead .eyebrow,.hm .packhead .note{color:#ffe6cc}.hm .packhead .lead{color:#fff}
.hm .packhead .cline,.hm .packhead .ident{color:#2a0b45;font-weight:600}
.hm .packhead .button{border-color:#fff;color:#fff}.hm .packhead .button.primary{background:#2a0b45;border-color:#2a0b45}
.hm .chip{background:#2a0b45;color:#ffb347}.hm .preset{border-top:3px solid #ff7a1a}
.ovw .hm.card{background:linear-gradient(160deg,#fff3e4,#ffe0c2 55%,#efe0ff);border:1px solid #f3c79a}
.ovw .hm .cat,.ovw .hm .ctag,.ovw .hm li::before{color:#c2410c}
.ovw .hm .button.primary{background:#ff5a1f;border-color:#ff5a1f}
/* AFTERHOURS TRANSMISSION: black, dark red, muted violet, warehouse */
.at{--o:#b3122e}
.at .packhead{background:#0b0a0c radial-gradient(70% 90% at 85% 10%,rgba(125,106,166,.35),transparent 60%);color:#e9e4ea;border:1px solid #000}
.at .packhead::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.025) 0 2px,transparent 2px 9px);pointer-events:none}
.at .packhead>*{position:relative}
.at .packhead .eyebrow,.at .packhead .note{color:#9d93ad}.at .packhead .lead{color:#d6d0da}
.at .packhead .cline,.at .packhead .ident{color:#e0213f}
.at .packhead .button:not(.primary){border-color:#e9e4ea;color:#e9e4ea}
.at .chip{background:#0b0a0c;color:#e0213f}.at .preset{border-top:3px solid #b3122e}
.ovw .at.card{background:#0b0a0c radial-gradient(70% 90% at 85% 10%,rgba(125,106,166,.35),transparent 60%);color:#e9e4ea}
.ovw .at .cat,.ovw .at .ctag,.ovw .at li::before{color:#e0213f}
.ovw .at .button{border-color:#e9e4ea;color:#e9e4ea}.ovw .at .button.primary{background:#b3122e;border-color:#b3122e}
.art{width:100%;max-width:290px;justify-self:center;border-radius:18px;display:block}
"""


def docs_section():
    return """
<section class="docs" id="docs"><div class="secnum">03</div><h2>documentation</h2>
<p class="lead">built against teenage engineering's <a href="https://teenage.engineering/guides/ep-2350">official ep–2350 guide ↗</a>. full source, scripts and the validator are in the <a href="REPO">github repository ↗</a>.</p>
<h3 id="install">install a pack</h3>
<ol class="steps">
<li><b>update first.</b> get the latest ep–2350 firmware from teenage.engineering/downloads. reloading a config by ejecting needs firmware 1.0.5 or newer.</li>
<li><b>download</b> a pack and unzip it. each pack zip is one folder with <span class="files">config.json</span>, <span class="files">1.wav</span>–<span class="files">4.wav</span> and a <span class="files">README.md</span>.</li>
<li><b>open the fx‑mic.</b> remove the lower lid, connect usb‑c to your computer and press the handle to power it on. the <span class="files">fx-mic disk</span> drive appears.</li>
<li><b>back up</b> the files already on the drive by copying them to a folder on your computer. this is how you restore your original configuration later.</li>
<li><b>copy</b> the pack's five files to the <b>root</b> of the drive, replacing what's there. copy the files, not the folder. on a mac, run <code>dot_clean "/Volumes/fx-mic disk"</code> before ejecting.</li>
<li><b>eject</b> the drive. the mic restarts and loads the pack.</li>
<li><b>play it.</b> orange: clean → 1 → 2 → 3 → 4. white picks a sound, grey plays it. push the handle, shake the mic.</li>
</ol>
<div class="callout"><b>config.json on its own?</b> the individual config downloads are the effects only. the config names <span class="files">1.wav</span>–<span class="files">4.wav</span>, so four wavs with those names must be on the drive too: this pack's, or your own.</div>
<h3>restore your original configuration</h3>
<p>copy your backup from step 4 back to the root of the drive, replacing the pack, and eject. teenage engineering doesn't publish a factory config file or a factory‑reset procedure, so your backup is the way back: keep it.</p>
<h3>troubleshooting</h3>
<div class="tablewrap"><table><tr><th>problem</th><th>fix</th></tr>
<tr><td><b>won't start after copying</b></td><td>connect it and hold <b>white + grey</b> while it powers on. the unit skips the config so you can fix or replace the file.</td></tr>
<tr><td><b>white button plays horn / applause</b></td><td>the wavs didn't copy: those are the internal sounds. copy all five files again.</td></tr>
<tr><td><b>"not enough disk space" on an almost empty drive</b></td><td>hidden files can fill it. run <code>dot_clean</code> on a mac, or reformat the drive as <b>fat</b> and copy again.</td></tr>
<tr><td><b>club pump quieter than clean</b></td><td>expected: its volume stage rests at 0.7 so the pump always stays in range.</td></tr>
<tr><td><b>pump or chop off‑tempo</b></td><td>the lfos are free‑running at ~124 bpm. change the preset's lfo <code>speed</code>: bpm ÷ 60 for quarter notes, × 2 for 8ths.</td></tr>
<tr><td><b>very loud in headphones</b></td><td>the output is line level, meant for a ko ii or a mixer. turn down the volume knob under the lid.</td></tr></table></div>
<h3 id="controls">the controls with these packs</h3>
<div class="tablewrap"><table><tr><th>control</th><th>what it does</th></tr>
<tr><td><span class="btn orange"></span><b>orange button</b></td><td>cycles <b>clean (no effect)</b> → fx 1 → fx 2 → fx 3 → fx 4. clean is built into the hardware and always completely unaffected.</td></tr>
<tr><td><span class="btn white"></span><b>white button</b></td><td>selects sample slot 1–4.</td></tr>
<tr><td><span class="btn grey"></span><b>grey button</b></td><td>plays the selected sample: <b>one‑shot</b> once, <b>start/stop</b> loops until pressed again, <b>hold</b> while held.</td></tr>
<tr><td><b>handle</b></td><td>moves one parameter from its resting value toward base + depth as you push, 0% to 100%. each fx above says exactly what it moves.</td></tr>
<tr><td><b>shake</b></td><td>a momentary event that temporarily applies its depth to one parameter. different for every fx.</td></tr>
<tr><td><b>lfo</b></td><td>moves one parameter automatically: the pump, the chop, the wah, the flicker.</td></tr></table></div>
<h3>how to perform these packs</h3>
<ul>
<li>start a loop on grey, then walk through fx 1–4: each one is a different job for the same groove.</li>
<li>ride the handle like a dj filter: slow 8‑ and 16‑bar moves into the drop, then snap back to clean on the one.</li>
<li>shake is punctuation: one wrist flick on the last word of a phrase or the beat before a drop.</li>
<li>house of motion is for the peak of the night; afterhours transmission is for when the room goes dark. a set can move from one to the other.</li>
</ul>
<h3 id="compat">hardware compatibility</h3>
<ul><li>teenage engineering <b>ep–2350 fx‑mic</b>, latest firmware recommended; eject‑to‑reload needs 1.0.5+.</li>
<li>uses only documented effects and parameters: <code>SAMPLE</code>, <code>HIGHPASS</code>, <code>LOWPASS</code>, <code>EQUALISER</code>, <code>DIST</code>, <code>DELAY</code>, <code>REVERB</code>. no <code>BUS</code> routing or other undocumented keys.</li>
<li><code>DELAY</code> and <code>REVERB</code> appear at most once per chain (marked <span class="once">1×</span>).</li></ul>
<h3 id="specs">technical specifications</h3>
<div class="tablewrap"><table><tr><th>item</th><th>house of motion</th><th>afterhours transmission</th></tr>
<tr><td><b>samples</b></td><td colspan="2">wav pcm · 22,050 hz · 16‑bit · mono · synthesized from scratch (deterministic, fixed seed) · no teenage engineering factory sounds</td></tr>
<tr><td><b>levels</b></td><td colspan="2">peaks −3 dbfs, tpdf dither, loops wrap their tails into the start so they repeat without a click</td></tr>
<tr><td><b>disk payload</b></td><td>DISK_HM</td><td>DISK_AT</td></tr>
<tr><td><b>tempo</b></td><td colspan="2">lfos and delay times set from 124 bpm: quarter 0.484 s, dotted 8th 0.363 s, 16th 0.121 s · free‑running, not synced</td></tr>
<tr><td><b>feedback</b></td><td colspan="2">no delay feedback can exceed 0.85, even with handle, shake and lfo combined, so echoes always decay.</td></tr>
<tr><td><b>modulation</b></td><td colspan="2">every reachable value stays in range under the worst case: lfo treated as bipolar, handle + shake + lfo summed on a shared parameter.</td></tr></table></div>
<h3 id="limits">limitations &amp; compromises</h3>
<div class="tablewrap"><table><tr><th>wanted</th><th>ep–2350 limitation</th><th>what this collection does instead</th></tr>
<tr><td><b>orange and green fx banks</b></td><td>one effect button, four preset slots</td><td>each pack is its strongest four presets. clean is the hardware's own bypass.</td></tr>
<tr><td><b>sidechain pump</b> (club pump)</td><td>no compressor or sidechain</td><td>a sawtooth lfo on a delay used purely as a volume stage (wet 0). the handle opens a filter, since only lfo speed is a documented handle target.</td></tr>
<tr><td><b>gate</b> (vocal chopper)</td><td>no gate</td><td>a square lfo on the delay's dry level at 8th notes; the delay's short echo fills the gaps.</td></tr>
<tr><td><b>resonant filter</b> (acid circuit)</td><td>lowpass has only cutoff</td><td>a narrow, high‑gain eq peak is the resonance; the handle sweeps it.</td></tr>
<tr><td><b>handle on two things</b> (midnight dub)</td><td>one handle mapping per preset</td><td>feedback on the handle; darkness fixed and drifted by the lfo.</td></tr>
<tr><td><b>tempo sync</b></td><td>none</td><td>values set from 124 bpm; adjust lfo speed for other tempos.</td></tr></table></div>
<h3 id="confirm">to confirm on hardware</h3>
<p>these packs pass static validation (below). <b>they haven't been played on a physical ep–2350 yet.</b> the official guide doesn't specify these, so values were chosen to be safe under either reading:</p>
<ul>
<li><b>lfo polarity.</b> treated as bipolar. if it's unipolar, the pump and chop are shallower: lower club pump's and vocal chopper's delay dry‑level base.</li>
<li><b>lfo speed</b> read as cycles per second.</li>
<li><b>delay <code>time</code></b> read as seconds.</li>
<li><b>club pump ramp direction.</b> if it swells then ducks, set its lfo <code>phase</code> to 0.5.</li>
<li><b>acid circuit</b> may howl near speakers at full handle: keep the mic away from monitors.</li>
</ul>
<h3 id="validation">validation</h3>
<p>checked by <code>tools/validate.py</code> in the source repo: strict json, exactly four presets at <code>pos 0–3</code>, documented effect and parameter names only, every value and every modulated value in range, delay/reverb once per chain, sample block at row 0 with the trigger on it, valid handle/shake/lfo targets, no duplicate chains, samples named 1–4.wav in an accepted format, and the disk payload within ≈1 mb. the same rules as this hub's <span class="nd">ND FX Maker</span>.</p>
</section>""".replace("REPO", REPO)


def downloads_section(rel):
    rows = []
    zall = f"{COLL}/HOUSE_MUSIC_COLLECTION.zip"
    rows.append(f'<tr><td><b>whole collection</b></td><td>both packs (fx-mic-disk, fx json, named samples, '
                f'pack readmes), documentation, licence</td><td><a href="{zall}?v={ver(os.path.join(rel, zall))}" '
                f'{dl_attrs(ALL_KEY)}>zip · {kb(os.path.join(rel, zall))} ↓</a></td></tr>')
    for k, pk in PACKS.items():
        z = f"{COLL}/{pk['zip']}.zip"
        rows.append(f'<tr><td><b>{e(pk["title"].lower())}</b></td><td>config.json, 1–4.wav, readme.md: '
                    f'ready to copy to the mic</td><td><a href="{z}?v={ver(os.path.join(rel, z))}" '
                    f'{dl_attrs(KEYS[k])}>zip · {kb(os.path.join(rel, z))} ↓</a></td></tr>')
    for k, pk in PACKS.items():
        c = f"{COLL}/{pk['slug']}/config.json"
        rows.append(f'<tr><td>{e(pk["title"].lower())} config</td><td>the pack\'s config.json on its own</td>'
                    f'<td><a href="{c}?v={ver(os.path.join(rel, c))}" download="{pk["slug"]}-config.json">'
                    f'json ↓</a></td></tr>')
    for fn, what in [("Installation.md", "install, restore, troubleshooting"),
                     ("FX-Reference.md", "all 8 presets in depth: chain, parameters, handle min/mid/max, shake, limits"),
                     ("Design-Notes.md", "hardware research, compromises, pack comparison, live demo plan, qc checklist"),
                     ("Sample-Inventory.md", "the eight samples and how they were made"),
                     ("House-of-Motion.md", "house of motion pack readme"),
                     ("Afterhours-Transmission.md", "afterhours transmission pack readme"),
                     ("LICENSE.txt", "cc by 4.0 + mit")]:
        d = f"{COLL}/docs/{fn}"
        rows.append(f'<tr><td>{e(fn.rsplit(".", 1)[0].lower().replace("-", " "))}</td><td>{what}</td>'
                    f'<td><a href="{d}?v={ver(os.path.join(rel, d))}">{fn.rsplit(".", 1)[1]} · '
                    f'{max(1, round(os.path.getsize(os.path.join(rel, d)) / 1024))} kb</a></td></tr>')
    return (f'<section id="downloads"><div class="secnum">04</div><h2>downloads</h2>'
            f'<p class="lead">everything is hosted right here on the hub. licence: cc by 4.0 for sounds, presets '
            f'and docs (credit "<span class="nd">Nola Drift</span>"), mit for scripts.</p>'
            f'<div class="tablewrap"><table class="fileslist"><tr><th>file</th><th>what\'s inside</th><th></th></tr>'
            f'{"".join(rows)}</table></div><p class="note">single samples and single fx: use the download links on '
            f'each sample and in each fx\'s "technical" panel above.</p></section>')


def write_page(hub):
    src = open(os.path.join(hub, "dream-eater.html")).read()
    head_css = src[src.index("<style>"):src.index('<style id="dream-eater">')]
    tail = src[src.index("<script>\nlet cur=null;"):]
    pz = {k: os.path.join(hub, COLL, PACKS[k]["slug"]) for k in PACKS}

    def disk(k):
        b = sum(-(-os.path.getsize(os.path.join(pz[k], f)) // 4096) * 4096
                for f in ["config.json"] + [f"{i}.wav" for i in range(1, 5)])
        return f"{b:,} bytes in 4 kb blocks ({b / 983616:.0%} of the safe ≈1 mb)"

    zall = f"{COLL}/HOUSE_MUSIC_COLLECTION.zip"
    zall_link = f'{zall}?v={ver(os.path.join(hub, zall))}'
    aside = ['<a href="#overview"><span class="n">00</span>overview</a>']
    for i, (k, pk) in enumerate(PACKS.items(), 1):
        aside.append(f'<a class="h" href="#{pk["slug"]}"><span class="n">0{i}</span>{e(pk["title"].lower())}</a>')
        aside += [f'<a href="#{slug(p["name"])}">{e(p["name"].lower())}</a>' for p in pack_presets(k)]
    aside += ['<a class="h" href="#docs"><span class="n">03</span>documentation</a>',
              '<a href="#install">install</a>', '<a href="#controls">controls</a>',
              '<a href="#compat">compatibility</a>', '<a href="#specs">specifications</a>',
              '<a href="#limits">limitations &amp; compromises</a>',
              '<a href="#confirm">to confirm on hardware</a>', '<a href="#validation">validation</a>',
              '<a class="h" href="#downloads"><span class="n">04</span>downloads</a>']
    cmp_rows = (
        '<tr><td><b>fx</b></td>' + "".join(
            f'<td>{" · ".join(e(p["name"].lower()) for p in pack_presets(k))}</td>' for k in PACKS) + '</tr>'
        '<tr><td><b>samples</b></td>' + "".join(
            f'<td>{" · ".join(e(s["label"]) for s in SAMPLES[k])}</td>' for k in PACKS) + '</tr>'
        '<tr><td><b>sound</b></td><td>warm, funky, bright, rhythmic</td><td>dark, deep, hypnotic, industrial</td></tr>'
        '<tr><td><b>handle feel</b></td><td>open up: brighter, bigger</td><td>go deeper: heavier, darker, longer</td></tr>'
        '<tr><td><b>shake feel</b></td><td>celebratory accents</td><td>violent or immersive events</td></tr>'
        '<tr><td><b>start here if…</b></td><td>you want the peak of the night</td><td>you want the room to go dark</td></tr>')
    body = f"""<body>
<div class="top"><a class="logo" href="./"><span class="dot"></span><span class="nd">Nola Drift</span> · fx‑mic hub</a>
<nav><a href="./">← all collections</a><a href="#house-of-motion">house of motion</a><a href="#afterhours-transmission">afterhours transmission</a><a href="#docs">docs</a><a href="./#help">not working?</a><a class="dl" href="{zall_link}" {dl_attrs(ALL_KEY)}>download ↓</a><a class="coffee" href="https://buymeacoffee.com/sammibabe666" target="_blank" rel="noopener" aria-label="buy me a coffee" data-goatcounter-click="buy-me-a-coffee" data-goatcounter-title="Buy me a coffee">☕<span class="ctext"> buy me a coffee</span></a></nav></div>
<div class="wrap"><aside>
{chr(10).join(aside)}
</aside><main>
<div class="hero" id="overview"><div>
<div class="eyebrow">collection 7 · unofficial fx packs for the ep–2350 fx‑mic</div>
<h1>house<br><em>music.</em></h1>
<p class="cline" style="font:14px var(--mono);color:var(--o);margin:0 0 12px">two approaches to the dance floor.</p>
<p class="lead">{lo(DESC.split(". ", 1)[1])}</p>
<div class="stats"><div><b>2</b>packs</div><div><b>8</b>effects</div><div><b>8</b>original samples</div><div><b>free</b>cc by 4.0</div><div data-dlwrap hidden><b data-dl="houseall">0</b>lifetime downloads</div></div>
<div class="cta"><a class="button primary" href="{zall_link}" {dl_attrs(ALL_KEY)}>download the whole collection ({kb(os.path.join(hub, zall))}) ↓</a><a class="button" href="#docs">install guide</a><a class="button" href="{REPO}">github ↗</a></div>
<p class="note">by <span class="nd">Nola Drift</span> · every sound synthesized from scratch, free for any music including commercial releases · unofficial, not made or endorsed by teenage engineering.</p>
</div>{art_hero()}</div>

<section style="padding-top:40px"><div class="secnum">00</div><h2>two packs, two nights</h2>
<p class="lead">house of motion is the dance floor: warmth, rhythm, disco and movement. afterhours transmission is the underground: darkness, hypnosis, deep textures and late‑night energy. each pack has four fx and four samples. one pack lives on the mic at a time.</p>
<div class="ovw">{overview_card("house-of-motion", hub)}{overview_card("afterhours-transmission", hub)}</div>
<div class="tablewrap" style="margin-top:18px"><table class="cmp"><tr><th></th><th>house of motion</th><th>afterhours transmission</th></tr>
{cmp_rows}</table></div>
</section>

{pack_section(1, "house-of-motion", hub)}
{pack_section(2, "afterhours-transmission", hub)}
{docs_section().replace("DISK_HM", disk("house-of-motion")).replace("DISK_AT", disk("afterhours-transmission"))}

{downloads_section(hub)}

<div class="callout" style="margin-top:34px"><b>not working?</b> the hub has a <a href="./#help">troubleshooting guide</a> for the most common problems: the drive not showing up, the mic not starting, "not enough disk space", built‑in sounds playing instead of the pack, and more.</div>
<div class="support"><p><b>these packs are free, forever.</b> if they found a place in your music, you can say thanks with a coffee. 🖤</p><a class="button" href="https://buymeacoffee.com/sammibabe666" target="_blank" rel="noopener" data-goatcounter-click="buy-me-a-coffee" data-goatcounter-title="Buy me a coffee">☕ buy me a coffee</a></div>
<div class="brandfoot"><img src="media/nola_drift_logo.png" alt="Nola Drift" width="900" height="569" loading="lazy"></div>
<footer><span class="nd">Nola Drift</span> · <a href="./">fx‑mic hub</a> · <a href="{REPO}">house music on github</a> · <a href="https://teenage.engineering/guides/ep-2350">official ep–2350 guide</a><br>
unofficial fan project. ep–2350 and fx‑mic are products of teenage engineering. these packs are not made, endorsed or supported by them.<br><a href="https://buymeacoffee.com/sammibabe666" data-goatcounter-click="buy-me-a-coffee" data-goatcounter-title="Buy me a coffee">☕ buy me a coffee</a></footer>
</main></div>
"""
    head = (
        '<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" '
        'content="width=device-width,initial-scale=1">\n<title>house music · Nola Drift fx‑mic hub</title>\n'
        '<meta name="description" content="HOUSE MUSIC for the FX-MIC: House of Motion and Afterhours '
        'Transmission. 8 effects, 8 original samples, previews, downloads and full documentation. Unofficial.">\n'
        "<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'"
        "%3E%3Ccircle cx='8' cy='8' r='7' fill='%23ff5a1f'/%3E%3C/svg%3E\">\n"
        f'{head_css}<style id="house-music">{PAGE_CSS}</style></head>')
    with open(os.path.join(hub, PAGE), "w") as f:
        f.write(head + body + tail)


# ---------------------------------------------------------------- assets
def copy_assets(hub):
    base = os.path.join(hub, COLL)
    for k, pk in PACKS.items():
        d = os.path.join(base, pk["slug"])
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(os.path.join(d, "fx"))
        disk = os.path.join(ROOT, pk["folder"], "fx-mic-disk")
        for fn in ["config.json"] + [f"{i}.wav" for i in range(1, 5)]:
            shutil.copy(os.path.join(disk, fn), os.path.join(d, fn))
        for fn in os.listdir(os.path.join(ROOT, pk["folder"], "FX")):
            shutil.copy(os.path.join(ROOT, pk["folder"], "FX", fn), os.path.join(d, "fx", fn))
        shutil.copy(os.path.join(ROOT, "dist", pk["zip"] + ".zip"), base)
    shutil.copy(os.path.join(ROOT, "dist", "HOUSE_MUSIC_COLLECTION.zip"), base)
    docs = os.path.join(base, "docs")
    shutil.rmtree(docs, ignore_errors=True)
    os.makedirs(docs)
    for fn in ("Installation.md", "FX-Reference.md", "Design-Notes.md", "Sample-Inventory.md"):
        shutil.copy(os.path.join(ROOT, "Documentation", fn), docs)
    for pk in PACKS.values():
        shutil.copy(os.path.join(ROOT, pk["folder"], "README.md"), os.path.join(docs, pk["folder"] + ".md"))
    shutil.copy(os.path.join(ROOT, "LICENSE"), os.path.join(docs, "LICENSE.txt"))


def update_builder(hub):
    path = os.path.join(hub, "build.html")
    src = open(path).read()
    m = re.search(r'(<script id="catalog" type="application/json">)(.*?)(</script>)', src, re.S)
    cat = json.loads(m.group(2))
    cat["collections"] = [c for c in cat["collections"] if c["id"] != "house"] + [{
        "id": "house", "name": "house music", "glyph": "◉", "color": "#ff5a1f",
        "page": PAGE, "commercial": True}]
    cat["fx"] = [f for f in cat["fx"] if f["c"] != "house"]
    cat["sounds"] = [s for s in cat["sounds"] if s["c"] != "house"]
    for pi, (k, pk) in enumerate(PACKS.items()):
        for fi, p in enumerate(pack_presets(k)):
            pj = preset_json(p)
            cat["fx"].append({
                "id": f"house{pi}f{fi}", "c": "house", "pack": pk["title"].lower(),
                "name": p["name"].lower(),
                "desc": f"{p['purpose']} Handle: {p['handle_text']} Shake: {p['shake_text']}",
                "chain": [x["effect"].lower() for x in p["chain"]], "sfirst": True,
                "preset": {kk: pj[kk] for kk in ("name", "list", "handle", "shake", "lfo", "trigger")
                           if kk in pj},
                "bad": []})
        for si, s in enumerate(SAMPLES[k]):
            url = f"{COLL}/{pk['slug']}/{s['pos'] + 1}.wav"
            with wave.open(os.path.join(hub, url)) as w:
                dur, sr = round(w.getnframes() / w.getframerate(), 2), w.getframerate()
            cat["sounds"].append({"id": f"house{pi}s{si}", "c": "house", "pack": pk["title"].lower(),
                                  "name": s["label"], "url": url,
                                  "bytes": os.path.getsize(os.path.join(hub, url)),
                                  "dur": dur, "sr": sr, "mode": s["playmode"]})
    new = json.dumps(cat, ensure_ascii=False, separators=(",", ":"))
    src = src[:m.start(2)] + new + src[m.end(2):]
    open(path, "w").write(src)
    return len(cat["fx"]), len(cat["sounds"]), len(cat["collections"])


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    hub = os.path.abspath(sys.argv[1])
    if not os.path.exists(os.path.join(hub, "dream-eater.html")):
        sys.exit("that doesn't look like the hub repo")
    copy_assets(hub)
    write_page(hub)
    nfx, nsnd, ncoll = update_builder(hub)
    print(f"hub updated: {PAGE}, {COLL}/, builder catalog now {nfx} fx / {nsnd} sounds / {ncoll} collections")


if __name__ == "__main__":
    main()
