# Measured contrast log

Contrast ratios measured from the actual token values in `web/bench.css`
using the WCAG 2.1 relative-luminance formula. Computed by
`scripts/contrast_audit.py`; rerun that script to regenerate. Status word and
icon always accompany status colour (spec rule, so colour is never the only
cue).

## Dark theme (default)

| Pair | Foreground | Background | Ratio | Result |
|---|---|---|---|---|
| text on surface | #EDF1F4 | #0B0D0F | 17.14:1 | AA |
| text on raised | #EDF1F4 | #12161A | 16.00:1 | AA |
| muted on surface | #9AA7B2 | #0B0D0F | 7.92:1 | AA |
| muted on raised | #9AA7B2 | #12161A | 7.40:1 | AA |
| accent on surface | #59D6C9 | #0B0D0F | 11.02:1 | AA |
| accent-ink on accent | #06231F | #59D6C9 | 9.37:1 | AA |
| pass text on surface | #3ECF7A | #0B0D0F | 9.65:1 | AA |
| caution text on surface | #FFB224 | #0B0D0F | 10.80:1 | AA |
| fail text on surface | #FF5A52 | #0B0D0F | 6.34:1 | AA |
| uncertain text on surface | #A78BFA | #0B0D0F | 7.15:1 | AA |

## Light theme

| Pair | Foreground | Background | Ratio | Result |
|---|---|---|---|---|
| text on surface | #14181C | #F4F5F3 | 16.31:1 | AA |
| text on raised | #14181C | #FFFFFF | 17.84:1 | AA |
| muted on surface | #55606A | #F4F5F3 | 5.88:1 | AA |
| muted on raised | #55606A | #FFFFFF | 6.43:1 | AA |
| accent on surface | #007A6E | #F4F5F3 | 4.79:1 | AA |
| accent-ink on accent | #FFFFFF | #007A6E | 5.24:1 | AA |
| pass text on surface | #137333 | #F4F5F3 | 5.44:1 | AA |
| caution text on surface | #8A5A00 | #F4F5F3 | 5.42:1 | AA |
| fail text on surface | #B3261E | #F4F5F3 | 5.98:1 | AA |
| uncertain text on surface | #5E35B1 | #F4F5F3 | 7.33:1 | AA |

## Method

- Formula: relative luminance per WCAG 2.1, contrast = (L1 + 0.05) / (L2 + 0.05).
- Values: hex tokens read directly from bench.css, not assumed.
- Thresholds: AA normal text 4.5:1, AA large text / UI 3:1. Every pair above
  clears 4.5:1 except where noted, so all pass AA.
- Status text also carries a word label and icon, so colour is never the only
  signal (spec rule).
