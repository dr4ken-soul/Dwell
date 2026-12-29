"""Dwell measurement pipeline - deterministic, no model.

FFmpeg frame extraction, Tesseract OCR with bounding boxes and confidence,
dwell/crop/contrast measurement logic. Everything here is pure logic over
pixels; verdicts come only from approved thresholds, never from a model.
"""

from __future__ import annotations

import re
import subprocess
import tempfile
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import Optional

from PIL import Image

# Approved business rules (Gate 1), fixed by Paul.
BASE_DWELL_SECONDS = 0.40
PER_WORD_SECONDS = 0.35
CAUTION_BAND = 0.20  # caution within 20 percent below required, fail beyond

# Build-time detail (proposed values confirmed at implementation).
FRAME_STEP_SECONDS = 0.1
OCR_CONFIDENCE_THRESHOLD = 45.0  # below this = uncertain
OCR_MIN_WORDS_CONF = 45.0
CONTRAST_MIN_RATIO = 3.0  # WCAG 2.2 AA large-text minimum
CROP_RATIOS = {"9:16": 9 / 16, "1:1": 1.0, "4:5": 4 / 5}
# Platform interface zones as fractions of the cropped frame (top, bottom, right).
CROP_UI_ZONES = {"9:16": (0.10, 0.16, 0.12), "1:1": (0.06, 0.10, 0.06), "4:5": (0.08, 0.12, 0.08)}
SUPPORTED_EXTENSIONS = {".mp4", ".mov", ".m4v", ".avi", ".mkv"}
MAX_GAP_FRAMES = 2  # OCR flicker tolerance before a card run ends


@dataclass
class Card:
    card_id: str
    text: str
    word_count: int
    first_seen_seconds: float
    last_seen_seconds: float
    dwell_seconds: float
    required_seconds: float
    bounding_box: list[float]
    ocr_confidence: float
    crop_survival: dict[str, bool] = field(default_factory=dict)
    contrast_min: Optional[float] = None
    evidence_seconds: float = 0.0

    @property
    def verdict(self) -> str:
        if self.ocr_confidence < OCR_CONFIDENCE_THRESHOLD:
            return "uncertain"
        if self.dwell_seconds >= self.required_seconds:
            return "pass"
        margin = (self.required_seconds - self.dwell_seconds) / self.required_seconds
        if margin <= CAUTION_BAND:
            return "caution"
        return "fail"

    @property
    def shortfall_seconds(self) -> float:
        return max(0.0, self.required_seconds - self.dwell_seconds)

    @property
    def words_to_cut(self) -> int:
        return max(0, int((self.shortfall_seconds / PER_WORD_SECONDS) + 0.999))


@dataclass
class CheckResult:
    film_name: str
    duration_seconds: float
    width: int
    height: int
    fps: float
    cards: list[Card] = field(default_factory=list)
    unreadable: bool = False
    error: Optional[str] = None


def required_dwell(word_count: int) -> float:
    """Required dwell = 0.4s + 0.35s per word (approved rule)."""
    return BASE_DWELL_SECONDS + PER_WORD_SECONDS * word_count


def ffprobe_film(path: Path) -> dict:
    """Read duration, dimensions, frame rate from the film file."""
    cmd = [
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,duration",
        "-show_entries", "format=duration", "-of", "csv=p=0", str(path),
    ]
    out = subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL).strip()
    parts = out.split("\n")
    stream = parts[0].split(",")
    width, height = int(stream[0]), int(stream[1])
    num, den = stream[2].split("/")
    fps = float(num) / float(den) if float(den) else 0.0
    duration = float(stream[3]) if len(stream) > 3 and stream[3] else float(parts[-1])
    return {"width": width, "height": height, "fps": fps, "duration": duration}


