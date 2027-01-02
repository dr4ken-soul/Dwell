#!/usr/bin/env python3
"""Compute WCAG contrast ratios from the actual CSS theme tokens."""
import re
from pathlib import Path

def lum(hexs):
    hexs = hexs.lstrip("#")
    r, g, b = (int(hexs[i:i+2], 16)/255 for i in (0, 2, 4))
    def f(c):
        return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r) + 0.7152*f(g) + 0.0722*f(b)

def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi+0.05)/(lo+0.05)

css = (Path(__file__).resolve().parent.parent / "web" / "bench.css").read_text()

# Find color token definitions per theme block by tracking brace depth
# and media scope. Simple approach: match each <hex> token and its name,
# decide theme by whether the nearest media(...light) is open.
light_scope = 0
depth = 0
dark_tokens = {}
light_tokens = {}
for m in re.finditer(r"(@media[^{]*|[{}\[\]])|--([\w-]+):\s*#([0-9A-Fa-f]{6})", css):
    if m.group(1):
        seg = m.group(1).strip()
        if seg.startswith("@media") and "light" in seg:
            light_scope = 1
        elif seg == "{" or seg == "[":
            depth += 1
        elif seg == "}" or seg == "]":
            depth -= 1
            if depth == 0 and light_scope:
                light_scope = 0
    elif m.group(2):
        name, val = m.group(2), "#" + m.group(3)
        (light_tokens if light_scope else dark_tokens)[name] = val

for theme, tokens in (("DARK (default)", dark_tokens), ("LIGHT", light_tokens)):
    print(f"\n=== {theme} ===")
    pairs = [
        ("text on surface", tokens["text"], tokens["surface"]),
        ("text on raised", tokens["text"], tokens["surface-raised"]),
        ("muted on surface", tokens["text-muted"], tokens["surface"]),
        ("muted on raised", tokens["text-muted"], tokens["surface-raised"]),
        ("accent on surface", tokens["accent"], tokens["surface"]),
        ("accent-ink on accent", tokens["accent-ink"], tokens["accent"]),
        ("pass text on surface", tokens["status-pass-text"], tokens["surface"]),
        ("caution text on surface", tokens["status-caution-text"], tokens["surface"]),
        ("fail text on surface", tokens["status-fail-text"], tokens["surface"]),
        ("uncertain text on surface", tokens["status-uncertain-text"], tokens["surface"]),
    ]
    for label, a, b in pairs:
        try:
            r = ratio(a, b)
        except KeyError:
            print(f"{label:26s} MISSING TOKEN")
            continue
        note = "AA" if r >= 4.5 else ("LG/AA-large" if r >= 3.0 else "FAIL")
        print(f"{label:26s} {a} on {b} = {r:5.2f}:1  {note}")
