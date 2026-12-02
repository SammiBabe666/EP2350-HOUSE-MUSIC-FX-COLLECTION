# Design Notes — EP-2350 House Music FX Collection

Two house-music instruments for the teenage engineering EP-2350 FX.MIC, by **Nola Drift**.

- **HOUSE OF MOTION** — *Feel the groove.* The dance floor.
- **AFTERHOURS TRANSMISSION** — *Lose the clock.* The underground afterparty.

Per-effect detail (all ten required fields for all 16 effects) is in
[FX-Reference.md](FX-Reference.md). This file covers the hardware research, the
achievable-vs-aspirational calls, and the pack-level material.

---

## 1. Hardware research: what the EP-2350 can and can't do

Sources: the official guide at teenage.engineering/guides/ep-2350.

| Area | What the hardware actually offers | What that means for these packs |
|---|---|---|
| Buttons | **Orange** button: no effect + 4 preset slots (pos 0–3). **White** button: choose one of 4 samples. **Grey** button: play it. | There is **no green button**. Each pack ships as two disks — ORANGE SIDE and GREEN SIDE — both played from the orange button. |
| Position 0 | The orange button's "no effect" position is built in. | CLEAN is guaranteed bit-for-bit untouched. Packs never define it. |
| Effects | DIST, LOWPASS, HIGHPASS, DELAY, REVERB, EQUALISER, HARMONY, SAMPLE, SPRING-MIX, RING, SSB. DELAY, REVERB, HARMONY, SSB: once per chain. | Every preset is built only from these. |
| Handle | One parameter per preset, `base + depth × position`, or the LFO's speed. | Exactly one handle target per effect; inverted (negative depth) where "push = darker" reads better. |
| Shake | One parameter per preset, temporary offset. | Each effect has its own shake personality (duck, wah, stutter, flash, bloom, throw, shimmer, wash, swell, snarl, apparition, blast, dub throw, clank, spin, surge). |
| LFO | One per preset: sine, square, sawtooth, random. Speed has no documented range. | Used for pump, chop, strobe, wobble, chorus-style drift. Not tempo-synced. |
| Samples | 4 WAVs named 1–4.wav, ≈1 MB disk total, oneshot / hold / startstop. | 4 synthesized house tools per pack, 610–730 KB per disk. |
| Output | Line level, "not hi-fi", no limiter. | Distortion and EQ gains are capped; set the output pot with the handle fully pushed. |

### Achievable vs. aspirational

| Brief asked for | Reality on the EP-2350 | What the pack does instead |
|---|---|---|
| Sidechain pumping (CLUB PUMP) | No compressor or sidechain. | Sawtooth LFO on DELAY dry-level (wet at 0, so DELAY is just a volume stage) = ramp-shaped duck. |
| Gating / chopping (VOCAL CHOPPER, STROBE MACHINE, RAVE COLLAPSE) | No gate. | Square LFO on DELAY dry-level. |
| Tempo-synced anything | No tempo, clock or sync. | LFO speeds and delay times are tuned for ~124 BPM and free-running. Retune for other tempos. |
| Handle controlling pump *depth* | Only LFO **speed** is documented as a handle target. | CLUB PUMP's handle opens a filter instead (the classic filtered-pump move). Changing it to `"target": "lfo", "param": "depth"` is untested and could stop the unit from starting. |
| Resonant filter (ACID CIRCUIT) | LOWPASS has only `cutoff`. | High-Q EQUALISER peak supplies resonance; handle sweeps the peak. |
| Handle on resonance *and* cutoff | One handle target. | Handle sweeps the peak position; resonance is fixed high. |
| Chorus (GOLDEN HOUR) | No chorus effect. | Very short DELAY with a slow sine LFO on `time` — the standard chorus recipe. |
| Pitch shifting (GHOST VOCAL) | HARMONY, pitch 0.5–2.0. | Fully achievable: octave down (0.5). |
| Stereo echo | DELAY `cross-feed` and `balance`. | Fully achievable. |
| Two-parameter handles (feedback *and* darkness) | One handle target. | Feedback goes on the handle; darkness is fixed or slowly LFO-drifted. |

---

## 2. Pack summaries

### HOUSE OF MOTION — *Feel the groove.*

Warm, bright, funky and pumping. Every effect is built to make a sound move
with the groove, never against it. Low end is protected in every spatial
effect so the kick stays tight.

