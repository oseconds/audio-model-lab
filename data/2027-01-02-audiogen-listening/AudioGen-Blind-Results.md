# AudioGen Sound prompt-format blind study

2027-01-01 KST · 12 clips · One listener · OpenAI Sound generate_audio

## Scores

| Format | Blind IDs and scores | Mean / 10 |
|---|---|---:|
| Lyria-inspired timed arrangement | 03: 9, 06: 7 | 8.0 |
| Suno-inspired style tags | 02: 6, 04: 8 | 7.0 |
| Neutral production brief | 11: 6, 12: 6 | 6.0 |
| Riffusion-inspired concise scene | 05: 7, 08: 5 | 6.0 |
| Veo-inspired audio cues | 01: 3, 10: 5 | 4.0 |
| MiniMax H3-inspired audiovisual direction | 07: 2, 09: 4 | 3.0 |

Scores were supplied in four rows of three, assigned in order to 01–12. The listener was not given the answer key before scoring. The scoring criterion was not specified.

## Protocol

Each format used the same musical brief for a 24-second instrumental breakbeat IDM cue. Seeds 72941 and 72942 were used once each. Sampling was left at the service default. All text went into Sound caption.description. No video, audio reference, independent section fields or other providers were used. Fixed seeds do not guarantee identical generations.

Clips were shuffled with a system random generator. Each stereo source received a single gain toward −20 dBFS whole-file RMS, capped at −2 dBFS sample peak, and was encoded to MP3 using LAME VBR quality 2. The reel has 2 seconds of silence between clips. The gain cap can prevent an exact RMS match. The answer key was withheld during scoring.

## Signal measurements

The following figures use the original stereo PCM. The Welch PSD used 16,384-sample segments and was averaged across channels. Values are descriptive and do not establish perceived quality, exact tempo, key or instrumentation.

| Format | Mean spectral centroid | Mean power below 120 Hz |
|---|---:|---:|
| Lyria-inspired timed arrangement | 88.2 Hz | 95.8% |
| Suno-inspired style tags | 69.3 Hz | 97.8% |
| Neutral production brief | 131.2 Hz | 94.2% |
| Riffusion-inspired concise scene | 109.0 Hz | 96.2% |
| Veo-inspired audio cues | 67.8 Hz | 96.5% |
| MiniMax H3-inspired audiovisual direction | 76.0 Hz | 98.3% |

## Interpretation

The timed arrangement earned the highest average in this listening pass. The tag format came next. The two audiovisual formats scored lower. Each format has only two takes and one listener. The visual formats also introduce scene language, so the comparison changes more than formatting. Scores alone cannot explain the preference. The results do not compare Suno, Lyria, Riffusion, H3 or Veo generation quality.

## Exact prompts

These are original prompts adapted to each format for this experiment. They are not quotations from the providers.

### Lyria-inspired timed arrangement

Create a 24-second instrumental experimental breakbeat IDM cue with dub-influenced space, 160 BPM, 4/4, D minor. Keep it precise, spacious and restrained, with intricate syncopation. Use chopped break drums, a punchy kick, dry snare, deep sine sub-bass, sparse filtered minor synth chords and short metallic FM plucks with tempo-synced dub delay. No vocals or environmental effects. [0:00–0:06] Sparse drums and bass. [0:06–0:12] Add filtered chords. [0:12–0:18] Make the drum edits denser and introduce the plucks. [0:18–0:24] Strip back to drums and bass, ending cleanly.

### Suno-inspired style tags

Instrumental, experimental breakbeat IDM, dub space, 160 BPM, 4/4, D minor, restrained, spacious, intricate syncopation, chopped break drums, punchy kick, dry snare, deep sine sub-bass, sparse filtered minor synth chords, short metallic FM plucks, tempo-synced dub delay. 24 seconds. Four bars sparse drums and bass, four bars add chords, four bars denser drum edits and plucks, four bars strip back to a clean ending. No vocals or environmental effects.

### Neutral production brief

Original instrumental music cue for an audiovisual installation. No vocals, dialogue or literal environmental sound effects. Experimental breakbeat IDM with dub-influenced space, 160 BPM, 4/4, D minor. Chopped syncopated break drums with a punchy kick and dry snare, deep sine sub-bass, sparse filtered minor-key synth chords and short metallic FM plucks with a tempo-synced dub delay. Structure the 24 seconds as four bars of sparse drums and bass, four bars adding the chords, four bars with denser drum edits and plucks, then four bars stripping back to a clean ending. Precise, spacious, restrained and rhythmically intricate.

### Riffusion-inspired concise scene

A restrained, spacious breakbeat IDM instrumental for an audiovisual installation, with a dub feel. 160 BPM, 4/4, D minor. Punchy kick, dry snare, syncopated chopped drums and deep sine bass; filtered minor synth chords and short metallic FM plucks trailing tempo-synced delay. Over 24 seconds, begin with drums and bass, add chords after 6 seconds, intensify the edits and add plucks after 12, then strip back after 18 for a clean ending. No voices or environmental sounds.

### Veo-inspired audio cues

A continuous shot moving through a dark audiovisual installation. Audio: a 24-second original instrumental score, experimental breakbeat IDM with spacious dub delay, 160 BPM, 4/4, D minor. Music: punchy kick, dry snare, syncopated chopped drums, deep sine sub-bass, filtered minor synth chords and short metallic FM plucks. 0–6 s sparse drums and bass. 6–12 s chords enter. 12–18 s denser drum edits and plucks. 18–24 s strip back to a clean ending. Keep the groove precise and restrained. Dialogue: none. Ambient sound and sound effects: none.

### MiniMax H3-inspired audiovisual direction

One continuous camera move through a dark audiovisual installation. The scene is driven by an original instrumental score. Audio direction: experimental breakbeat IDM, dub-like space, 160 BPM, 4/4, D minor. Punchy kick and dry snare in syncopated chopped breaks, deep sine sub-bass, sparse filtered minor synth chords, short metallic FM plucks with tempo-synced dub delay. For the first 6 seconds keep drums and bass sparse. At 6 seconds chords enter. At 12 seconds drum edits grow denser and plucks appear. At 18 seconds strip back, ending cleanly at 24 seconds. Precise and restrained. No dialogue, vocals or literal scene sounds.

## Prompt guidance

- [Suno music glossary](https://help.suno.com/en/articles/9010177)
- [Google Cloud Lyria 3 Pro prompting guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-lyria-3-pro?hl=en)
- [Original Riffusion project](https://github.com/riffusion/riffusion-hobby) and [Google Labs ProducerAI overview](https://blog.google/innovation-and-ai/models-and-research/google-labs/Producerai/)
- [MiniMax video generation overview](https://code.minimax.io/features/ai-video-generator)
- [Google video generation prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide)
