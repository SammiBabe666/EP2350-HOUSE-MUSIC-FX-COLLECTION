# EP-2350 HOUSE MUSIC FX COLLECTION

**Two house-music instruments for the teenage engineering EP-2350 FX.MIC — by Nola Drift.**

| | Pack | Tagline | Role |
|---|---|---|---|
| 01 | **HOUSE OF MOTION** | *FEEL THE GROOVE.* | the dance floor |
| 02 | **AFTERHOURS TRANSMISSION** | *LOSE THE CLOCK.* | the underground afterparty |

16 custom effects (8 per pack) plus 8 original synthesized samples. Every effect
is built only from what the EP-2350 really does.

---

## How the packs fit the hardware

The EP-2350 has **one** effect button, the orange one: *no effect* + 4 preset slots.
There is no green button. So each pack comes as **two disks**:

- **ORANGE SIDE** — performance FX (pump, filters, chops, strobes, acid, distortion)
- **GREEN SIDE** — space FX (echoes, rooms, reverbs, polish)

Both are played from the orange button. **Position 0 is always the hardware's own
clean bypass** and is never touched. The four samples (white = select,
grey = play) are the same on both sides.

### HOUSE OF MOTION

| Pos | ORANGE SIDE | GREEN SIDE |
|---|---|---|
| 0 | CLEAN | CLEAN |
| 1 | CLUB PUMP | VELVET FILTER |
| 2 | DISCO FEVER | WAREHOUSE ECHO |
| 3 | VOCAL CHOPPER | GOLDEN HOUR |
| 4 | STROBE MACHINE | HANDS UP |

Samples: 1 groove loop (start/stop) · 2 disco stab · 3 dancefloor riser (hold) · 4 clap roll

### AFTERHOURS TRANSMISSION

| Pos | ORANGE SIDE | GREEN SIDE |
|---|---|---|
| 0 | CLEAN | CLEAN |
| 1 | SUB PRESSURE | MIDNIGHT DUB |
| 2 | ACID CIRCUIT | CONCRETE ROOM |
| 3 | GHOST VOCAL | HYPNOTIC LOOP |
| 4 | RAVE COLLAPSE | BLACKOUT |

Samples: 1 warehouse loop (start/stop) · 2 metal hit · 3 sub drop · 4 blackout drone (hold)

---

## Install

1. Download a disk from [`dist/`](dist) (or copy a `fx-mic-disk-ORANGE` / `fx-mic-disk-GREEN` folder).
2. Connect the EP-2350 by USB-C and push the handle to power on. A drive called **fx-mic disk** appears.
3. Back up what's on the drive, then copy the disk's **five files** (`config.json`, `1.wav`–`4.wav`) to the drive root.
4. Eject. The unit restarts with the new pack.

Only one disk fits on the unit at a time. If the unit won't start, hold white + grey
while powering on connected to a computer and restore a backup.

---

## Docs

- [Documentation/FX-Reference.md](Documentation/FX-Reference.md) — all 16 effects: purpose, sound, chain, parameters, handle min/mid/max, shake, sources, uses, limitations
- [Documentation/Design-Notes.md](Documentation/Design-Notes.md) — hardware research, achievable vs. approximated effects, pack summaries, pack comparison, effect order, live demo plan, QC checklist

### Honest notes

The EP-2350 has no gate, compressor, chorus, resonance control or tempo sync.
CLUB PUMP, VOCAL CHOPPER, STROBE MACHINE and RAVE COLLAPSE build their pumps and
gates from an LFO on a volume stage; GOLDEN HOUR's chorus is a modulated short
delay; ACID CIRCUIT's resonance is a narrow EQ peak. These are labelled
**Achievable approximation** in the reference. LFO speeds and delay times are
tuned for ~124 BPM and are free-running — expect to fine-tune by ear.

---

## Repo layout

```
House-of-Motion/
  fx-mic-disk-ORANGE/      config.json + 1-4.wav  → copy to the drive root
  fx-mic-disk-GREEN/       config.json + 1-4.wav
  FX/                      one reference JSON per effect
  Samples/                 the four samples with descriptive names
Afterhours-Transmission/   (same layout)
dist/                      zipped disks
Documentation/
tools/
  presets.py               every effect, defined once (edit here)
  generate_samples.py      synthesizes the 8 samples (deterministic)
  build.py                 writes disks, FX refs, zips, FX-Reference.md
  validate.py              checks disks against the EP-2350 spec
```

Rebuild after any change:

```
python3 tools/generate_samples.py
python3 tools/build.py
python3 tools/validate.py
```

---

Part of the [Unofficial TE FX-MIC Hub](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub) ·
Support: [buymeacoffee.com/sammibabe666](https://buymeacoffee.com/sammibabe666)

Not affiliated with teenage engineering.
