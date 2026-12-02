"""
EP-2350 HOUSE MUSIC FX COLLECTION — single source of truth.

Every preset in the collection is defined here once. tools/build.py turns
this file into the config.json files that go on the "fx-mic disk", the
per-FX reference JSONs, and the generated FX reference document.

Hardware facts this file is built around (teenage.engineering/guides/ep-2350):
  * The ORANGE button steps through "no effect" + 4 preset slots (pos 0-3).
    "No effect" is the hardware's own clean position — it cannot be edited,
    which is exactly what POSITION 0: CLEAN requires.
  * There is no GREEN button. Each pack therefore ships as two loadable
    disks: ORANGE SIDE (performance FX) and GREEN SIDE (space FX). Both use
    the orange button on the unit; you swap sides by copying the other disk.
  * One "handle", one "shake", one "lfo" block per preset.
  * DELAY, REVERB, HARMONY and SSB may appear once per chain.
  * No gate, compressor, sidechain, chorus, tempo sync or resonance control
    exists. Where the brief asks for one, the preset builds the closest
    achievable version from the real effects and says so in `status`.

Parameter values are 0-1 unless the official docs give another range
(DIST amount 0-40, HARMONY pitch 0.5-2.0, RING frequency in Hz, EQ GAIN -1..1).
LFO speed has no documented range; values here assume roughly cycles per
second and are tuned for ~124 BPM. Treat them as starting points.
"""

BPM = 124
Q_NOTE = round(BPM / 60, 2)        # 2.07  cycles/s  = quarter notes
E_NOTE = round(BPM / 60 * 2, 2)    # 4.13  = 8th notes
S_NOTE = round(BPM / 60 * 4, 2)    # 8.27  = 16th notes

ACHIEVABLE = "Achievable"
APPROX = "Achievable approximation"

PACKS = {
    "house-of-motion": {
        "title": "HOUSE OF MOTION",
        "folder": "House-of-Motion",
        "tagline": "FEEL THE GROOVE.",
        "identity": "Classic house for the dance floor: Chicago, 90s, disco, funky, "
                    "soulful and vocal house. Warm, bright, pumping, polished.",
        "role": "the dance floor",
    },
    "afterhours-transmission": {
        "title": "AFTERHOURS TRANSMISSION",
        "folder": "Afterhours-Transmission",
        "tagline": "LOSE THE CLOCK.",
        "identity": "Dark underground house at 3 AM: deep, tech, minimal and warehouse "
                    "house. Heavy low end, hypnotic repetition, concrete rooms, "
                    "distant voices.",
        "role": "the underground afterparty",
    },
}

# ---------------------------------------------------------------------------
# HOUSE OF MOTION
# ---------------------------------------------------------------------------

