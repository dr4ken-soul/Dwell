# Dwell

A personal agent that checks rendered motion films frame by frame for burned-in text reading time and crop safety. Drop your film in Box and Dwell proves every word can be read before your client sees it.

## How it works

1. **Drop** your exported film into a watched Box folder
2. **Dwell measures** every frame: reading time (0.4s + 0.35s per word), crop survival (9:16, 1:1, 4:5), and contrast (3:1 minimum)
3. **Get verdicts** with failing cards first, each showing measured dwell, required dwell, and the exact fix

## Architecture

- **Agent**: Runs on a Fly.io Sprite, processes films using FFmpeg (frames) + Tesseract OCR (text), produces measurements only
- **Box Connector**: Watches intake folder, downloads films, writes reports back
- **Groq Connector**: Provides conversation answers and fix summaries (wording only, never measurements)
- **Web Bench**: Static HTML/CSS/JS served by the Sprite, shows verdicts and allows re-checks

## Repository structure

- `agent/` - Agent code: intake watcher, measurement pipeline (FFmpeg/Tesseract), verdict logic, SQLite store
- `server.py` - HTTP server serving bench, history, setup pages and API endpoints
- `web/` - Vanilla HTML/CSS/JS for the bench interface
- `sample/` - Labelled sample film with planted faults (dwell-bench demo)
- `scripts/` - Build tools for sample data and film generation

## Running locally

```bash
python3 -m venv .venv
.venv/bin/pip install Pillow
.venv/bin/python3 server.py
```

Visit http://localhost:8080

## Testing

```bash
.venv/bin/python3 tests/test_acceptance.py   # Measurement truth tests
.venv/bin/python3 tests/test_protection.py   # Duplicate drop, unreadable, connector tests
```

## Credentials

The code requires three credentials entered through secure setup routes:

1. **Fly.io**: For hosting the Sprite agent
2. **Box**: For film intake and report write-back (uses connector gateway)
3. **Groq**: For conversation answers (api.groq.com, openai/gpt-oss-120b model)

Owner surfaces (history, setup, re-check) are protected by an `OWNER_TOKEN` generated with:
```bash
openssl rand -hex 24
```

## Sample film

The sample film demonstrates all four planted faults:
- Fast card (fail): "Your film is ready" held 1.2s (needs 1.8s)
- Caution card: "Close to the edge" held 1.5s (needs 1.8s)
- Crop fail: "Shipping Thursday" at left edge, cut off in 9:16/1:1/4:5
- Contrast fail: "Read me if you can" on grey text, 2.5:1 contrast

Run the acceptance test to verify:
```bash
.venv/bin/python3 tests/test_acceptance.py
```

## Live demo

- Fly Sprite (agent + bench): https://dwell-cax6h.sprites.app
- Vercel frontend: https://dwell-bench.vercel.app

## Submission pack

See SUBMISSION.md for the judge demo URL, code link, demo post draft, short
description and final checklist. Research, texture licence and measured
contrast records live in RESEARCH.md, TEXTURE_LICENCE.md and CONTRAST_LOG.md.

## Contributing

All code commits as Paul (dr4ken-soul), no AI signatures.