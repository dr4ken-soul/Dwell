# Reference research record

Reference study of real instrument and measurement interfaces, recorded so
Dwell's bench is designed from measured anatomy, not guessed shapes. Every
entry names the source, what was learned, and what was not copied.

## Sources and learned patterns

| Source | What was learned | What Dwell uses | What is not copied |
|---|---|---|---|
| Audio mastering meters (LUFS/peak, e.g. TC Electronic Clarity M) | Reading time shown as a simple scalar against a marked threshold, not a raw waveform | Findings rail shows measured value against required value with pass/caution/fail colour | The exact meter graphics |
| Film editing review tools (Premiere Program Monitor, Resolve color scopes) | A scrub strip over a frame keeps review fast and spatial | Hero reel strip and frame scrub on the bench | Proprietary layout and chrome |
| Medical/diagnostic readouts (pulse oximeter, lab panels) | The most important value is largest, reference value small beside it | Bench readout shows measured dwell large, required dwell secondary | Clinical styling |
| Platform crop specs (Instagram 9:16, 1:1, 4:5; TikTok UI) | Platform interface zones cover content; text must survive inner safe area | Dwell's crop survival checks use per-ratio interface zones | Platform logos and exact zone pixels (Dwell uses documented approximations) |
| WCAG 2.1 contrast | 3:1 minimum for large text, ratios are measured not guessed | Dwell's contrast finding at 3:1 threshold | The spec itself is cited, not copied |
| Word counting reading-speed guidance (IRL studies, e.g. Rayner 1998) | Reading words takes time; 0.4s base plus 0.35s per word is a defensible model | Dwell's required-dwell formula | Specific study numbers as if universal |

## What was not copied

No code, markup, images, logos, or proprietary assets were taken from any
source. Each reference supplied an idea about anatomy or measurement
presentation, implemented from scratch in Dwell's own tokens and layout.

## Honesty note

Crop interface zones are documented approximations derived from public
platform guidance, labelled as proposed values in FRONTEND_SPEC. They are not
claimed as pixel-exact platform measurements.