| Side | Pos | Effect | One-line role | Handle | Shake |
|---|---|---|---|---|---|
| ORANGE | 0 | CLEAN | Hardware bypass | — | — |
| ORANGE | 1 | CLUB PUMP | Quarter-note duck | Filter brightness | Hard duck |
| ORANGE | 2 | DISCO FEVER | Warm moving disco tone | Low-pass sweep | Wah accent |
| ORANGE | 3 | VOCAL CHOPPER | 8th-note vocal chops | Chop hardness | Stutter burst |
| ORANGE | 4 | STROBE MACHINE | 16th → 32nd strobe | Strobe speed | Flash (thin-out) |
| GREEN | 0 | CLEAN | Hardware bypass | — | — |
| GREEN | 1 | VELVET FILTER | Smooth DJ low-pass | Cutoff | Filter bloom |
| GREEN | 2 | WAREHOUSE ECHO | Syncopated stereo echo | Feedback | Echo throw |
| GREEN | 3 | GOLDEN HOUR | Warm polish + shimmer | Saturation | Shimmer bloom |
| GREEN | 4 | HANDS UP | Big delay + reverb | Reverb amount | Delay wash |

Samples: groove loop (start/stop), disco stab, dancefloor riser (hold), clap roll.

### AFTERHOURS TRANSMISSION — *Lose the clock.*

Dark, hypnotic, industrial. Darker filters, longer feedback, octave-down
voices, metallic edges and heavier saturation than HOUSE OF MOTION — but
every maximum is still capped short of runaway or harshness.

| Side | Pos | Effect | One-line role | Handle | Shake |
|---|---|---|---|---|---|
| ORANGE | 0 | CLEAN | Hardware bypass | — | — |
| ORANGE | 1 | SUB PRESSURE | Low-end weight | Saturation | Sub swell |
| ORANGE | 2 | ACID CIRCUIT | Resonant acid squelch | Peak sweep | Distortion snarl |
| ORANGE | 3 | GHOST VOCAL | Octave-down haunted voice | Darkness (inverted) | Reverb apparition |
| ORANGE | 4 | RAVE COLLAPSE | Gated distortion drain | High-pass collapse | Distortion blast |
| GREEN | 0 | CLEAN | Hardware bypass | — | — |
| GREEN | 1 | MIDNIGHT DUB | Dark dub delay | Feedback | Dub throw |
| GREEN | 2 | CONCRETE ROOM | Short concrete room | Room size | Ring-mod clank |
| GREEN | 3 | HYPNOTIC LOOP | Evolving 16th echoes | Repetition | Stereo spin |
| GREEN | 4 | BLACKOUT | Massive dark wash | Reverb amount | Feedback surge |

Samples: warehouse loop (start/stop), metal hit, sub drop, blackout drone (hold).

---

## 3. Comparing the two packs

| | HOUSE OF MOTION | AFTERHOURS TRANSMISSION |
|---|---|---|
| Mood | Daylight, joy, sweat | 3 AM, hypnosis, pressure |
| Filters | Open, bright, presence peaks | Closed, dark, low-passed tails |
| Saturation | Warm, light (DIST 2–4) | Heavy, controlled (DIST 6–14, shakes to 34) |
| Space | Bright halls and ping-pong echoes | Concrete rooms, dub echoes, black washes |
| Modulation | Groove-locked pumps, chops and wobbles | Drifting, random, evolving |
| Voice | Diva chops, golden polish | Octave-down ghosts |
| Handle feel | "Open up" — pushing = brighter, bigger | "Go deeper" — pushing = darker, heavier, more |
| Shake feel | Celebratory accents | Violent or eerie events |

Shared DNA: the same CLEAN position, the same ~124 BPM tuning, the same
"one handle, one shake, one job" design, and complementary roles — a set can
start in HOUSE OF MOTION and descend into AFTERHOURS TRANSMISSION.

---

## 4. Recommended effect order

Slot order already follows a performance arc on each side:

- **Orange sides** go from groove → colour → rhythm → destruction
  (PUMP → FEVER → CHOPPER → STROBE; PRESSURE → ACID → GHOST → COLLAPSE).
  The most extreme effect is one click before CLEAN, so you can slam back to
  dry on the drop.
- **Green sides** go from subtle → space → bigger space
  (VELVET → WAREHOUSE → GOLDEN → HANDS UP; DUB → CONCRETE → HYPNOTIC → BLACKOUT).

