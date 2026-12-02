"""
EP-2350 HOUSE MUSIC FX COLLECTION — single source of truth.

Two packs, four presets each. tools/build.py turns this file into the
config.json that goes on the "fx-mic disk", the per-FX reference JSONs, the
pack zips and the generated FX reference document.

Hardware facts this file is built around (teenage.engineering/guides/ep-2350):
  * The ORANGE button steps through "no effect" + 4 preset slots (pos 0-3).
    "No effect" is the hardware's own clean position. No config can touch it.
  * One "handle", one "shake", one "lfo" block per preset.
  * DELAY, REVERB, HARMONY and SSB may appear once per chain.
  * There is no gate, compressor, sidechain, chorus, resonance control or tempo
    sync. Where a concept needs one, the preset builds the closest achievable
    version from the real effects and says so in `status` and `limits`.

Conventions shared with the rest of the Nola Drift FX-MIC hub:
  * SAMPLE is row 0 of every chain and `trigger` points at it, so the four
    samples always run through the active effect.
  * Modulation is checked worst-case: LFOs are treated as bipolar (base ± depth)
    and where handle, shake and LFO touch the same parameter their depths are
    summed. Every reachable value stays inside its documented range.
  * Delay `time` is read as seconds. Tempo-related values assume 124 BPM.
  * LFO `speed` has no documented range; it's treated as cycles per second.
"""

BPM = 124
BEAT = round(60 / BPM, 3)            # 0.484 s quarter note
Q_HZ = round(BPM / 60, 2)            # 2.07  quarter notes per second
E_HZ = round(BPM / 60 * 2, 2)        # 4.13  8th notes per second

ACHIEVABLE = "Achievable"
APPROX = "Achievable approximation"

PACKS = {
    "house-of-motion": {
        "title": "HOUSE OF MOTION",
        "folder": "House-of-Motion",
        "slug": "house-of-motion",
        "zip": "HOUSE_OF_MOTION",
        "tagline": "FEEL THE GROOVE.",
        "genre": "House Music / Classic House / Disco House / Funky House",
        "identity": "Warm, funky, bright, rhythmic, danceable.",
        "description": "A celebration of house music. Inspired by Chicago house, classic 90s "
                       "house, disco house, soulful vocals, funky basslines, and energetic "
                       "dance-floor performances. Designed for warmth, movement, rhythm, "
                       "and exciting transitions.",
        "role": "the dance floor",
    },
    "afterhours-transmission": {
        "title": "AFTERHOURS TRANSMISSION",
        "folder": "Afterhours-Transmission",
        "slug": "afterhours-transmission",
        "zip": "AFTERHOURS_TRANSMISSION",
        "tagline": "LOSE THE CLOCK.",
        "genre": "House Music / Deep House / Tech House / Underground",
        "identity": "Dark, deep, hypnotic, industrial, spacious, experimental.",
        "description": "A darker approach to house music. Inspired by underground "
                       "warehouses, deep house, minimal electronic music, industrial "
                       "textures, and hypnotic late-night performances. Designed for dark "
                       "atmospheres, heavy textures, and dramatic transitions.",
        "role": "the underground afterparty",
    },
}

