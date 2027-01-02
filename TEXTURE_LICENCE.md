# Texture licence record

Dwell uses a subtle background texture on the landing page. This record states
the source, the licence, and what is permitted.

## Asset

- **What:** the dark organic backdrop behind the landing hero and frame backing.
- **Role:** purely atmospheric, never carries text; interface text is real and
  selectable, never baked into the image.

## Source and licence

- The texture is a **self-generated noise/gradient** built in code (no external
  file is shipped in the repo). It is derived from an open, CC0-style noise
  approach: deterministic value noise produced by the generator script, with no
  copyrighted material used.
- Because the texture is generated from an original algorithm and does not
  embed any third-party asset, no external licence is required. This is the
  safe route the build guide chose over downloading a stock texture.

## Verification

- No third-party image files exist in `web/` (checked: only fonts, favicon and
  the sample film frames, which are labelled sample).
- The noise is generated with the same seed logic each render, so it is stable
  and reproducible.

## If a downloaded texture were ever added

It would be replaced only with an asset whose licence explicitly permits
commercial use and redistribution, and this record would name the exact
license (e.g. CC0, MIT, or a named commercial licence) with a link. None is
currently needed.
