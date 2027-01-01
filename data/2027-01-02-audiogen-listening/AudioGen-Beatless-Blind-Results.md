# AudioGen Sound beatless style study

## Blind scores

| Style | Clip scores | Mean / 10 |
|---|---|---:|
| Spectral chamber | 01: 8, 06: 7 | 7.5 |
| Granular electroacoustic ambient | 03: 3, 04: 6 | 4.5 |
| Analog ambient drone | 02: 2, 05: 5 | 3.5 |

The listener supplied 8, 2, 3, 6, 5, 7 in order for 01–06. The scoring criterion was not specified.

## Protocol

Three original beatless briefs were generated using OpenAI Sound generate_audio, 30 seconds each, seeds 73941 and 73942, default sampling. The full prompt was supplied in caption.description. All briefs requested no percussion, steady pulse, ostinato or speech. No external audio or video was used.

Clips were shuffled with a system random generator. Stereo was preserved. Each take received one gain toward −20 dBFS whole-file RMS, capped at −2 dBFS sample peak. MP3s used LAME VBR quality 2. The reel has 2 seconds of silence between clips. The key was withheld until scoring.

## Signal measurements

Measurements use the original stereo PCM. Welch PSD uses 16,384-sample segments averaged across channels. Quarter RMS refers to consecutive 7.5-second windows. These measurements do not establish that a clip is perceptually beatless or explain the scores.

| Clip | Seed | RMS dBFS | Centroid Hz | Quarter RMS dBFS |
|---|---:|---:|---:|---|
| 01 | 73942 | -28.68 | 400.5 | -33.62, -32.42, -23.58, -45.22 |
| 02 | 73942 | -17.75 | 193.0 | -16.00, -19.05, -17.56, -19.18 |
| 03 | 73941 | -42.13 | 1267.3 | -49.25, -41.51, -39.55, -42.88 |
| 04 | 73942 | -37.74 | 751.8 | -47.47, -40.23, -32.60, -49.57 |
| 05 | 73941 | -21.85 | 180.6 | -19.97, -21.46, -22.48, -24.87 |
| 06 | 73941 | -33.42 | 328.3 | -38.68, -28.69, -35.00, -47.74 |

## Interpretation

The chamber brief scored highest on both seeds in this listening pass. Each style has only two takes and one listener. The styles differ in instrumentation, timbre and spatial descriptions, so the scores cannot isolate the cause of preference. No claim about model-wide performance follows.

## Exact prompts

### Spectral chamber

Original instrumental sound art for a dark installation, 30 seconds. Completely beatless, free of percussion, regular pulses, ostinatos, repeated rhythmic patterns, vocals and speech. Let the sounds breathe and change slowly without a metrical grid. Contemporary spectral chamber music. Bowed viola and cello harmonics blend with breathy bass clarinet and isolated softly struck felt-piano notes. Intimate acoustic room, audible bow texture, gentle dissonant intervals.  [0–8 s] Establish a quiet thin layer. [8–16 s] Introduce a second contrasting texture. [16–23 s] Increase harmonic density and tension gradually. [23–30 s] Let the upper layers recede into a soft natural tail.

### Granular electroacoustic ambient

Original instrumental sound art for a dark installation, 30 seconds. Completely beatless, free of percussion, regular pulses, ostinatos, repeated rhythmic patterns, vocals and speech. Let the sounds breathe and change slowly without a metrical grid. Electroacoustic granular ambient. Bowed glass and stretched tape-like fragments dissolve into shifting clouds of pitched grains, airy high overtones and soft resonant bands. Diffuse stereo space, smooth overlapping swells, no sharp transients.  [0–8 s] Establish a quiet thin layer. [8–16 s] Introduce a second contrasting texture. [16–23 s] Increase harmonic density and tension gradually. [23–30 s] Let the upper layers recede into a soft natural tail.

### Analog ambient drone

Original instrumental sound art for a dark installation, 30 seconds. Completely beatless, free of percussion, regular pulses, ostinatos, repeated rhythmic patterns, vocals and speech. Let the sounds breathe and change slowly without a metrical grid. Analog ambient drone. Warm detuned sine and triangle synth oscillators sustain layered tones with slowly shifting harmonics, soft filtered air and deep but gentle low notes. Wide, slowly evolving analog texture, no rhythmic delay.  [0–8 s] Establish a quiet thin layer. [8–16 s] Introduce a second contrasting texture. [16–23 s] Increase harmonic density and tension gradually. [23–30 s] Let the upper layers recede into a soft natural tail.