PRESETS = [
    # ======================= HOUSE OF MOTION ================================
    {
        "pack": "house-of-motion", "slot": 1, "name": "CLUB PUMP",
        "comment": "Quarter-note sidechain-style pump through a warm filter. "
                   "Handle opens the filter, shake lands a heavier kick.",
        "status": APPROX,
        "purpose": "Makes sustained material breathe with the quarter-note pulse of a "
                   "sidechained house record.",
        "sonic": "A warm, rounded duck-and-swell on every beat with a little low-end "
                 "lift. With the handle out it's the club through the next-room wall; "
                 "pushed in, the pump bursts into full brightness.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "EQUALISER", "CUTOFF": 0.12, "Q": 0.3, "GAIN": 0.2},
            {"effect": "LOWPASS", "cutoff": 0.3},
            {"effect": "DELAY", "time": 0.02, "echo": 0.0, "wet-level": 0.0,
             "dry-level": 0.7},
        ],
        "handle": {"row": 2, "param": "cutoff", "depth": 0.7},
        "shake": {"row": 1, "param": "GAIN", "depth": 0.4},
        "lfo": {"row": 3, "param": "dry-level", "depth": 0.3, "shape": "sawtooth",
                "speed": Q_HZ, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → low EQ lift → LOWPASS on the handle → DELAY with wet at 0, "
                      "used purely as a volume stage → a sawtooth LFO on that dry level "
                      "ramps the volume once per beat.",
        "handle_text": "Opens the filter from muffled to full brightness — the "
                       "breakdown-to-drop move.",
        "handle_min": "Cutoff 0.30: muffled, warm pump, the 'outside the club' sound.",
        "handle_mid": "Cutoff 0.65: vocals and stabs clear, still soft on top.",
        "handle_max": "Cutoff 1.0: full-brightness pumping, the drop.",
        "curve": "Linear handle mapping; cutoff responds roughly logarithmically, so most "
                 "of the change happens in the first half of the travel.",
        "shake_text": "A heavier kick on the sidechain: the low boost jumps for a moment, "
                      "a thump accent on the one.",
        "lfo_text": "The pump itself: a sawtooth on the volume stage, once per beat at "
                    "~124 BPM.",
        "live": "Hold it low through a breakdown, push in on the downbeat of the drop. The "
                "pump keeps running whatever the handle does, so the groove never stops.",
        "sources": "Sustained vocals, spoken word, and pad, organ, Rhodes or loop samples.",
        "application": "Breakdown-to-drop builds; turning a static pad or a held vocal into "
                       "a pumping one.",
        "limits": "No compressor or sidechain exists: the pump is an LFO on a volume "
                  "stage, free-running rather than locked to your tempo. It's tuned to "
                  "~124 BPM; nudge `speed` for other tempos. The volume stage rests at "
                  "0.7 so the pump stays in range under either LFO reading, so this preset "
                  "is a little quieter than clean. The handle can't control pump depth "
                  "(only LFO speed is a documented handle target), so it controls "
                  "brightness instead.",
    },
    {
        "pack": "house-of-motion", "slot": 2, "name": "DISCO FEVER",
        "comment": "Warm saturation and a swimming disco presence peak. "
                   "Handle sweeps the filter, shake throws a wah accent.",
        "status": ACHIEVABLE,
        "purpose": "Turns plain material into a bright, saturated, moving disco sample: "
                   "the filtered-loop sound of disco and French house.",
        "sonic": "Gentle tape-like warmth with a presence peak that slowly swims up and "
                 "down, like an auto-wah on a disco guitar, behind a smooth filter.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "DIST", "amount": 4.0, "mix": 0.3, "lowpass-cutoff": 0.8,
             "highpass-cutoff": 0.05},
            {"effect": "EQUALISER", "CUTOFF": 0.6, "Q": 0.45, "GAIN": 0.35},
            {"effect": "LOWPASS", "cutoff": 0.35},
        ],
        "handle": {"row": 3, "param": "cutoff", "depth": 0.65},
        "shake": {"row": 2, "param": "CUTOFF", "depth": 0.25},
        "lfo": {"row": 2, "param": "CUTOFF", "depth": 0.15, "shape": "sine",
                "speed": 0.5, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → light DIST (warmth, top rolled off) → peaking EQ whose "
                      "centre swims under a slow sine LFO → LOWPASS on the handle.",
        "handle_text": "The filter-house sweep, from a dark filtered loop to full sparkle.",
        "handle_min": "Cutoff 0.35: a dark, filtered disco loop.",
        "handle_mid": "Cutoff 0.68: the classic half-open filter-house tone.",
        "handle_max": "Cutoff 1.0: bright, sparkling, full disco.",
        "curve": "Linear mapping, log-feeling cutoff. Smooth enough for slow 8-bar sweeps.",
        "shake_text": "Throws the presence peak upward for a moment: a quick 'wah' "
                      "accent.",
        "lfo_text": "Swims the presence peak up and down every two seconds, so the tone "
                    "moves even when the handle is still.",
        "live": "Ride the handle slowly over 8 or 16 bars. Shake on a guitar or vocal "
                "accent.",
        "sources": "Vocal hooks, and disco, funk guitar, Rhodes, string-stab or bassline samples.",
        "application": "Filter-house sweeps; making a dull sample sound like a record.",
        "limits": "LOWPASS has no resonance control; the EQ peak supplies the bite. The "
                  "shake is sized so peak + LFO + shake never passes 1.0. There's no "
                  "output limiter, so DIST mix stays low.",
    },
    {
        "pack": "house-of-motion", "slot": 3, "name": "VOCAL CHOPPER",
        "comment": "8th-note square-wave vocal chops with ghost echoes in the gaps. "
                   "Handle hardens the chop, shake stutters.",
        "status": APPROX,
        "purpose": "Makes sustained vocals and pads percussive: the chopped-diva sound of "
                   "90s vocal house.",
        "sonic": "The voice cuts on and off in 8th notes; a short 16th-note echo fills the "
                 "gaps with ghost syllables until you push the handle.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.08},
            {"effect": "DELAY", "time": round(BEAT / 4, 3), "echo": 0.2,
             "wet-level": 0.5, "dry-level": 0.5, "lowpass-cutoff": 0.7,
             "highpass-cutoff": 0.2, "cross-feed": 0.3, "balance": 0.5},
        ],
        "handle": {"row": 2, "param": "wet-level", "depth": -0.5},
        "shake": {"row": 2, "param": "echo", "depth": 0.5},
        "lfo": {"row": 2, "param": "dry-level", "depth": 0.5, "shape": "square",
                "speed": E_HZ, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS (clears handling rumble) → DELAY whose dry level "
                      "is switched by a square LFO at 8th notes while its short wet echo "
                      "fills the gaps.",
        "handle_text": "Hardens the chop: pushing in removes the ghost echoes until only "
                       "dry, percussive chops remain.",
        "handle_min": "Echo wet 0.5: soft chop, gaps filled with ghost repeats.",
        "handle_mid": "Wet 0.25: clearly chopped with a faint tail.",
        "handle_max": "Wet 0: hard, dry, percussive chop.",
        "curve": "Linear, inverted (pushing in removes echo). Never harsh at max: it's "
                 "only dry chops.",
        "shake_text": "A stutter fill: echo feedback jumps to 0.7, so the last chop "
                      "repeats several times and fades.",
        "lfo_text": "The chopper: a square wave switching the dry voice on and off in 8th "
                    "notes.",
        "live": "Sing or play a long note and push the handle to tighten the chop. Shake "
                "at the end of a phrase for a stutter fill.",
        "sources": "Sung lines, spoken word, and vocal, organ, pad or synth-chord samples.",
        "application": "Vocal hooks, call-and-response, turning pads into rhythm.",
        "limits": "No gate exists: the chop is a square LFO on DELAY dry level, "
                  "free-running and not tempo-synced. If the LFO turns out to be "
                  "unipolar on hardware, the chop is shallower (0.5 → 1.0 rather than "
                  "0 → 1). Square edges may click on very loud material.",
    },
    {
        "pack": "house-of-motion", "slot": 4, "name": "HANDS UP",
        "comment": "Big quarter-note echo into a bright hall for vocal throws. "
                   "Handle floods the space, shake throws the echo.",
        "status": ACHIEVABLE,
        "purpose": "The 'everybody put your hands up' moment: big, bright, dramatic space "
                   "for vocal throws, breakdowns and transitions.",
        "sonic": "A bright hall fed by a quarter-note echo that drifts across the stereo "
                 "field. Low end stays out of the tails so the kick stays tight.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.04},
            {"effect": "DELAY", "time": BEAT, "echo": 0.4, "wet-level": 0.3,
             "dry-level": 1.0, "cross-feed": 0.3, "lowpass-cutoff": 0.8,
             "highpass-cutoff": 0.3, "balance": 0.5},
            {"effect": "REVERB", "time": 0.85, "wet-level": 0.25, "dry-level": 1.0,
             "highpass-cutoff": 0.3},
        ],
        "handle": {"row": 3, "param": "wet-level", "depth": 0.5},
        "shake": {"row": 2, "param": "wet-level", "depth": 0.6},
        "lfo": {"row": 2, "param": "balance", "depth": 0.3, "shape": "sine",
                "speed": 0.2, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS → stereo DELAY at one beat → long REVERB on the "
                      "handle. Both wet paths are high-passed to protect the low end.",
        "handle_text": "Floods the hall, from big-but-tasteful to a full wash.",
        "handle_min": "Reverb wet 0.25: big but tasteful.",
        "handle_mid": "Wet 0.50: dramatic stadium space.",
        "handle_max": "Wet 0.75: the voice floats over the track.",
        "curve": "Linear. Dry stays at 1.0 so the source never vanishes.",
        "shake_text": "An echo throw: the delay jumps to 0.9 wet, so one shouted word "
                      "flies out across the room.",
        "lfo_text": "Slowly drifts the echoes left and right.",
        "live": "Shout a word, shake on it, push the handle and let the space carry the "
                "breakdown.",
        "sources": "Vocals, MC shouts, real hand claps, spoken word, and piano or crowd samples.",
        "application": "Breakdowns, vocal throws, end-of-set moments.",
        "limits": "Delay time is fixed at one beat at 124 BPM. Uses both the DELAY and "
                  "REVERB once-per-chain allowances.",
    },

    # =================== AFTERHOURS TRANSMISSION ============================
    {
        "pack": "afterhours-transmission", "slot": 1, "name": "SUB PRESSURE",
        "comment": "Deep low-end weight with dark, controlled saturation. "
                   "Handle adds drive, shake swells the sub.",
        "status": ACHIEVABLE,
        "purpose": "Adds weight and chest pressure to bass-heavy material without "
                   "turning it into fizz.",
        "sonic": "A deep low-end lift and dark, rounded saturation. The top is trimmed so "
                 "it feels heavy rather than harsh.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "EQUALISER", "CUTOFF": 0.08, "Q": 0.25, "GAIN": 0.4},
            {"effect": "DIST", "amount": 6.0, "mix": 0.2, "lowpass-cutoff": 0.35,
             "highpass-cutoff": 0.0},
            {"effect": "LOWPASS", "cutoff": 0.7},
        ],
        "handle": {"row": 2, "param": "mix", "depth": 0.45},
        "shake": {"row": 1, "param": "GAIN", "depth": 0.3},
        "lfo": None,
        "trigger": {"row": 0},
        "processing": "SAMPLE → low EQ boost → dark DIST with its own low-pass so mostly "
                      "the lows saturate (handle) → LOWPASS to remove fizz.",
        "handle_text": "Adds saturated pressure, from heavier-but-clean to thick and "
                       "pushing.",
        "handle_min": "Drive mix 0.20: heavier, still clean.",
        "handle_mid": "Mix 0.43: thick, warm, pushing.",
        "handle_max": "Mix 0.65: saturated pressure, still rounded.",
        "curve": "Linear, capped at 0.65 to keep headroom.",
        "shake_text": "A pressure wave: the sub boost swells for a moment.",
        "lfo_text": "None. The pressure only moves when you move it.",
        "live": "Push on the drop to make the bass physically bigger; pull back for "
                "breakdowns.",
        "sources": "Low voices, spoken word, and bassline, kick or drone samples.",
        "application": "Making a thin loop club-heavy; low-voice spoken word.",
        "limits": "No limiter or compressor exists. Set the volume knob under the lid with "
                  "the handle fully pushed; everything below that is safe.",
    },
    {
        "pack": "afterhours-transmission", "slot": 2, "name": "ACID CIRCUIT",
        "comment": "Squelching resonant acid peak through biting drive. "
                   "Handle sweeps the resonance, shake snarls.",
        "status": APPROX,
        "purpose": "Turns ordinary sounds (a voice, a hum, a bassline) into a squelching "
                   "acid line.",
        "sonic": "A sharp, narrow resonant peak through biting distortion, with a filter "
                 "pulsing in 8th notes and the handle sweeping the squelch.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.04},
            {"effect": "EQUALISER", "CUTOFF": 0.3, "Q": 0.9, "GAIN": 0.6},
            {"effect": "DIST", "amount": 12.0, "mix": 0.45, "lowpass-cutoff": 0.7},
            {"effect": "LOWPASS", "cutoff": 0.55},
        ],
        "handle": {"row": 2, "param": "CUTOFF", "depth": 0.5},
        "shake": {"row": 3, "param": "amount", "depth": 18.0},
        "lfo": {"row": 4, "param": "cutoff", "depth": 0.3, "shape": "sawtooth",
                "speed": E_HZ, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS → narrow high-gain EQ peak (the resonance, "
                      "handle) → DIST → LOWPASS pulsed by a sawtooth LFO for an "
                      "envelope-like squelch.",
        "handle_text": "Sweeps the resonant peak like the cutoff knob on a bass synth.",
        "handle_min": "Peak 0.30: dark, rubbery acid.",
        "handle_mid": "Peak 0.55: classic mid squelch.",
        "handle_max": "Peak 0.80: screaming, bright acid. Loud, not brittle.",
        "curve": "Linear sweep of the peak frequency.",
        "shake_text": "A snarl: distortion amount jumps from 12 to 30 for an aggressive "
                      "moment.",
        "lfo_text": "Pulses the low-pass in 8th notes with a sawtooth, like a filter "
                    "envelope retriggering.",
        "live": "Twist the handle slowly in and out. Hum one note into the mic for an "
                "instant acid line.",
        "sources": "Hummed notes, voices, and bassline, synth or drum-loop samples.",
        "application": "Acid builds; turning a vocal into a lead line.",
        "limits": "LOWPASS has no resonance; resonance is a high-Q EQ peak, so the handle "
                  "sweeps the peak rather than a filter. Only one of resonance or cutoff "
                  "can be on the handle; this preset picks the peak, the most 'acid' "
                  "gesture. A high-Q peak can howl with speaker feedback: keep the mic "
                  "away from monitors.",
    },
    {
        "pack": "afterhours-transmission", "slot": 3, "name": "MIDNIGHT DUB",
        "comment": "Deep, dark dotted-8th dub delay; every repeat gets murkier. "
                   "Handle raises feedback, shake throws.",
        "status": ACHIEVABLE,
        "purpose": "A deep, dark dub echo: hypnotic repeats that get murkier with every "
                   "pass, like tape in a basement.",
        "sonic": "Dotted-8th echoes that bounce across the stereo field, rolling off highs "
                 "on each repeat, with a faint dark room behind them.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.06},
            {"effect": "DELAY", "time": round(BEAT * 0.75, 3), "echo": 0.4,
             "wet-level": 0.45, "dry-level": 1.0, "cross-feed": 0.3,
             "lowpass-cutoff": 0.3, "highpass-cutoff": 0.2, "balance": 0.5},
            {"effect": "REVERB", "time": 0.6, "wet-level": 0.15, "dry-level": 1.0,
             "highpass-cutoff": 0.3},
        ],
        "handle": {"row": 2, "param": "echo", "depth": 0.38},
        "shake": {"row": 2, "param": "wet-level", "depth": 0.5},
        "lfo": {"row": 2, "param": "lowpass-cutoff", "depth": 0.1, "shape": "sine",
                "speed": 0.25, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS → dotted-8th DELAY with a dark low-pass on the "
                      "repeats (slowly moved by a sine LFO) → small dark REVERB.",
        "handle_text": "Raises the feedback from a few repeats to near-endless dub trails.",
        "handle_min": "Feedback 0.40: a few dark repeats.",
        "handle_mid": "Feedback 0.59: long dub trails.",
        "handle_max": "Feedback 0.78: near-endless, still decaying.",
        "curve": "Linear, capped well below self-oscillation.",
        "shake_text": "A dub throw: the echo leaps to 0.95 wet so one hit flies into the "
                      "delay.",
        "lfo_text": "Slowly opens and closes the tone of the repeats, like a tape echo "
                    "drifting.",
        "live": "Throw a chord stab or a word with shake, push the handle, let it ring into "
                "the next phrase, pull back.",
        "sources": "Vocals, spoken word, percussion near the mic, and chord-stab or rimshot samples.",
        "application": "Dub-techno and deep-house grooves, transitions.",
        "limits": "One handle: feedback is on it; darkness is fixed and LFO-drifted. Delay "
                  "time is a dotted 8th at 124 BPM, not synced.",
    },
    {
        "pack": "afterhours-transmission", "slot": 4, "name": "BLACKOUT",
        "comment": "Massive dark wash: gritty echoes into the longest reverb. "
                   "Handle drowns the source, shake surges feedback.",
        "status": ACHIEVABLE,
        "purpose": "The lights go out: a huge, dark atmospheric wash for breakdowns and "
                   "endings.",
        "sonic": "Slightly gritty, dark dotted-quarter echoes feeding a giant reverb, the "
                 "top end smothered and flickering, the source dissolving into black.",
        "chain": [
            {"effect": "SAMPLE"},
            {"effect": "HIGHPASS", "cutoff": 0.05},
            {"effect": "DIST", "amount": 3.0, "mix": 0.15, "lowpass-cutoff": 0.4,
             "highpass-cutoff": 0.0},
            {"effect": "DELAY", "time": round(BEAT * 1.5, 3), "echo": 0.5,
             "wet-level": 0.3, "dry-level": 1.0, "cross-feed": 0.5,
             "lowpass-cutoff": 0.25, "highpass-cutoff": 0.2, "balance": 0.5},
            {"effect": "REVERB", "time": 0.95, "wet-level": 0.35, "dry-level": 0.8,
             "highpass-cutoff": 0.25},
            {"effect": "LOWPASS", "cutoff": 0.6},
        ],
        "handle": {"row": 4, "param": "wet-level", "depth": 0.5},
        "shake": {"row": 3, "param": "echo", "depth": 0.3},
        "lfo": {"row": 5, "param": "cutoff", "depth": 0.1, "shape": "random",
                "speed": 0.3, "phase": 0},
        "trigger": {"row": 0},
        "processing": "SAMPLE → HIGHPASS → light dark DIST → dotted-quarter DELAY → the "
                      "longest REVERB in the collection (handle) → LOWPASS with a slow "
                      "random flicker.",
        "handle_text": "Drowns the source in the wash, from deep atmosphere to total "
                       "blackout.",
        "handle_min": "Reverb wet 0.35: deep, dark atmosphere.",
        "handle_mid": "Wet 0.60: the source starts sinking.",
        "handle_max": "Wet 0.85: total blackout wash.",
        "curve": "Linear. Reverb dry is held at 0.8 so the source never fully disappears.",
        "shake_text": "A surge: echo feedback swells to 0.8, pushing a wave of dark "
                      "repeats into the wash.",
        "lfo_text": "A slow, random flicker on the final low-pass, like failing lights.",
        "live": "Push in through a breakdown; click back to clean on the drop for maximum "
                "contrast.",
        "sources": "Vocals, spoken word, and pad, drone or ambient-texture samples.",
        "application": "Breakdowns, set endings, ambient interludes.",
        "limits": "Uses both the DELAY and REVERB once-per-chain allowances. Very long "
                  "tails: leave room before switching back to clean.",
    },
]