PRESETS = [
    # ---------------- ORANGE SIDE -----------------------------------------
    {
        "pack": "house-of-motion", "side": "orange", "slot": 1,
        "name": "CLUB PUMP",
        "comment": "filtered quarter-note pump. handle opens the filter, shake ducks hard",
        "status": APPROX,
        "purpose": "Gives anything — a held vocal, a pad, a whole mix — the breathing "
                   "quarter-note pulse of a sidechained house record.",
        "sonic": "A warm, rounded duck-and-swell on every beat. With the handle down it "
                 "sounds like the club through the next-room wall; pushed in, the pump "
                 "bursts into full brightness.",
        "chain": [
            {"effect": "EQUALISER", "CUTOFF": 0.12, "Q": 0.3, "GAIN": 0.2},
            {"effect": "LOWPASS", "cutoff": 0.3},
            {"effect": "DELAY", "time": 0.1, "wet-level": 0.0, "dry-level": 1.0,
             "echo": 0.0},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 1, "param": "cutoff", "depth": 0.7},
        "shake": {"row": 2, "param": "dry-level", "depth": -0.8},
        "lfo": {"row": 2, "param": "dry-level", "depth": 0.55, "shape": "sawtooth",
                "speed": Q_NOTE, "phase": 0},
        "trigger": {"row": 3},
        "processing": "Low-shelf-style EQ lift → low-pass filter (handle) → DELAY used "
                      "with wet 0 as a clean volume stage → sawtooth LFO on that dry "
                      "level = ramp-shaped duck once per beat → SAMPLE.",
        "handle_min": "Filter at 0.30: muffled, warm pump — the 'outside the club' sound.",
        "handle_mid": "Filter around 0.65: vocals and stabs clear, still soft on top.",
        "handle_max": "Filter fully open (1.0): full-brightness pumping, the drop.",
        "curve": "Linear handle mapping; the filter cutoff responds roughly "
                 "logarithmically, so most audible change happens in the first half.",
        "live": "Hold it low through a breakdown, then push in on the downbeat of the "
                "drop. The pump keeps running whatever the handle does, so the groove "
                "never stops.",
        "shake_text": "A hard duck: the dry level drops sharply for a moment, like a "
                 "heavier kick landing on the sidechain. Use on the one before a drop.",
        "sources": "Sustained vocals, pads, organ chords, spoken word, full mixes.",
        "application": "Breakdown-to-drop builds; turning a static loop into a pumping one.",
        "limits": "No real sidechain or compressor exists — the pump is an LFO, so it is "
                  "free-running, not locked to your track's tempo. Speed is set for "
                  "~124 BPM; nudge `speed` for other tempos. If the ramp sounds "
                  "backwards, flip the LFO `depth` sign or set `phase` to 0.5. Depth of "
                  "the pump cannot be put on the handle with documented syntax (only "
                  "LFO speed can), so the handle controls brightness instead.",
    },
    {
        "pack": "house-of-motion", "side": "orange", "slot": 2,
        "name": "DISCO FEVER",
        "comment": "warm drive + moving disco peak. handle = filter, shake = sweep",
        "status": ACHIEVABLE,
        "purpose": "Turns plain material into a bright, saturated, moving disco sample — "
                   "the filtered-loop sound of French and disco house.",
        "sonic": "Gentle tape-like warmth with a presence peak that slowly swims up and "
                 "down, like an auto-wah on a disco guitar.",
        "chain": [
            {"effect": "DIST", "amount": 4.0, "mix": 0.35, "lowpass-cutoff": 0.8,
             "highpass-cutoff": 0.05},
            {"effect": "EQUALISER", "CUTOFF": 0.6, "Q": 0.45, "GAIN": 0.35},
            {"effect": "LOWPASS", "cutoff": 0.35},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 2, "param": "cutoff", "depth": 0.65},
        "shake": {"row": 1, "param": "CUTOFF", "depth": 0.3},
        "lfo": {"row": 1, "param": "CUTOFF", "depth": 0.15, "shape": "sine",
                "speed": 0.5, "phase": 0},
        "trigger": {"row": 3},
        "processing": "Light DIST (warmth, top rolled off) → peaking EQ whose centre is "
                      "swept by a slow sine LFO → low-pass filter (handle) → SAMPLE.",
        "handle_min": "Low-pass at 0.35: a dark, filtered disco loop.",
        "handle_mid": "Around 0.68: the classic half-open filter-house tone.",
        "handle_max": "Fully open: bright, sparkling, full disco.",
        "curve": "Linear mapping, log-feeling cutoff. Smooth enough for slow 8-bar sweeps.",
        "live": "The filter-house move: ride the handle slowly over 8 or 16 bars. The "
                "sine wobble keeps it alive even when the handle is still.",
        "shake_text": "Throws the presence peak upward for a moment — a quick 'wah' accent.",
        "sources": "Disco samples, funk guitar, Rhodes, vocal hooks, string stabs.",
        "application": "Filter-house sweeps; making a dull sample sound like a record.",
        "limits": "LOWPASS has no resonance control; the EQ peak supplies the 'bite' "
                  "instead. Keep DIST mix low — the unit has no output limiter.",
    },
    {
        "pack": "house-of-motion", "side": "orange", "slot": 3,
        "name": "VOCAL CHOPPER",
        "comment": "8th-note vocal chops with echo ghosts. handle = hardness, shake = stutter",
        "status": APPROX,
        "purpose": "Makes sustained vocals and pads percussive — the chopped-diva "
                   "sound of 90s vocal house.",
        "sonic": "The voice cuts on and off in 8th notes; a short echo fills the gaps "
                 "with ghost syllables when the handle is out.",
        "chain": [
            {"effect": "HIGHPASS", "cutoff": 0.08},
            {"effect": "DELAY", "time": 0.12, "wet-level": 0.5, "dry-level": 1.0,
             "echo": 0.2, "lowpass-cutoff": 0.7, "highpass-cutoff": 0.2},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 1, "param": "wet-level", "depth": -0.5},
        "shake": {"row": 1, "param": "echo", "depth": 0.5},
        "lfo": {"row": 1, "param": "dry-level", "depth": 0.95, "shape": "square",
                "speed": E_NOTE, "phase": 0},
        "trigger": {"row": 2},
        "processing": "High-pass (clears mic rumble) → DELAY whose dry level is gated by "
                      "a square LFO at 8th notes, while its short wet echo fills the "
                      "gaps → SAMPLE.",
        "handle_min": "Echo wet 0.5: soft chop, gaps filled with ghost repeats.",
        "handle_mid": "Wet 0.25: clearly chopped with a faint tail.",
        "handle_max": "Wet 0: hard, dry, percussive chop.",
        "curve": "Linear, inverted (pushing in removes echo). Predictable all the way.",
        "live": "Sing or play a long note and push the handle to 'tighten' the chop. "
                "Never harsh at max — it is only dry chops.",
        "shake_text": "A stutter burst: echo feedback jumps up, so the last chop repeats "
                 "several times and fades — a rhythmic fill.",
        "sources": "Sampled vocals, sung lines, spoken word, organ, pads.",
        "application": "Vocal hooks, call-and-response with the DJ, turning pads into rhythm.",
        "limits": "No gate exists; the chop is a square LFO on DELAY dry level, "
                  "free-running and not tempo-synced. Square-wave edges may click on "
                  "very loud material.",
    },
    {
        "pack": "house-of-motion", "side": "orange", "slot": 4,
        "name": "STROBE MACHINE",
        "comment": "16th strobe gate. handle = strobe speed, shake = flash",
        "status": APPROX,
        "purpose": "A transition weapon: fast gating that makes the last bar before a "
                   "drop flicker like strobe lights.",
        "sonic": "Rapid on/off flicker at 16th notes that accelerates toward a buzz as "
                 "the handle goes in.",
        "chain": [
            {"effect": "HIGHPASS", "cutoff": 0.05},
            {"effect": "DELAY", "time": 0.05, "wet-level": 0.0, "dry-level": 1.0,
             "echo": 0.0},
            {"effect": "SAMPLE"},
        ],
        "handle": {"target": "lfo", "param": "speed", "depth": 8.0},
        "shake": {"row": 0, "param": "cutoff", "depth": 0.5},
        "lfo": {"row": 1, "param": "dry-level", "depth": 1.0, "shape": "square",
                "speed": S_NOTE, "phase": 0},
        "trigger": {"row": 2},
        "processing": "High-pass → DELAY as a volume stage, fully gated by a square LFO "
                      "→ handle drives the LFO's speed (documented handle-to-LFO "
                      "target) → SAMPLE.",
        "handle_min": "~8.3 cycles/s: 16th-note strobe.",
        "handle_mid": "~12 cycles/s: triplet-ish flutter.",
        "handle_max": "~16 cycles/s: 32nd-note buzz-roll.",
        "curve": "Linear speed increase. Depth capped at +8 so it never turns into "
                 "an audio-rate buzz.",
        "live": "Engage on the last bar before a drop and push in steadily — a built-in "
                "riser. Release to snap back to clean via the orange button.",
        "shake_text": "A white 'flash': the high-pass jumps up and the sound thins out for a "
                 "moment, like a strobe hit.",
        "sources": "Full mixes, hi-hats, claps, sustained synths, crowd noise.",
        "application": "Pre-drop rolls, transitions between records, build-ups.",
        "limits": "Free-running LFO, not tempo-synced. LFO speed range is undocumented; "
                  "if the top end sounds like a buzz on your unit, lower handle depth.",
    },

    # ---------------- GREEN SIDE ------------------------------------------
    {
        "pack": "house-of-motion", "side": "green", "slot": 1,
        "name": "VELVET FILTER",
        "comment": "smooth warm low-pass. handle opens, shake blooms",
        "status": ACHIEVABLE,
        "purpose": "The cleanest, most musical filter in the collection — a warm "
                   "DJ-mixer low-pass for long, smooth sweeps.",
        "sonic": "Soft, velvety, no bite. A touch of warmth so even the closed "
                 "position sounds full rather than thin.",
        "chain": [
            {"effect": "DIST", "amount": 2.0, "mix": 0.2, "lowpass-cutoff": 0.7},
            {"effect": "LOWPASS", "cutoff": 0.12},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 1, "param": "cutoff", "depth": 0.88},
        "shake": {"row": 1, "param": "cutoff", "depth": 0.4},
        "lfo": None,
        "trigger": {"row": 2},
        "processing": "Very light saturation for body → single LOWPASS on the handle → "
                      "SAMPLE.",
        "handle_min": "Cutoff 0.12: deep and muffled, kick and bass only.",
        "handle_mid": "Cutoff ~0.56: warm, mids present, highs soft.",
        "handle_max": "Cutoff 1.0: fully open, practically clean.",
        "curve": "Linear mapping across nearly the full filter range; feels "
                 "logarithmic, like a DJ filter knob.",
        "live": "No LFO, so it does only what your hand does — ideal for precise "
                "sweeps and for blending into the next record.",
        "shake_text": "A filter bloom: the cutoff jumps open briefly, then settles back.",
        "sources": "Everything: full mixes, drum loops, basslines, vocals.",
        "application": "Intros and outros, breakdowns, smooth record transitions.",
        "limits": "No resonance or high-pass option on the same handle.",
    },
    {
        "pack": "house-of-motion", "side": "green", "slot": 2,
        "name": "WAREHOUSE ECHO",
        "comment": "syncopated stereo echo. handle = feedback, shake = throw",
        "status": ACHIEVABLE,
        "purpose": "A dotted, off-beat stereo delay that makes claps, stabs and vocal "
                   "phrases bounce around the groove.",
        "sonic": "Repeats that ping between left and right, trimmed top and bottom so "
                 "they sit behind the beat instead of muddying it.",
        "chain": [
            {"effect": "DELAY", "time": 0.36, "echo": 0.3, "wet-level": 0.4,
             "dry-level": 1.0, "cross-feed": 0.5, "lowpass-cutoff": 0.7,
             "highpass-cutoff": 0.25, "balance": 0.5},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 0, "param": "echo", "depth": 0.45},
        "shake": {"row": 0, "param": "wet-level", "depth": 0.5},
        "lfo": None,
        "trigger": {"row": 1},
        "processing": "One DELAY with cross-feed for stereo bounce and band-limited "
                      "repeats → SAMPLE.",
        "handle_min": "Feedback 0.30: two or three tidy repeats.",
        "handle_mid": "Feedback ~0.52: a trail that lasts about a bar.",
        "handle_max": "Feedback 0.75: long trails that still decay — never runaway.",
        "curve": "Linear. Feedback is capped at 0.75 so the maximum stays usable.",
        "live": "Push the handle on the last word of a vocal phrase so it echoes into "
                "the next bar, then let go.",
        "shake_text": "An echo throw: wet level jumps up so a single hit flies out loudly "
                 "into the delay.",
        "sources": "Claps, snares, vocal phrases, organ stabs, spoken word.",
        "application": "Vocal throws, fills, filling space in sparse grooves.",
        "limits": "Delay time is free, not tempo-synced; the doc labels it 'decay' with "
                  "no units. 0.36 is a starting point — tune by ear to your BPM.",
    },
    {
        "pack": "house-of-motion", "side": "green", "slot": 3,
        "name": "GOLDEN HOUR",
        "comment": "warm saturation + chorus-like shimmer. handle = colour, shake = bloom",
        "status": APPROX,
        "purpose": "A finishing polish: makes a vocal or a pad sound expensive, warm "
                   "and wide, like it came off a soulful house record.",
        "sonic": "Low-mid warmth, soft tape saturation and a gentle chorus-style "
                 "shimmer from a tiny, slowly wobbling delay.",
        "chain": [
            {"effect": "EQUALISER", "CUTOFF": 0.3, "Q": 0.2, "GAIN": 0.2},
            {"effect": "DIST", "amount": 3.0, "mix": 0.15, "lowpass-cutoff": 0.75},
            {"effect": "DELAY", "time": 0.03, "echo": 0.0, "wet-level": 0.35,
             "dry-level": 1.0, "cross-feed": 0.4},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 1, "param": "mix", "depth": 0.35},
        "shake": {"row": 2, "param": "wet-level", "depth": 0.35},
        "lfo": {"row": 2, "param": "time", "depth": 0.01, "shape": "sine",
                "speed": 0.6, "phase": 0},
        "trigger": {"row": 3},
        "processing": "Broad low-mid EQ lift → light DIST (handle sets how much) → very "
                      "short DELAY whose time is wobbled by a slow sine LFO, the "
                      "classic recipe for chorus → SAMPLE.",
        "handle_min": "Saturation mix 0.15: subtle polish, nearly transparent.",
        "handle_mid": "Mix ~0.33: audibly warm and thick.",
        "handle_max": "Mix 0.50: rich and saturated, still not distorted.",
        "curve": "Linear and gentle — the whole range is musical.",
        "live": "Set and forget for a vocal, or push in on choruses for extra glow.",
        "shake_text": "A shimmer bloom: the chorus layer swells for a moment.",
        "sources": "Soulful vocals, Rhodes, pads, acoustic samples, spoken word.",
        "application": "Lead vocals, warm-up sets, making thin sources sound finished.",
        "limits": "There is no chorus effect. This is a modulated short delay — "
                  "chorus-like, but listen for slight pitch wobble. If LFO depth 0.01 "
                  "is too much or too little on your unit, adjust it first.",
    },
    {
        "pack": "house-of-motion", "side": "green", "slot": 4,
        "name": "HANDS UP",
        "comment": "big delay + reverb for vocal throws. handle = space, shake = wash",
        "status": ACHIEVABLE,
        "purpose": "The 'everybody put your hands up' moment: big, bright, "
                   "dramatic space for vocal throws and breakdowns.",
        "sonic": "A bright hall-sized reverb fed by a quarter-note-ish echo; low end "
                 "is kept out of the tail so the kick stays tight.",
        "chain": [
            {"effect": "DELAY", "time": 0.5, "echo": 0.4, "wet-level": 0.3,
             "dry-level": 1.0, "cross-feed": 0.3, "highpass-cutoff": 0.3,
             "lowpass-cutoff": 0.8},
            {"effect": "REVERB", "time": 0.85, "wet-level": 0.25, "dry-level": 1.0,
             "highpass-cutoff": 0.3},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 1, "param": "wet-level", "depth": 0.5},
        "shake": {"row": 0, "param": "wet-level", "depth": 0.6},
        "lfo": None,
        "trigger": {"row": 2},
        "processing": "Stereo DELAY → long REVERB (handle sets wet), both high-passed "
                      "to protect the low end → SAMPLE.",
        "handle_min": "Reverb wet 0.25: big but tasteful.",
        "handle_mid": "Wet 0.50: dramatic stadium space.",
        "handle_max": "Wet 0.75: a wash — the voice floats over the track.",
        "curve": "Linear. Dry stays at 1.0 so the source never vanishes.",
        "live": "Shout a word, push the handle, let the space carry the breakdown.",
        "shake_text": "A delay wash: the echo layer floods in, filling the reverb with "
                 "repeats.",
        "sources": "Vocals, MC shouts, claps, piano chords, crowd noise.",
        "application": "Breakdowns, vocal throws, end-of-set moments.",
        "limits": "REVERB and DELAY are each once-per-chain, so this preset uses both "
                  "of its allowances.",
    },

    # -----------------------------------------------------------------------
    # AFTERHOURS TRANSMISSION
    # -----------------------------------------------------------------------
    {
        "pack": "afterhours-transmission", "side": "orange", "slot": 1,
        "name": "SUB PRESSURE",
        "comment": "low-end weight + controlled saturation. handle = drive, shake = swell",
        "status": ACHIEVABLE,
        "purpose": "Adds weight and chest-pressure to bass-heavy material without "
                   "turning it into fizz.",
        "sonic": "A deep low-end lift and dark, rounded saturation. The top end is "
                 "trimmed so it feels heavy, not harsh.",
        "chain": [
            {"effect": "EQUALISER", "CUTOFF": 0.08, "Q": 0.25, "GAIN": 0.4},
            {"effect": "DIST", "amount": 6.0, "mix": 0.2, "lowpass-cutoff": 0.35,
             "highpass-cutoff": 0.0},
            {"effect": "LOWPASS", "cutoff": 0.7},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 1, "param": "mix", "depth": 0.45},
        "shake": {"row": 0, "param": "GAIN", "depth": 0.3},
        "lfo": None,
        "trigger": {"row": 3},
        "processing": "Low-frequency EQ boost → dark DIST with its own low-pass so only "
                      "the lows saturate (handle) → LOWPASS to remove fizz → SAMPLE.",
        "handle_min": "Drive mix 0.20: heavier, still clean.",
        "handle_mid": "Mix ~0.43: thick, warm, pushing.",
        "handle_max": "Mix 0.65: saturated pressure, still rounded.",
        "curve": "Linear, capped at 0.65 to keep headroom.",
        "live": "Push on the drop to make the bass physically bigger; pull back for "
                "breakdowns.",
        "shake_text": "A sub swell: the low boost rises for a moment, like a pressure wave.",
        "sources": "Basslines, kicks, low voices, drones, full mixes.",
        "application": "Making a thin mix club-heavy; low-voice spoken word.",
        "limits": "No limiter or compressor exists. Set the output pot under the lid "
                  "with the handle fully in, then everything below is safe.",
    },
    {
        "pack": "afterhours-transmission", "side": "orange", "slot": 2,
        "name": "ACID CIRCUIT",
        "comment": "squelchy resonant acid peak. handle = sweep, shake = snarl",
        "status": APPROX,
        "purpose": "Turns ordinary sounds — a voice, a hum, a bassline — into a "
                   "squelching acid-house line.",
        "sonic": "A sharp, narrow resonant peak through biting distortion, with the "
                 "filter wobbling in time and the handle sweeping the squelch.",
        "chain": [
            {"effect": "EQUALISER", "CUTOFF": 0.3, "Q": 0.9, "GAIN": 0.6},
            {"effect": "DIST", "amount": 12.0, "mix": 0.45, "lowpass-cutoff": 0.7},
            {"effect": "LOWPASS", "cutoff": 0.55},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 0, "param": "CUTOFF", "depth": 0.5},
        "shake": {"row": 1, "param": "amount", "depth": 18.0},
        "lfo": {"row": 2, "param": "cutoff", "depth": 0.3, "shape": "sawtooth",
                "speed": E_NOTE, "phase": 0},
        "trigger": {"row": 3},
        "processing": "Narrow, high-gain EQ peak (the 'resonance') → DIST → LOWPASS "
                      "pulsed by a sawtooth LFO for envelope-like squelch → SAMPLE.",
        "handle_min": "Peak low (0.30): dark, rubbery acid.",
        "handle_mid": "Peak ~0.55: classic mid squelch.",
        "handle_max": "Peak 0.80: screaming, bright acid — loud but not brittle.",
        "curve": "Linear sweep of the peak frequency; feels like a cutoff knob on a "
                 "bass synth.",
        "live": "Twist the handle slowly in and out the way you'd ride a cutoff knob. "
                "Hum one note into the mic for an instant acid line.",
        "shake_text": "A snarl: distortion amount jumps by 18 for an aggressive moment.",
        "sources": "Basslines, hummed notes, synth lines, voices, drum loops.",
        "application": "Acid builds, turning a vocal into a lead line.",
        "limits": "LOWPASS has no resonance; resonance is faked with a high-Q EQ peak, "
                  "so handle sweeps the peak, not the filter. Only one of "
                  "resonance or cutoff can be on the handle; this preset chooses "
                  "the peak position because it's the most 'acid' gesture. High-Q "
                  "peaks can howl with mic feedback — keep the mic away from speakers.",
    },
    {
        "pack": "afterhours-transmission", "side": "orange", "slot": 3,
        "name": "GHOST VOCAL",
        "comment": "octave-down haunted voice. handle = darkness, shake = apparition",
        "status": ACHIEVABLE,
        "purpose": "Haunted, distant, pitched-down vocals for deep and dark house.",
        "sonic": "An octave-down shadow under a thinned, filtered voice, sitting in a "
                 "dark room, with a slightly unsteady pitch.",
        "chain": [
            {"effect": "HIGHPASS", "cutoff": 0.12},
            {"effect": "HARMONY", "pitch": 0.5, "dry-level": 0.35},
            {"effect": "LOWPASS", "cutoff": 0.7},
            {"effect": "REVERB", "time": 0.7, "wet-level": 0.3, "dry-level": 0.85,
             "highpass-cutoff": 0.2},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 2, "param": "cutoff", "depth": -0.55},
        "shake": {"row": 3, "param": "wet-level", "depth": 0.5},
        "lfo": {"row": 1, "param": "pitch", "depth": 0.01, "shape": "random",
                "speed": 1.5, "phase": 0},
        "trigger": {"row": 4},
        "processing": "High-pass → HARMONY one octave down (pitch 0.5), quieter dry → "
                      "LOWPASS (handle, inverted) → dark REVERB → SAMPLE. A tiny "
                      "random LFO on the harmony pitch makes it waver.",
        "handle_min": "Low-pass 0.70: present, eerie octave double.",
        "handle_mid": "~0.43: distant, behind-a-wall voice.",
        "handle_max": "0.15: a buried, muffled ghost.",
        "curve": "Linear, inverted — pushing in makes it darker.",
        "live": "Speak a line with the handle out, then push in so it sinks away.",
        "shake_text": "An apparition: the reverb floods for a moment and the voice dissolves.",
        "sources": "Spoken word, sung vocals, whispers, vocal samples.",
        "application": "Deep-house intros, dark vocal hooks, spoken-word interludes.",
        "limits": "HARMONY is once-per-chain and its pitch quality is 'not hi-fi' by "
                  "design — embrace the artefacts. If the random pitch wobble is too "
                  "seasick, set the LFO depth to 0.",
    },
    {
        "pack": "afterhours-transmission", "side": "orange", "slot": 4,
        "name": "RAVE COLLAPSE",
        "comment": "gated distortion that drains the floor. handle = collapse, shake = blast",
        "status": APPROX,
        "purpose": "The breakdown/drop destroyer: gated distortion that drains the low "
                   "end out of the mix as the handle goes in.",
        "sonic": "Gritty 8th-note gating over distortion; pushing the handle thins "
                 "everything to a shredded, bass-less rattle — then let go for the drop.",
        "chain": [
            {"effect": "DIST", "amount": 14.0, "mix": 0.4, "lowpass-cutoff": 0.6},
            {"effect": "HIGHPASS", "cutoff": 0.0},
            {"effect": "DELAY", "time": 0.05, "wet-level": 0.0, "dry-level": 1.0,
             "echo": 0.0},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 1, "param": "cutoff", "depth": 0.6},
        "shake": {"row": 0, "param": "amount", "depth": 20.0},
        "lfo": {"row": 2, "param": "dry-level", "depth": 0.8, "shape": "square",
                "speed": E_NOTE, "phase": 0},
        "trigger": {"row": 3},
        "processing": "DIST → HIGH-PASS on the handle (the 'collapse') → DELAY as a "
                      "volume stage, gated by a square LFO → SAMPLE.",
        "handle_min": "High-pass off: full-range gated grit.",
        "handle_mid": "High-pass 0.30: bass gone, mids rattling.",
        "handle_max": "High-pass 0.60: a thin, shredded skeleton — maximum tension.",
        "curve": "Linear. Capped at 0.6 so the top stays audible rather than vanishing.",
        "live": "Engage in the last 4 bars of a breakdown, push in steadily, then hit "
                "the orange button back to clean on the one.",
        "shake_text": "A blast: distortion amount jumps by 20 for a burst of noise.",
        "sources": "Full mixes, drum loops, synth stabs, crowd noise.",
        "application": "Drops, breakdowns, chaotic transitions.",
        "limits": "The gate is a free-running LFO. With DIST up to 34 during a shake "
                  "it gets loud — set the output pot conservatively.",
    },
    {
        "pack": "afterhours-transmission", "side": "green", "slot": 1,
        "name": "MIDNIGHT DUB",
        "comment": "dark dub delay, repeats darken. handle = feedback, shake = dub throw",
        "status": ACHIEVABLE,
        "purpose": "A deep, dark dub-techno echo: every repeat gets murkier, like "
                   "tape in a basement.",
        "sonic": "Long, dark echoes that slowly drift in tone, rolling off highs with "
                 "every pass.",
        "chain": [
            {"effect": "DELAY", "time": 0.55, "echo": 0.4, "wet-level": 0.45,
             "dry-level": 1.0, "cross-feed": 0.3, "lowpass-cutoff": 0.3,
             "highpass-cutoff": 0.2},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 0, "param": "echo", "depth": 0.38},
        "shake": {"row": 0, "param": "wet-level", "depth": 0.55},
        "lfo": {"row": 0, "param": "lowpass-cutoff", "depth": 0.1, "shape": "sine",
                "speed": 0.25, "phase": 0},
        "trigger": {"row": 1},
        "processing": "One DELAY with a dark low-pass in the feedback path, slowly "
                      "moved by a sine LFO → SAMPLE.",
        "handle_min": "Feedback 0.40: a few dark repeats.",
        "handle_mid": "Feedback ~0.59: long dub trails.",
        "handle_max": "Feedback 0.78: near-endless, but still decaying.",
        "curve": "Linear, capped below self-oscillation.",
        "live": "The dub move: throw a chord stab or a word, push the handle, let it "
                "ring into the next phrase, pull back.",
        "shake_text": "A dub throw: wet level leaps up so one hit flies into the echo.",
        "sources": "Chord stabs, rimshots, vocals, spoken word, percussion.",
        "application": "Dub techno and deep house grooves, transitions.",
        "limits": "One handle: feedback is on it; darkness is fixed (and LFO-drifted). "
                  "Delay time is free, not synced.",
    },
    {
        "pack": "afterhours-transmission", "side": "green", "slot": 2,
        "name": "CONCRETE ROOM",
        "comment": "short dense dark warehouse room. handle = room size, shake = metal clank",
        "status": ACHIEVABLE,
        "purpose": "Puts any sound inside a bare concrete warehouse: short, dense, "
                   "boxy reflections.",
        "sonic": "Tight, dark early reflections with a hard low-mid boxiness — not a "
                 "pretty hall, a bunker.",
        "chain": [
            {"effect": "EQUALISER", "CUTOFF": 0.4, "Q": 0.6, "GAIN": 0.25},
            {"effect": "RING", "frequency": 55.0, "mix": 0.0},
            {"effect": "REVERB", "time": 0.3, "wet-level": 0.45, "dry-level": 0.9,
             "highpass-cutoff": 0.15},
            {"effect": "LOWPASS", "cutoff": 0.55},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 2, "param": "time", "depth": 0.4},
        "shake": {"row": 1, "param": "mix", "depth": 0.35},
        "lfo": None,
        "trigger": {"row": 4},
        "processing": "Boxy low-mid EQ resonance → RING modulator parked at mix 0 → "
                      "short REVERB (handle sets size) → dark LOWPASS → SAMPLE.",
        "handle_min": "Reverb time 0.30: small concrete box.",
        "handle_mid": "~0.50: a stairwell.",
        "handle_max": "0.70: the empty warehouse floor.",
        "curve": "Linear. Kept short at max so it never becomes a hall.",
        "live": "Set the room for the track, push in for a breakdown to widen the "
                "space.",
        "shake_text": "A metal clank: the ring modulator briefly bleeds in, adding a "
                 "clanging industrial edge.",
        "sources": "Claps, snares, percussion loops, spoken word, vocals.",
        "application": "Industrial textures, tightening dry drum loops.",
        "limits": "Reverb time scale is undocumented; 0.3–0.7 is a starting range.",
    },
    {
        "pack": "afterhours-transmission", "side": "green", "slot": 3,
        "name": "HYPNOTIC LOOP",
        "comment": "evolving 16th echoes that spin. handle = repetition, shake = spin",
        "status": ACHIEVABLE,
        "purpose": "Turns a single word or hit into an evolving repeating pattern — "
                   "minimal house hypnosis.",
        "sonic": "Tight, stuttering 16th-ish repeats whose timing drifts very slightly, "
                 "so the pattern slowly mutates.",
        "chain": [
            {"effect": "HIGHPASS", "cutoff": 0.1},
            {"effect": "DELAY", "time": 0.27, "echo": 0.5, "wet-level": 0.5,
             "dry-level": 1.0, "cross-feed": 0.6, "lowpass-cutoff": 0.5,
             "highpass-cutoff": 0.3},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 1, "param": "echo", "depth": 0.32},
        "shake": {"row": 1, "param": "cross-feed", "depth": 0.4},
        "lfo": {"row": 1, "param": "time", "depth": 0.02, "shape": "sine",
                "speed": 0.13, "phase": 0},
        "trigger": {"row": 2},
        "processing": "High-pass → short, high-feedback stereo DELAY whose time drifts "
                      "under a very slow sine LFO → SAMPLE.",
        "handle_min": "Feedback 0.50: a short pattern.",
        "handle_mid": "~0.66: a looping figure lasting several bars.",
        "handle_max": "0.82: a near-loop that keeps evolving, still decaying.",
        "curve": "Linear, capped short of runaway.",
        "live": "Say one syllable or hit one rim, push in, and play over the pattern "
                "it creates.",
        "shake_text": "A spin: cross-feed rises so the echoes whirl across the stereo field.",
        "sources": "Single words, rimshots, percussion, blips, vocal chops.",
        "application": "Minimal grooves, hypnotic intros, layering over drum loops.",
        "limits": "The LFO on delay time causes subtle pitch drift on repeats — that is "
                  "intended; set depth 0 for a strict loop.",
    },
    {
        "pack": "afterhours-transmission", "side": "green", "slot": 4,
        "name": "BLACKOUT",
        "comment": "massive dark feedback wash. handle = immersion, shake = surge",
        "status": ACHIEVABLE,
        "purpose": "The lights go out: a huge, dark atmospheric wash for breakdowns "
                   "and endings.",
        "sonic": "Dark echoes feeding a giant reverb, everything above the mids "
                 "smothered, the source dissolving into black.",
        "chain": [
            {"effect": "DELAY", "time": 0.7, "echo": 0.5, "wet-level": 0.3,
             "dry-level": 1.0, "lowpass-cutoff": 0.25, "highpass-cutoff": 0.2,
             "cross-feed": 0.5},
            {"effect": "REVERB", "time": 0.95, "wet-level": 0.35, "dry-level": 0.8,
             "highpass-cutoff": 0.25},
            {"effect": "LOWPASS", "cutoff": 0.6},
            {"effect": "SAMPLE"},
        ],
        "handle": {"row": 1, "param": "wet-level", "depth": 0.5},
        "shake": {"row": 0, "param": "echo", "depth": 0.3},
        "lfo": None,
        "trigger": {"row": 3},
        "processing": "Dark DELAY → longest REVERB in the collection (handle) → "
                      "LOWPASS → SAMPLE.",
        "handle_min": "Reverb wet 0.35: deep, dark atmosphere.",
        "handle_mid": "~0.60: the source starts sinking.",
        "handle_max": "0.85: total blackout wash.",
        "curve": "Linear. Dry level is held at 0.8 so the source never fully disappears.",
        "live": "Push in through a breakdown; switch back to clean on the drop for "
                "maximum contrast.",
        "shake_text": "A surge: echo feedback swells, pushing more dark repeats into "
                 "the wash.",
        "sources": "Pads, drones, vocals, full mixes, ambient textures.",
        "application": "Breakdowns, set endings, ambient interludes.",
        "limits": "Shake raises feedback to 0.8 temporarily — safe, but long. Uses both "
                  "the DELAY and REVERB once-per-chain allowances.",
    },
]