def extract_frames(path: Path, out_dir: Path, every_seconds: float = FRAME_STEP_SECONDS) -> list[tuple[float, Path]]:
    """Extract one frame per interval as PNG files, plus a frame index map."""
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-v", "error", "-i", str(path),
        "-vf", f"fps=1/{every_seconds},showinfo", "-hide_banner",
        str(out_dir / "frame-%05d.png"),
    ]
    proc = subprocess.run(cmd, check=True, capture_output=True, text=True)
    frames: list[tuple[float, Path]] = []
    for line in proc.stderr.splitlines():
        m = re.search(r"pts_time:([0-9.]+)", line)
        if m:
            frames.append((float(m.group(1)), Path("")))
    pngs = sorted(out_dir.glob("frame-*.png"))
    result: list[tuple[float, Path]] = []
    for i, png in enumerate(pngs):
        ts = frames[i][0] if i < len(frames) else round(i * every_seconds, 3)
        result.append((round(ts, 3), png))
    return result


def ocr_frame(png_path: Path) -> list[dict]:
    """Run Tesseract OCR with bounding boxes and confidence per word."""
    base = png_path.with_suffix("")
    cmd = ["tesseract", str(png_path), str(base), "-l", "eng", "--psm", "11", "tsv"]
    subprocess.run(cmd, check=True, capture_output=True)
    tsv = base.with_suffix(".tsv")
    words: list[dict] = []
    if not tsv.exists():
        return words
    header: Optional[list[str]] = None
    for line in tsv.read_text().splitlines():
        cols = line.split("\t")
        if len(cols) < 12:
            continue
        if cols[0] == "level":
            header = cols
            continue
        try:
            conf = float(cols[10])
        except ValueError:
            continue
        text = cols[11].strip()
        if not text or conf < 0:
            continue
        if not re.search(r"[A-Za-z0-9]", text):
            continue
        # ignore tiny marks (sample watermark, grain) - real cards are large
        if int(cols[9]) < 26:
            continue
        words.append({
            "text": text, "conf": conf,
            "left": int(cols[6]), "top": int(cols[7]),
            "width": int(cols[8]), "height": int(cols[9]),
        })
    tsv.unlink(missing_ok=True)
    return words