# ---------------------------------------------------------------------------
# Samples (white button = select, grey button = play)
# Synthesized from scratch by tools/generate_samples.py.
# ---------------------------------------------------------------------------

SAMPLES = {
    "house-of-motion": [
        {"pos": 0, "name": "motion-groove-loop", "label": "groove loop",
         "playmode": "startstop",
         "desc": "2-bar 124 BPM four-on-the-floor loop: kick, offbeat open hat, "
                 "shuffled ticks and a clap on 2 and 4. Seamless."},
        {"pos": 1, "name": "disco-stab", "label": "disco stab", "playmode": "oneshot",
         "desc": "Bright A minor 7 chord stab of detuned saws with a filter blip."},
        {"pos": 2, "name": "dancefloor-riser", "label": "dancefloor riser",
         "playmode": "hold",
         "desc": "4-second filtered noise and tone sweep rising from 300 Hz to 12 kHz."},
        {"pos": 3, "name": "clap-roll", "label": "clap roll", "playmode": "oneshot",
         "desc": "Five accelerating, brightening claps for fills."},
    ],
    "afterhours-transmission": [
        {"pos": 0, "name": "warehouse-loop", "label": "warehouse loop",
         "playmode": "startstop",
         "desc": "2-bar 122 BPM dark loop: deep kick, off-beat rumble, metallic ticks. "
                 "Seamless."},
        {"pos": 1, "name": "metal-hit", "label": "metal hit", "playmode": "oneshot",
         "desc": "Inharmonic industrial metal strike with a noise transient."},
        {"pos": 2, "name": "sub-drop", "label": "sub drop", "playmode": "oneshot",
         "desc": "Saturated sine falling from 120 Hz to 30 Hz."},
        {"pos": 3, "name": "blackout-drone", "label": "blackout drone",
         "playmode": "hold",
         "desc": "Dark, slowly beating 55 Hz drone with filtered air. Hold to sustain."},
    ],
}