# ---------------------------------------------------------------------------
# Samples (white button = select, grey button = play)
# Synthesized by tools/generate_samples.py. Shared by both sides of a pack.
# ---------------------------------------------------------------------------

SAMPLES = {
    "house-of-motion": [
        {"pos": 0, "name": "motion-groove-loop", "playmode": "startstop",
         "desc": "2-bar 124 BPM four-on-the-floor loop: kick, offbeat open hat, clap."},
        {"pos": 1, "name": "disco-stab", "playmode": "oneshot",
         "desc": "Bright minor-7 chord stab with a filter blip."},
        {"pos": 2, "name": "dancefloor-riser", "playmode": "hold",
         "desc": "Rising filtered noise sweep; hold for as long as you need."},
        {"pos": 3, "name": "clap-roll", "playmode": "oneshot",
         "desc": "Four-hit accelerating clap roll for fills."},
    ],
    "afterhours-transmission": [
        {"pos": 0, "name": "warehouse-loop", "playmode": "startstop",
         "desc": "2-bar 122 BPM dark loop: deep kick, rumble tail, metallic tick."},
        {"pos": 1, "name": "metal-hit", "playmode": "oneshot",
         "desc": "Inharmonic industrial metal strike."},
        {"pos": 2, "name": "sub-drop", "playmode": "oneshot",
         "desc": "Falling sine sub drop for drops and transitions."},
        {"pos": 3, "name": "blackout-drone", "playmode": "hold",
         "desc": "Dark, slowly beating low drone; hold to sustain."},
    ],
}
