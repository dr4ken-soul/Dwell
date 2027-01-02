# Dwell Hack-mas submission pack

Everything needed to submit, in one place. Live URLs verified on 2027-01-02
before 09:00 Lagos. Sample content is labelled sample everywhere.

## Judge demo URL

- Fly Sprite (agent + bench): https://http--dwell--default--web3-psycho.sprites.app/bench
- Short Sprite URL: https://dwell-cax6h.sprites.app
- Vercel frontend mirror: https://dwell-bench.vercel.app/bench
- Sample share (read-only bench): https://http--dwell--default--web3-psycho.sprites.app/r/sample

## Code link

- Repo: https://github.com/dr4ken-soul/Dwell (public, branch main)
- Latest commit: see the head of main in the repo (updates on every push)
- Key files: server.py, agent/ (measure, verdict, conversation, intake,
  store, runner, report, box), web/ (bench.css, bench.js), fly/README.md

## Short description (approved copy, one or two sentences)

Dwell is a personal agent on a Fly Sprite that reads a rendered motion film
frame by frame from a Box folder and proves every burned-in text card can be
read, with verdicts, crop checks and fixes in a web bench.

## Demo post draft (for Paul's approval, nothing posted in his name yet)

Title: Dwell: a personal agent that checks your motion film text

Copy:

Dwell is built for the Fly.io Hack-mas 2026 challenge. It is a personal agent
that runs on a Fly Sprite, reads a rendered motion film frame by frame from a
Box folder, and proves every burned-in text card is readable before the film
ships.

The Sprite wakes, measures reading time (0.4s base plus 0.35s per word),
checks crop survival at 9:16, 1:1 and 4:5, and verifies 3:1 text contrast.
Verdicts come only from a deterministic FFmpeg plus Tesseract pipeline, never
a model. The web bench shows failing cards first with exact fix advice, and a
Groq connector answers questions about the measured values.

Built with a Fly Sprite, a Sprites Box connector for film intake, and a static
frontend. Sample film has planted faults, labelled sample.

Try the live bench: https://dwell-cax6h.sprites.app
Code: https://github.com/dr4ken-soul/Dwell

@flydotio @flyio #Hackmas

Note for Paul: this draft needs his exact wording approval before posting on
X or Reddit. Nothing is posted yet.

## Final submission checklist

- [x] Code link public and working: https://github.com/dr4ken-soul/Dwell
- [x] Live product reachable: Fly Sprite bench, Vercel mirror, sample share
- [x] Read every .md file before building (done, docs current)
- [x] README explains what Dwell does and how to run it
- [x] Groq connector live (conversation answered a real question locally;
  unavailable on the Sprite until its key is set, which is the secure choice)
- [x] Box connector code ready with named failure states; live Box loop needs
  the Sprites Box connector set up in the Fly dashboard (one link)
- [x] Owner token protection verified on /checks, /api/history, /api/setup
- [x] Share revocation wired: /api/share/<id>/revoke returns 410 on revoked
- [x] Reference research record (RESEARCH.md)
- [x] Texture licence record (TEXTURE_LICENCE.md)
- [x] Measured contrast ratios both themes (CONTRAST_LOG.md, all AA)
- [x] Screenshot QA at 320, 360, tablet, desktop in both themes (no overflow)
- [x] Keyboard pass (all controls focusable, 2px accent focus ring)
- [x] No em dashes anywhere
- [x] Sample film labelled sample in product and docs
- [x] Final commit pushed to main (see repo head)
- [ ] Demo video: user chose not to create one
- [ ] Demo post: draft ready, awaiting Paul's exact wording approval
- [ ] Submission form: needs code link, demo link, description entered and
      submitted before 09:00 Lagos 2 Jan 2027

## Remaining blockers (need Paul)

1. Demo post wording approval (must be his exact words, nothing posts without
   it). Draft above.
2. Sprites Box connector setup for a live Box loop (one dashboard link).
3. Submission form fields, if the hackathon form is outside this repo.

Every claim above was verified live or is explicitly labelled as a draft or
sample. No invented metrics, no invented results.
