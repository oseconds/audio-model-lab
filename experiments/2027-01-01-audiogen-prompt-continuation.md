# AudioGen prompt descriptions and continuation

2027-01-01 KST · OpenAI Sound in ChatGPT Work · black-box comparisons

Can a change in description or continuation prompt change the output while preserving a useful musical or sonic structure? These tests use Sound outputs and offline signal analysis. The model version and server-side sampling defaults were not exposed. The seed values and durations below are recorded request settings where available.

[Study data and listening copies](../data/2027-01-01-audiogen-prompt-continuation/) · [Replay scripts](../scripts/analysis/audiogen-2027-01-01/README.md)

## 1. Sound-effect descriptions

A rubber squeegee crossing wet glass was described as acoustic features (A), a metaphor and action (B), or a camera view (C). Each description was generated for 4.5 s with seeds 71931 and 71932.

[Listening reel](../data/2027-01-01-audiogen-prompt-continuation/audio/AudioGen-Prompt-Comparison.mp3) · [Exact prompts](../data/2027-01-01-audiogen-prompt-continuation/sfx-prompts.json) · [Measurements](../data/2027-01-01-audiogen-prompt-continuation/sfx-measurements.csv)

Reel order is A1, B1, C1, A2, B2, C2 at 0, 5.5, 11, 16.5, 22 and 27.5 s. Each take was independently scaled toward −30 dBFS RMS with a −1 dBFS sample-peak cap, with 1 s of silence between takes. Original RMS ranged from −58.89 to −36.88 dBFS. The reported power centroids ranged from 3,189 to 7,289 Hz. These values do not establish that two catches or the physical source were audible.

## 2. Music descriptions

A specified breakbeat IDM, 160 BPM, D minor, instruments and four sections. B described the tension of waiting for the last train. C described the corresponding camera shots. Each was generated for 24 s with seeds 71941 and 71942.

[Listening reel](../data/2027-01-01-audiogen-prompt-continuation/audio/AudioGen-Music-Comparison.mp3) · [Exact prompts](../data/2027-01-01-audiogen-prompt-continuation/music-prompts.json) · [Measurements](../data/2027-01-01-audiogen-prompt-continuation/music-measurements.csv)

The reel uses the same order at 0, 26, 52, 78, 104 and 130 s, with 2 s gaps. Each take was scaled toward −20 dBFS RMS subject to a −1 dBFS sample-peak cap. A1 and A2 had 98.4% and 92.1% of measured power below 120 Hz. B1 and B2 had 0.0% and 2.7%, and C1 and C2 had 1.5% and 0.6%. The spectral and envelope differences show substantial variation between takes. Autocorrelation peaks are tempo candidates, and no beat grid or instrumentation was manually verified.

![Raw stereo RMS envelopes for six music takes](../figures/2027-01-01-audiogen-music-envelopes.png)

Figure 1. Original stereo RMS in 100 ms windows. Dashed lines mark the requested 6 s section boundaries. Each panel has its own take label and shares the same axes.

## 3. Duration check

[48 s copy](../data/2027-01-01-audiogen-prompt-continuation/audio/AudioGen-A2-48s.mp3) · [76 s length check](../data/2027-01-01-audiogen-prompt-continuation/audio/AudioGen-A2-Length-Check.mp3) · [Frame and level record](../data/2027-01-01-audiogen-prompt-continuation/length-check.json)

The decoded WAV sources were stereo, 48 kHz and 48 s or 76 s long. The first 24 s of the 76 s file match the music A2 source sample-for-sample. The 48 s file does not have that exact prefix. The invocation details for these two files were not retained with the measurements, so this check does not establish a service duration limit or the reason for the difference.

## 4. Continuation prompts

A 24 s music A2 source was extended by 24 s three times using the same continuation state, seed 71942 and default sampling. A repeated the original caption, B asked for natural continuation, and C requested a 72 BPM E-major felt-piano and cello waltz. Each listening copy concatenates source and extension at 24 s with no fade, gain adjustment or alignment.

[ A — Repeat ](../data/2027-01-01-audiogen-prompt-continuation/audio/AudioGen-Extend-A-Repeat.mp3) · [ B — Continue ](../data/2027-01-01-audiogen-prompt-continuation/audio/AudioGen-Extend-B-Continue.mp3) · [ C — Waltz ](../data/2027-01-01-audiogen-prompt-continuation/audio/AudioGen-Extend-C-Waltz.mp3) · [Exact prompts](../data/2027-01-01-audiogen-prompt-continuation/extension-prompts.json) · [Measurements](../data/2027-01-01-audiogen-prompt-continuation/extension-measurements.json)

The zero-lag stereo waveform cosine for extension A/B was 0.9669, versus 0.2386 for A/C and 0.2362 for B/C. A/B reached 0.9995 over the first 50 ms. Whole-extension power below 120 Hz was 81.9%, 82.2% and 42.8% for A, B and C. These are signal similarities and energy measurements. They do not establish identical drums, perceived continuity or compliance with the waltz instrumentation.

## 5. Rhythm evidence from the same extensions

The mid signal, (L+R)/2, was resampled to 24 kHz. Candidate onsets came from positive log-magnitude spectral flux in 2–8 kHz, using a 1,024-sample STFT and 120-sample hop. One-to-one matches within 30 ms give F1 = 2 × matches / total candidates. The original and extensions are aligned at their own starts.

| Pair | Mid onset F1 | Random circular-shift mean | 1.5 s bar-shuffle mean |
| --- | --- | --- | --- |
| O/A | 0.900 | 0.448 | 0.794 |
| O/B | 0.910 | 0.445 | 0.799 |
| O/C | 0.893 | 0.415 | 0.771 |
| A/B | 0.960 | 0.464 | 0.836 |

O is the original. Each null uses 300 draws. The bar shuffle assumes the requested 160 BPM in 4/4. High scores also occur for C and under bar shuffling. The detector has no manually labeled drum hits, so the figures do not verify an unchanged drum pattern. The [band-limited mid waveform cosines](../data/2027-01-01-audiogen-prompt-continuation/rhythm-band-waveform.json) show O/A and O/B at 0.9525 and 0.9653 in 40–120 Hz, while O/C is 0.0678. The [full validation](../data/2027-01-01-audiogen-prompt-continuation/rhythm-validation.json) and [feature analysis](../data/2027-01-01-audiogen-prompt-continuation/rhythm-features.json) retain the other controls and windows.

![Mid-signal onset candidates for the source and three extensions](../figures/2027-01-01-audiogen-rhythm-onsets.png)

Figure 2. Candidate peaks in 2–8 kHz spectral flux. O uses source seconds 18–24; A, B and C use extension seconds 0–6. Grid lines assume 160 BPM in 4/4. The marks are detector candidates, not annotated drum hits.

## Evidence and production decisions

Measurements use the original WAVs. MP3s are listening copies and cannot reproduce sample-level results. No direct listening judgment is claimed in this report. There are two seeds per description and one extension per condition. A repeated seed does not establish determinism or isolate a causal prompt effect.

For a production cue, request concrete musical constraints when bass register and arrangement matter, then check the result in the DAW. Compare continuations against the source around the 24 s join. Edit or replace a rhythm layer when the phrase needs exact timing. Audition at matched level before choosing a take. Independent repeats and isolated drum stems would be needed to test stronger claims.

The original WAVs remain outside the repository. Reanalysis requires authorized copies with the source layout in the script guide. Source hashes, settings and measurement snapshots are included. Signed continuation state is excluded. The listening encodes and model outputs remain subject to the applicable service terms and rights. The repository licenses do not grant rights in external model output.