Suggested set order across disks:

1. HOUSE OF MOTION — GREEN (warm-up: filters, echoes, polish)
2. HOUSE OF MOTION — ORANGE (peak time: pump, chops, strobes)
3. AFTERHOURS TRANSMISSION — ORANGE (the turn: pressure, acid, ghosts)
4. AFTERHOURS TRANSMISSION — GREEN (deep end: dub, rooms, blackout)

Disk swaps take a restart, so plan them between tracks or sets.

---

## 5. Live-performance demonstration plan

A ~10-minute demo video or live set, one disk at a time. Feed the EP-2350
into a mixer or koii (not headphones). Set the output pot with the handle
fully pushed on the loudest preset first.

**HOUSE OF MOTION — ORANGE (3 min)**
1. Start the groove loop (white → 1, grey). CLEAN for 4 bars.
2. CLUB PUMP on a sung held note; handle low → push in over 8 bars. Shake on the 1.
3. DISCO FEVER over the loop; slow 16-bar handle sweep.
4. VOCAL CHOPPER on a sustained vocal; push for harder chops, shake for a stutter fill.
5. STROBE MACHINE for the last bar; push all the way; click to CLEAN on the drop.

**HOUSE OF MOTION — GREEN (2 min)**
1. VELVET FILTER intro from muffled to open.
2. WAREHOUSE ECHO: a clap roll (white → 4) with an echo throw.
3. GOLDEN HOUR on spoken word to show the polish.
4. HANDS UP: shout one word, push, shake for the wash.

**AFTERHOURS TRANSMISSION — ORANGE (3 min)**
1. Warehouse loop + SUB PRESSURE; push on the drop.
2. ACID CIRCUIT: hum one note, ride the handle like a cutoff knob, shake to snarl.
3. GHOST VOCAL: spoken line, push so it sinks; shake for the apparition.
4. RAVE COLLAPSE over 4 bars into a sub drop (white → 3), back to CLEAN.

**AFTERHOURS TRANSMISSION — GREEN (2 min)**
1. MIDNIGHT DUB on metal hits (white → 2), dub throws with shake.
2. CONCRETE ROOM on claps; shake for the clank.
3. HYPNOTIC LOOP: one syllable → a pattern; shake to spin it.
4. BLACKOUT over the drone (white → 4, hold); push to total wash; release to silence.

---

## 6. Quality-control checklist

Run `python3 tools/validate.py` first (checks JSON, ranges, rows, once-per-chain,
sample names and disk size). Then on the hardware, for each of the four disks:

**Load**
- [ ] Disk copied to the drive root, ejected, unit restarts without error.
- [ ] Pack name appears; all four presets and CLEAN cycle on the orange button.
- [ ] All four samples select (white) and play (grey) with the right playmode.

**Every preset**
- [ ] CLEAN is unaffected.
- [ ] Handle at 0%, 50% and 100% matches FX-Reference.md.
- [ ] Handle at 100% is not harsh, clipping or runaway.
- [ ] Shake does its own distinct thing and settles back.
- [ ] Tested on: drum loop, four-on-the-floor kick, hats/claps, bassline, synth
      stab, sampled vocal, spoken word, ambient texture.
- [ ] No mic feedback with the speaker at normal distance (ACID CIRCUIT and
      CONCRETE ROOM most at risk).

**Tuning (expected first-pass adjustments)**
- [ ] LFO speeds feel right at your tempo (pump on quarters, chopper on 8ths,
      strobe on 16ths). Adjust `speed` in `tools/presets.py`.
- [ ] CLUB PUMP ramp direction is "duck then swell" (if not, set `phase` 0.5 or
      flip LFO depth).
- [ ] Delay times sit in the groove (WAREHOUSE ECHO 0.36, MIDNIGHT DUB 0.55,
      HYPNOTIC LOOP 0.27).
- [ ] GOLDEN HOUR wobble is chorus, not seasick.
- [ ] Output pot set with the loudest preset's handle fully in.

**Identity**
- [ ] HOUSE OF MOTION sounds warm, vibrant, funky, danceable.
- [ ] AFTERHOURS TRANSMISSION sounds dark, hypnotic, industrial, underground.
- [ ] No two effects feel like the same effect.

After any change: `python3 tools/build.py && python3 tools/validate.py`.