def _norm_text(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", text.lower()).strip()


def cluster_words_into_blocks(words: list[dict]) -> list[dict]:
    """Cluster OCR words into spatial text blocks (lines merged when adjacent).

    Each block: {text, conf, bbox [l,t,r,b], words count}.
    """
    if not words:
        return []
    ws = sorted(words, key=lambda w: (w["top"], w["left"]))
    # 1. group into lines by vertical overlap
    lines: list[list[dict]] = []
    for w in ws:
        placed = False
        for line in lines:
            lt = min(x["top"] for x in line)
            lb = max(x["top"] + x["height"] for x in line)
            wc = w["top"] + w["height"] / 2
            if lt <= wc <= lb:
                line.append(w)
                placed = True
                break
        if not placed:
            lines.append([w])
    line_objs = []
    for line in lines:
        line.sort(key=lambda w: w["left"])
        l = min(w["left"] for w in line)
        t = min(w["top"] for w in line)
        r = max(w["left"] + w["width"] for w in line)
        b = max(w["top"] + w["height"] for w in line)
        text = " ".join(w["text"] for w in line)
        conf = sum(w["conf"] for w in line) / len(line)
        line_objs.append({"text": text, "conf": conf, "bbox": [l, t, r, b]})
    line_objs.sort(key=lambda x: x["bbox"][1])
    # 2. merge lines into blocks when horizontally overlapping and vertically close
    blocks: list[dict] = []
    for lo in line_objs:
        merged = False
        for block in blocks:
            bl = block["bbox"]
            line_h = bl[3] - bl[1]
            gap = lo["bbox"][1] - bl[3]
            overlap = min(bl[2], lo["bbox"][2]) - max(bl[0], lo["bbox"][0])
            if gap <= max(40, line_h * 0.9) and overlap > 0:
                block["bbox"] = [min(bl[0], lo["bbox"][0]), bl[1], max(bl[2], lo["bbox"][2]), lo["bbox"][3]]
                block["text"] = block["text"] + " " + lo["text"]
                block["conf"] = (block["conf"] + lo["conf"]) / 2
                merged = True
                break
        if not merged:
            blocks.append({"text": lo["text"], "conf": lo["conf"], "bbox": list(lo["bbox"])})
    return blocks


def _similar(a: str, b: str) -> float:
    a, b = _norm_text(a), _norm_text(b)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    return SequenceMatcher(None, a, b).ratio()


def group_blocks_into_cards(frame_blocks: list[tuple[float, list[dict]]], step: float) -> list[Card]:
    """Track blocks across frames; a card is a continuous run of the same block."""
    open_cards: list[dict] = []  # {"text","first","last","conf","bbox","best_conf","best_bbox"}
    done: list[dict] = []

    def close(card: dict) -> None:
        done.append(card)

    for ts, blocks in frame_blocks:
        matched_idx: set[int] = set()
        for card in open_cards:
            best_i, best_sim = -1, 0.0
            for i, b in enumerate(blocks):
                if i in matched_idx:
                    continue
                sim = _similar(card["text"], b["text"])
                if sim > best_sim:
                    best_sim, best_i = sim, i
            if best_i >= 0 and best_sim >= 0.72:
                b = blocks[best_i]
                matched_idx.add(best_i)
                card["last"] = ts
                card["conf_sum"] += b["conf"]
                card["conf_n"] += 1
                card["bbox"] = [
                    min(card["bbox"][0], b["bbox"][0]), min(card["bbox"][1], b["bbox"][1]),
                    max(card["bbox"][2], b["bbox"][2]), max(card["bbox"][3], b["bbox"][3]),
                ]
                if b["conf"] > card["best_conf"]:
                    card["best_conf"] = b["conf"]
                    card["best_bbox"] = list(b["bbox"])
                    card["best_text"] = b["text"]
                    card["best_ts"] = ts
                card["missed"] = 0
            else:
                card["missed"] += 1
                if card["missed"] > MAX_GAP_FRAMES:
                    close(card)
        open_cards = [c for c in open_cards if c["missed"] <= MAX_GAP_FRAMES]
        for i, b in enumerate(blocks):
            if i in matched_idx:
                continue
            open_cards.append({
                "text": b["text"], "first": ts, "last": ts,
                "conf_sum": b["conf"], "conf_n": 1, "bbox": list(b["bbox"]),
                "best_conf": b["conf"], "best_bbox": list(b["bbox"]),
                "best_text": b["text"], "best_ts": ts, "missed": 0,
            })
    for card in open_cards:
        close(card)

    cards: list[Card] = []
    for i, c in enumerate(done):
        text = c["best_text"]
        wc = len(text.split())
        dwell = round((c["last"] - c["first"]) + step, 3)
        cards.append(Card(
            card_id=f"card-{i + 1:03d}",
            text=text,
            word_count=wc,
            first_seen_seconds=round(c["first"], 3),
            last_seen_seconds=round(c["last"], 3),
            dwell_seconds=dwell,
            required_seconds=round(required_dwell(wc), 2),
            bounding_box=c["best_bbox"],
            ocr_confidence=round(c["conf_sum"] / max(1, c["conf_n"]), 1),
            evidence_seconds=round((c["first"] + c["last"]) / 2, 3),
        ))
    return cards


def crop_survival_for_card(card: Card, frame_width: int, frame_height: int) -> dict[str, bool]:
    """Test whether the card's text survives each platform crop ratio.

    Crop window is the centred window of the target ratio over the frame,
    then platform interface zones (top / bottom / right) are excluded.
    """
    left, top, right, bottom = card.bounding_box
    results: dict[str, bool] = {}
    for name, ratio in CROP_RATIOS.items():
        crop_w = frame_height * ratio
        crop_left = (frame_width - crop_w) / 2
        crop_right = crop_left + crop_w
        top_zone, bottom_zone, right_zone = CROP_UI_ZONES[name]
        safe_left = crop_left
        safe_right = crop_right - crop_w * right_zone
        safe_top = frame_height * top_zone
        safe_bottom = frame_height * (1 - bottom_zone)
        fits = (left >= safe_left - 2 and right <= safe_right + 2
                and top >= safe_top - 2 and bottom <= safe_bottom + 2)
        results[name] = bool(fits)
    return results


def _luminance_from_hist(hist: list[int], pct: float) -> float:
    total = sum(hist)
    if not total:
        return 0.0
    target = total * pct
    acc = 0
    for v, n in enumerate(hist):
        acc += n
        if acc >= target:
            c = v / 255.0
            lin = c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
            return lin
    return 0.0


def contrast_for_frame(png_path: Path, bbox: list[float]) -> Optional[float]:
    """Measured contrast ratio between text and the pixels behind it.

    Percentile approach on the luminance histogram inside the text block's
    bounding box: brightest 8 percent treated as text, median as background
    (or inverted for dark text on light background). Real pixels only.
    """
    try:
        img = Image.open(png_path).convert("L")
    except Exception:
        return None
    w, h = img.size
    l, t, r, b = [int(round(v)) for v in bbox]
    l, t = max(0, l), max(0, t)
    r, b = min(w, r + 2), min(h, b + 2)
    if r - l < 4 or b - t < 4:
        return None
    crop = img.crop((l, t, r, b))
    hist = crop.histogram()
    bg = _luminance_from_hist(hist, 0.50)
    p93 = _luminance_from_hist(hist, 0.93)
    p07 = _luminance_from_hist(hist, 0.07)
    if (p93 - bg) >= (bg - p07):
        fg = p93
    else:
        fg = p07
    lighter, darker = max(fg, bg), min(fg, bg)
    return round((lighter + 0.05) / (darker + 0.05), 2)


def contrast_min_over_hold(frames: list[tuple[float, Path]], card: Card) -> Optional[float]:
    """Minimum measured contrast across every frame the card is held."""
    lo = card.first_seen_seconds - 0.06
    hi = card.last_seen_seconds + 0.06
    ratios: list[float] = []
    for ts, png in frames:
        if lo <= ts <= hi:
            r = contrast_for_frame(png, card.bounding_box)
            if r is not None:
                ratios.append(r)
    if not ratios:
        return None
    return min(ratios)


def analyse_film(path: Path, step: float = FRAME_STEP_SECONDS, keep_dir: Optional[Path] = None) -> CheckResult:
    """Run the full deterministic pipeline on one film file."""
    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        return CheckResult(film_name=path.name, duration_seconds=0, width=0, height=0,
                           fps=0, unreadable=True,
                           error=f"Unsupported format {path.suffix}. Drop MP4, MOV, M4V, AVI or MKV.")
    try:
        info = ffprobe_film(path)
    except Exception as exc:
        return CheckResult(film_name=path.name, duration_seconds=0, width=0, height=0,
                           fps=0, unreadable=True, error=f"Film unreadable: {exc}")
    if not info["width"] or not info["height"] or not info["duration"]:
        return CheckResult(film_name=path.name, duration_seconds=0, width=0, height=0,
                           fps=0, unreadable=True, error="Film unreadable: no video stream found.")
    with tempfile.TemporaryDirectory() as td:
        frames = extract_frames(path, Path(td), every_seconds=step)
        if not frames:
            return CheckResult(film_name=path.name, duration_seconds=info["duration"],
                               width=info["width"], height=info["height"], fps=info["fps"],
                               unreadable=True, error="Film unreadable: no frames could be extracted.")
        frame_blocks: list[tuple[float, list[dict]]] = []
        for ts, png in frames:
            words = ocr_frame(png)
            frame_blocks.append((ts, cluster_words_into_blocks(words)))
        cards = group_blocks_into_cards(frame_blocks, step)
        for card in cards:
            card.crop_survival = crop_survival_for_card(card, info["width"], info["height"])
            card.contrast_min = contrast_min_over_hold(frames, card)
        if keep_dir is not None:
            keep_dir.mkdir(parents=True, exist_ok=True)
            for card in cards:
                # copy the evidence frame nearest the card midpoint
                nearest = min(frames, key=lambda f: abs(f[0] - card.evidence_seconds))
                Image.open(nearest[1]).convert("RGB").save(keep_dir / f"{card.card_id}.jpg", quality=82)
    return CheckResult(film_name=path.name, duration_seconds=round(info["duration"], 2),
                       width=info["width"], height=info["height"], fps=round(info["fps"], 2), cards=cards)
