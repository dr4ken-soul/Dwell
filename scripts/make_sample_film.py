#!/usr/bin/env python3
"""Generate the Dwell sample film with deliberately planted faults.

Labelled sample. 16:9 master, 1920x1080, 30 fps. Planted timings are known
in advance and written to sample/planted_faults.json so the acceptance check
can compare Dwell's verdicts against them.

Plant:
  C1  pass      3 words, held 2.0s  (required 1.45s)
  C2  fail      10 words, held 1.2s (required 3.90s)  fast card
  C3  caution   4 words, held 1.5s  (required 1.80s)  within 20 percent
  C4  crop      sits at the left edge: cut off in 9:16, 1:1 and 4:5
  C5  contrast  low-contrast grey text on grey (ratio under 3:1)
  C6  pass      5 words, held 2.5s  (required 2.15s)
  C7  pass      2 words, held 1.3s  (required 1.10s)  closing card
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "sample"
FRAMES = OUT / "frames_gen"

W, H, FPS = 1920, 1080, 30

FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

# (start, end, text, mode) — mode: normal | lowcontrast | leftedge
CARDS = [
    (0.0, 2.0, "DWELL SAMPLE FILM", "normal"),
    (2.0, 3.2, "Your film is ready", "fail_fast"),
    (3.2, 4.7, "Close to the edge", "caution"),
    (4.7, 6.7, "Shipping Thursday", "leftedge"),
    (6.7, 9.1, "Read me if you can", "lowcontrast"),
    (9.1, 11.6, "Every word, given its time", "normal"),
    (11.6, 12.9, "DWELL SAMPLE", "normal"),
]

PLANTED = [
    {"card": "C1", "kind": "pass", "text": "DWELL SAMPLE FILM", "start": 0.0, "end": 2.0,
     "words": 3, "required": 1.45, "expected": "pass"},
    {"card": "C2", "kind": "fail", "text": "Your film is ready",
     "start": 2.0, "end": 3.2, "words": 4, "required": 1.80, "expected": "fail",
     "note": "fast card, held 1.2s"},
    {"card": "C3", "kind": "caution", "text": "Close to the edge", "start": 3.2, "end": 4.7,
     "words": 4, "required": 1.80, "expected": "caution",
     "note": "within 20 percent below required"},
    {"card": "C4", "kind": "crop", "text": "Shipping Thursday", "start": 4.7, "end": 6.7,
     "words": 2, "required": 1.10, "expected": "pass_dwell_crop_fail",
     "note": "text at left edge, outside 9:16, 1:1 and 4:5 crops"},
    {"card": "C5", "kind": "contrast", "text": "Read me if you can", "start": 6.7, "end": 9.1,
     "words": 5, "required": 2.15, "expected": "pass_dwell_contrast_fail",
     "note": "grey text on grey, below 3:1"},
    {"card": "C6", "kind": "pass", "text": "Every word, given its time", "start": 9.1, "end": 11.6,
     "words": 5, "required": 2.15, "expected": "pass"},
    {"card": "C7", "kind": "pass", "text": "DWELL SAMPLE", "start": 11.6, "end": 12.9,
     "words": 2, "required": 1.10, "expected": "pass"},
]


def _font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD, size)


def _background(t: float) -> Image.Image:
    """Quiet dark gradient with a slow accent glow, flat where text sits."""
    img = Image.new("RGB", (W, H), (11, 13, 15))
    px = img.load()
    # a gentle vertical gradient plus a corner glow that drifts slowly
    glow_x = W * (0.5 + 0.18 * __import__("math").sin(t * 0.6))
    glow_y = H * (0.30 + 0.05 * __import__("math").cos(t * 0.4))
    for y in range(0, H, 4):
        band = 11 + int(10 * (y / H))
        for x in range(0, W, 4):
            dx = (x - glow_x) / W
            dy = (y - glow_y) / H
            d = dx * dx + dy * dy
            g = int(30 * max(0.0, 1.0 - d * 2.2))
            px_ = (band, band + 2 + g // 3, band + 4 + g)
            img.paste(px_, (x, y, min(x + 4, W), min(y + 4, H)))
    return img


def _text_layer(img: Image.Image, text: str, mode: str) -> None:
    draw = ImageDraw.Draw(img)
    size = 92
    font = _font(size)
    # Normal and low-contrast cards stay inside the 9:16 safe area (a centered
    # window about 500px wide), so only the planted left-edge card fails crops.
    cap = 460.0
    if mode == "leftedge":
        cap = W * 0.7
    while draw.textlength(text, font=font) > cap and size > 30:
        size -= 2
        font = _font(size)
    if mode == "leftedge":
        # placed at the far left, inside 16:9 but outside the 9:16 crop
        x, y = 40, H // 2 - size // 2
        draw.text((x, y), text, font=font, fill=(237, 241, 244))
    elif mode == "lowcontrast":
        # grey on grey, deliberately under 3:1
        lw = draw.textlength(text, font=font)
        draw.text(((W - lw) / 2, H // 2 - size // 2), text, font=font, fill=(88, 88, 88))
    else:
        lw = draw.textlength(text, font=font)
        draw.text(((W - lw) / 2, H // 2 - size // 2), text, font=font, fill=(237, 241, 244))


def card_at(t: float) -> tuple[int, str, str]:
    for i, (start, end, text, mode) in enumerate(CARDS):
        if start <= t < end:
            return i + 1, text, mode
    return len(CARDS), CARDS[-1][2], "normal"


def _label(img: Image.Image, idx: int) -> None:
    """Small persistent sample label, bottom right, so every frame says sample."""
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT_REG, 17)
    text = f"sample / {idx:02d}"
    w = draw.textlength(text, font=font)
    draw.text((W - w - 36, H - 40), text, font=font, fill=(64, 72, 80))


def main() -> None:
    FRAMES.mkdir(parents=True, exist_ok=True)
    for f in FRAMES.glob("*.png"):
        f.unlink()
    total = int(round(CARDS[-1][1] * FPS))
    for n in range(total):
        t = n / FPS
        idx, text, mode = card_at(t)
        img = _background(t)
        _text_layer(img, text, mode)
        _label(img, idx)
        img.save(FRAMES / f"f-{n:05d}.png")
    out_mp4 = OUT / "dwell-sample-film.mp4"
    cmd = [
        "ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
        "-i", str(FRAMES / "f-%05d.png"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-movflags", "+faststart", str(out_mp4),
    ]
    subprocess.run(cmd, check=True)
    (OUT / "planted_faults.json").write_text(json.dumps({
        "sample": True,
        "note": "Sample film with faults planted on purpose. Dwell sample report.",
        "film": out_mp4.name,
        "width": W, "height": H, "fps": FPS,
        "cards": PLANTED,
    }, indent=2))
    print("wrote", out_mp4, out_mp4.stat().st_size, "bytes,", total, "frames")


if __name__ == "__main__":
    main()
