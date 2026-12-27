---
name: audio-model-evaluation
description: "Use when evaluating or benchmarking AI audio models or input routes: generation, prompt adherence, blind listening, input representation, and controlled timing, pitch, stereo or DSP comparisons. For a production deliverable, use a production workflow instead."
license: MIT
---

# Evaluate audio models

Start with one testable claim. Separate generation control, audio perception, signal measurement and production preference.

1. Confirm the tools actually exposed. Record displayed model, surface, route, date, reasoning setting if known, prompt and exposed parameters. Unknowns stay unknown. A missing tool is an availability result, not a failed generation.
2. Select a baseline, one changed factor, a control and suitable repeats. Use original synthetic fixtures or user-authorized recordings; use supported generation/continuation only. Preserve originals and record hashes, format and transformations separately.
3. For blind listening, retain keys and previous results with the operator. Use independent sessions; randomize/counterbalance order, match level where relevant and record the actual channels and intervals received. Save first responses; keep omissions, abstentions and retries. Separate listening-only from tool-assisted trials. If the listener sees a key, prior answer or answer-revealing analysis before responding, keep the record and mark that trial contaminated; exclude it from accuracy, not as an error, abstention or transport omission. Compare matched eligible cohorts; repeat in a fresh key-free session.
4. For measurements, name units, windows, gain, threshold and channel treatment. DSP measures signal properties, not the listening experience. Do not claim direct hearing from a plot, transcript, playback command or successful upload.
5. Report outcomes, failures, evidence type, route-specific limits and replication requirements. Distinguish clips, scored slots and independent runs. Do not generalize from a single route or result.

Use [test design and reporting](references/test-design.md). For a creative deliverable rather than a benchmark, use a production workflow. Historical studies and optional scripts live in [Audio Model Lab](https://github.com/oseconds/audio-model-lab); use an authorized checkout, not assumed sibling file paths. No plugin or audio tool is assumed to exist. If original audio is unavailable, record that limitation; a fresh generation is not verification of the original.

Do not publish private audio, unlicensed reference material, raw signed continuation data, account identifiers, credentials or signed links. Use only authorized inputs and respect copyright, tool and publication permissions.
