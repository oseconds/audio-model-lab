# AudioGen Sound · Listening studies and tape speed

2027-01-01 to 2027-01-02 KST · All generation used Sound. Platform names refer to prompt conventions. Single-listener preferences and model listening notes are exploratory. Signal scores use different rubrics across rounds.

| Study | Listen in order | Results and inputs |
|---|---|---|
| Prompt formats | [12 takes](Blind-Reel.mp3) | [Scores and prompts](AudioGen-Blind-Results.md) |
| Beatless | [6 takes](Beatless-Reel.mp3) | [Scores and prompts](AudioGen-Beatless-Blind-Results.md) |
| Harmony | [6 takes](Harmony-Reel.mp3) | [Report](AudioGen-Harmony-Blind-Results.md) · [Sealed scores](Harmony-Sealed-Scores.json) |
| Commercial and game cues | [6 takes](BGM-Reel.mp3) | [Report](AudioGen-BGM-Blind-Results.md) · [Inputs](bgm.json) · [Scores](BGM-Sealed-Scores.json) |
| Symbols and music metadata | [X](X-Reel.mp3) · [M](M-Reel.mp3) · [M loudness rematch](M-LUFS.mp3) | [Report and sealed records](TagLab-Results.md) |
| Varispeed and reversal | [8 takes](Tape-Reel.mp3) · [Before and after](Tape-AB.mp3) | [Report and sealed records](Tape-Results.md) |
| Extreme slowdown | [6 takes](Speed-Check.mp3) | [Inputs in playback order](speed.json) |

## Speed check

One seed (75941). Each take plays for 16 s, followed by a 2 s gap except at the end. 00:00 normal, 00:18 180 BPM at half speed, 00:36 360 BPM at quarter speed, 00:54 double-speed tape at half speed, 01:12 quadruple-speed tape at quarter speed, 01:30 glitch at one eighth speed. Normal and double-speed tape reuse TapeLab sources. Pitch follows playback rate. Takes 2 and 4 sounded rhythmically similar. The last take sounded more like a sequence of short sound effects. Duration, seed and the changing prompt limit causal interpretation.

## Symbol patterns

[58-second reel](Patterns.mp3) · [Exact prompts, seeds and onset estimates](patterns.json)

The target grid has hits on steps 1, 5, 9, 11 and 13. Each 16-step pattern appears four times in the prompt. Each take lasts eight seconds. No tempo was specified. Within each pair the seeds are 75941 then 75942. The six decoded excerpts measure −22.00 to −21.95 LUFS-I.

| Starts | Form | Listening notes |
|---|---|---|
| 0:00 / 0:10 | Emoji | A clapping crowd-like rhythm, then a steady bass pulse with claps. |
| 0:20 / 0:30 | ASCII | Loose, noisy textures, then a repeating electronic motif. |
| 0:40 / 0:50 | Kick and Snare lanes | Two clear drum loops. Both added high ticks. |

The last pair also introduces instrument names. The test cannot separate the influence of those names from the two-lane layout. Neither take clearly repeats the extra kick on step 11 in every bar. No strong claim about symbolic parsing follows from two seeds.

![Normalized spectral flux for all six clips](onsets.png)

Positive changes in mean channel log magnitude were averaged across bins in 5 ms Hann windows. Each trace is scaled to its own maximum. Peak prominence threshold 0.16, minimum spacing 60 ms. Peaks include hats and other attacks, so they are not a kick transcription.

[Follow-up: kick placement and word-only control](kick-grid/)

[Follow-up: onomatopoeia and beatboxing](beatbox/)
