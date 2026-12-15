# EP-2350 HOUSE MUSIC FX COLLECTION

**Two approaches to the dance floor.** From the warmth and energy of classic house to the
hypnotic darkness of underground afterhours, these EP-2350 FX collections are designed to
make every performance move. By **Nola Drift**.

📖 **[Open the guide on the FX-MIC hub](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/house-music.html)** — every preset explained, every sample playable, downloads.

| | Pack | Tagline | Genre | Presets |
|---|---|---|---|---|
| 01 | **HOUSE OF MOTION** | *FEEL THE GROOVE.* | Classic, disco and funky house | CLUB PUMP · DISCO FEVER · VOCAL CHOPPER · HANDS UP |
| 02 | **AFTERHOURS TRANSMISSION** | *LOSE THE CLOCK.* | Deep, tech and underground house | SUB PRESSURE · ACID CIRCUIT · MIDNIGHT DUB · BLACKOUT |

Each pack: 4 presets on the orange button (after the mic's built-in clean position) and
4 original synthesized samples on the white button. Every chain starts with the sample
block, so the samples run through whichever effect is active.

## Download

- [`dist/HOUSE_OF_MOTION.zip`](dist/HOUSE_OF_MOTION.zip) — config.json, 1–4.wav, README
- [`dist/AFTERHOURS_TRANSMISSION.zip`](dist/AFTERHOURS_TRANSMISSION.zip) — config.json, 1–4.wav, README
- [`dist/HOUSE_MUSIC_COLLECTION.zip`](dist/HOUSE_MUSIC_COLLECTION.zip) — everything

## Install

1. Update to the latest EP-2350 firmware (reload-on-eject needs 1.0.5+).
2. Remove the lower lid, connect USB-C and push the handle to power on. The **fx-mic disk** drive appears.
3. **Back up** the files already on the drive — that's how you restore the original configuration later.
4. Copy the pack's five files (`config.json`, `1.wav`–`4.wav`) to the drive **root**.
5. Eject. The mic restarts with the pack.

Won't start? Hold **white + grey** while it powers on and replace config.json.
Full steps: [Documentation/Installation.md](Documentation/Installation.md).

## Docs

- [FX-Reference.md](Documentation/FX-Reference.md) — all 8 presets: purpose, sound, chain, parameters, handle min/mid/max, shake, sources, uses, limitations
- [Design-Notes.md](Documentation/Design-Notes.md) — hardware research, achievable vs. approximated, pack comparison, effect order, live demo plan, QC checklist
- [Installation.md](Documentation/Installation.md) · [Sample-Inventory.md](Documentation/Sample-Inventory.md)
- Pack notes: [House-of-Motion/README.md](House-of-Motion/README.md) · [Afterhours-Transmission/README.md](Afterhours-Transmission/README.md)

### Honest notes

The EP-2350 has no gate, compressor, sidechain, resonance control or tempo sync. CLUB PUMP
and VOCAL CHOPPER build their pump and chop from an LFO on a volume stage, and ACID
CIRCUIT's resonance is a narrow EQ peak; these are labelled *achievable approximation*.
LFOs and delay times are tuned to ~124 BPM and free-running. Every config passes the static
validator below; **none has been confirmed on hardware yet**.

## Repo layout

```
House-of-Motion/
  fx-mic-disk/      config.json + 1-4.wav → copy to the drive root
  FX/               one preset JSON per effect
  Samples/          the four samples with descriptive names
  README.md         pack notes (also inside the pack zip)
Afterhours-Transmission/   (same layout)
dist/               zips
Documentation/
tools/
  presets.py            every preset and sample, defined once (edit here)
  generate_samples.py   synthesizes the 8 samples (deterministic)
  build.py              writes disks, FX JSON, READMEs, zips, FX-Reference.md
  validate.py           static checks against the EP-2350 guide and hub builder rules
```

```
python3 tools/generate_samples.py && python3 tools/build.py && python3 tools/validate.py
```

## Licence

Samples, presets and docs: CC BY 4.0, credit "Nola Drift" — free for any music, including
commercial releases. Scripts in `tools/`: MIT. See [LICENSE](LICENSE). No teenage
engineering factory samples or proprietary assets are included.

Part of the [Unofficial TE FX-MIC Hub](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/) ·
[buy me a coffee](https://buymeacoffee.com/sammibabe666) · Not affiliated with teenage engineering.

## Compliance

Self-audited for intellectual property, licensing and trademark issues on 14 December 2026: see [COMPLIANCE_AUDIT.md](COMPLIANCE_AUDIT.md).
