# AudioGen Sound harmony blind study

## Results

| Clip | Requested condition | Seed | Listener / 10 | Signal score / 10 | Continuity / 3 | Development / 4 | Aperiodicity / 3 |
|---|---|---:|---:|---:|---:|---:|---:|
| 01 | One harmonic crossfade | 74942 | 3 | 9.6 | 2.745 | 4.000 | 2.860 |
| 02 | Stable pitch field | 74941 | 7 | 8.2 | 2.515 | 3.046 | 2.673 |
| 03 | Gradual pitch bending | 74942 | 6 | 9.3 | 2.432 | 4.000 | 2.838 |
| 04 | Stable pitch field | 74942 | 5 | 9.4 | 2.619 | 4.000 | 2.772 |
| 05 | One harmonic crossfade | 74941 | 6 | 9.7 | 2.730 | 4.000 | 3.000 |
| 06 | Gradual pitch bending | 74941 | 4 | 9.5 | 2.496 | 4.000 | 3.000 |

## Protocol

Three prompts used the same requested viola, cello and bass clarinet palette, a 30 s duration, no regular pulse and default Sound sampling. Seeds 74941 and 74942 were used once per condition. The randomized listening copies used one gain toward −20 dBFS RMS, capped at −2 dBFS sample peak, and LAME VBR quality 2. The listener provided scores after the signal scores were sealed.

The evaluator read anonymous PCM files only. It downsampled to 24 kHz and normalized RMS to 0.1. STFT size was 4096 with a 1024-sample hop, using mean stereo power. The first and last 2 s were excluded from flux analysis.

## Fixed rubric

- **continuity** — 3 * clip((4.5 - P95/median positive log spectral flux) / 3.5, 0, 1). Flux uses 60–6000 Hz and log1p(1000 * magnitude).
- **development** — 4 * clip(mean pairwise chroma cosine distance / 0.12, 0, 1). Six 4 s windows from 3–27 s. Chroma sums 55–1760 Hz power into nearest equal-tempered pitch classes.
- **aperiodicity** — 3 * clip((0.60 - max autocorrelation) / 0.50, 0, 1). Subtract a Gaussian-smoothed flux trend (sigma 12 hops); use biased, zero-lag-normalized autocorrelation at 0.25–2 s lags.
- **total** — Sum the three components and round to one decimal. Thresholds are fixed heuristics. Static harmony is intentionally less likely to earn development points.

The continuity proxy uses the 95th-percentile to median positive log spectral flux ratio. Development uses mean pairwise chroma cosine distance across six 4 s windows. Aperiodicity uses the largest detrended flux autocorrelation at 0.25–2 s lag. Thresholds are heuristic. The evaluator did not hear the audio.

## Interpretation

The signal score rewarded spectral change even when it occurred at one transition. The flux percentile can miss a short change. Five clips reached the maximum development score. This makes the total poorly suited to distinguishing subtle long-form musical development in these clips. One listener and two seeds per condition cannot establish a general preference.

## Verification

SHA-256 of the original sealed JSON — b7c51d7b6941f183bfef95a6dfab61d6e22ce23d4180686527d47923722b1990

SHA-256 of the frozen rubric — 8a2a1785530cbf8f87e7ba31924b86862dabcfd7e2eeb5717c504ae8004d2655

The sealed JSON contains a random salt, rubric, anonymous scores and features. Hash the exact bytes of Harmony-Sealed-Scores.json to verify the commitment. The condition mapping is in the table above.

## Exact prompts

### Stable pitch field

Original 30-second instrumental chamber sound art. Sustained bowed viola and cello harmonics with breathy bass clarinet in a small quiet room. Soft, continuous bowing and breath, stable loudness, no percussion, pulse, ostinato, vocals or rhythmic delay. Keep the instrumentation and room constant. Hold a quiet pitch field of D3, A3 and E4 throughout. Let the instrumental timbres breathe gently while the pitch center and harmony remain stable.

### Gradual pitch bending

Original 30-second instrumental chamber sound art. Sustained bowed viola and cello harmonics with breathy bass clarinet in a small quiet room. Soft, continuous bowing and breath, stable loudness, no percussion, pulse, ostinato, vocals or rhythmic delay. Keep the instrumentation and room constant. Begin on the sustained pitch field D3, A3 and E4. Over the middle twenty seconds, slowly bend A3 toward B-flat3 and E4 toward F4, continuously and without reattacking. Let the final field settle.

### One harmonic crossfade

Original 30-second instrumental chamber sound art. Sustained bowed viola and cello harmonics with breathy bass clarinet in a small quiet room. Soft, continuous bowing and breath, stable loudness, no percussion, pulse, ostinato, vocals or rhythmic delay. Keep the instrumentation and room constant. Begin on the sustained pitch field D3, A3 and E4. At 15 seconds, make one brief smooth crossfade to F3, C4 and G4 over about one second. Hold that second field to the end. Make no other harmonic changes.
