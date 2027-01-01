# Does Kick follow a 16-step pattern?

[98-second listening reel](Kick-Grid.mp3) · [Exact prompts, peak times and template scores](takes.json)

Sound generated two 8-second takes per row (75941 then 75942), with two seconds of silence between takes. Each grid line appeared four times. The control contained the single word Kick once. No tempo was supplied. Gain was adjusted per take to −19 LUFS-I. Decoded excerpts measured −19.02 to −18.99 LUFS-I.

| Starts | Input | Low-frequency peaks per take |
|---|---|---|
| 0:00 / 0:10 | A · `Kick \|x...x...x...x...\|` | 16 / 16 |
| 0:20 / 0:30 | B · `Kick \|x.x.x.x.........\|` | 16 / 16 |
| 0:40 / 0:50 | C · `Kick \|xxx............x\|` | 18 / 16 |
| 1:00 / 1:10 | D · `Kick \|x.....x...x..x..\|` | 16 / 12 |
| 1:20 / 1:30 | Kick | 23 / 15 |

![Measured bass envelope and ideal grid](Kick-Grid.png)

B would produce three short intervals and one long pause per cycle. Both takes instead maintained a pulse close to 500 ms. C also missed its distinctive cluster. D's second take repeated a different three-hit figure. Several takes included hats and snares even with only Kick specified. These results provide little evidence of faithful step placement. They cannot establish whether symbols affected timbre or arrangement, or whether the model ignored them. The control also changed the number of word repetitions. Snare was not tested separately.

## Measurement

Blue shows stereo RMS in the 30–140 Hz band (fourth-order Butterworth prototype, causal SOS), 5 ms frames, Gaussian smoothing with 7.5 ms sigma, normalized per clip. Dots mark peaks with prominence at least 0.21 and spacing at least 80 ms. Bass peaks can include other instruments. Orange marks four 2-second cycles, a working 120 BPM interpretation. Template F1 in A–D order uses ±45 ms tolerance and optimizes one global delay from 0 to 150 ms in 5 ms steps separately per template. It is a descriptive fit, not a tempo-independent test.
