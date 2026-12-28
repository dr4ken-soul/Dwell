# Dwell: agent instructions

Approved by Paul on 2026-12-28. Implementation is held until Paul gives his
explicit authorisation. This file authorises no application code, packages,
accounts or service connections by itself. Until Paul says build, read and
plan only.

## What the product is

Dwell is a personal agent on a Fly.io Sprite that checks rendered motion films
frame by frame for burned-in text reading time and crop safety. The owner drops
an exported film into a Box folder. Dwell reads the film through the Box
connector, extracts frames, OCRs the burned-in text from the actual pixels,
measures how long each text card stays readable, tests 9:16, 1:1 and 4:5 crops
against the 16:9 master, and serves a web bench report from the Sprite. The
report link and a summary file are written back into the Box folder. Promise:
prove every word in your film can be read, before your client sees it.

Primary user: motion designers shipping launch films, Paul as user zero.
Supporting readers: the client and Hack-mas judges on a no-login share link.
Hack-mas deadline: submission before midnight PST 1 Jan 2027, 09:00 Lagos
2 Jan 2027. Reading time rule: required dwell equals 0.4 seconds plus 0.35
seconds per word. Pass at or above required, caution within 20 percent below,
fail beyond that.

## Read these before touching anything

Read these completely, in order, before any design or code work:

1. FRONTEND_SPEC.md, the approved frontend specification.
2. APP_BLUEPRINT.md, the approved application blueprint.
3. BUILD_GUIDE.md, the build sequence, test matrix and submission checklist.

Gates 0 to 9 are closed and approved by Paul, and his approved gate decisions
are recorded across these documents and this file. Do not reopen a closed
gate or silently change a decision. Where these files mark an item proposed,
undecided or deferred, treat it as exactly that. Never present a proposed
value as approved, and never invent a decision Paul has not made. If
documents conflict, Paul's approved gate decisions as recorded in these
documents govern, and Paul's latest instruction wins over every file. When
Paul is offered options on any future decision, present the full catalogue of
real options with honest gaps named, never a shortlist dressed as the menu.

## Truth rules, never break

- Measurements come from deterministic frame and OCR logic only: FFmpeg frame
  extraction, Tesseract OCR with bounding boxes and confidence, dwell and crop
  maths in code. A model never produces a measurement, a verdict or a number.
- Low OCR confidence means uncertain, never fail. Show the frame, say Dwell
  could not read the card with confidence, and let the owner judge. Never
  invent a reading.
- Sample data is labelled sample everywhere it appears, including the planted
  fault demo film, its check, its frames and its readouts.
- No invented metrics, logos, testimonials, usage counts, customer names or
  product claims. If a number is not measured or approved, it does not appear.
- Real frames only. Never generated UI, never a generated film frame, never
  fake interface text in an image. Bench captures are authentic once built and
  labelled prototype before that.
- Interface text is always real and selectable, never baked into an image.
- No em dashes anywhere: not in interface copy, not in documents, not in code
  comments, not in commit messages.
- British English in all writing.
- Report honestly what is verified, what is blocked and what is only planned.
  Never claim a live integration, a test or a reading that did not happen.

## Privacy and secrets

- Box and Gemini credentials live in the Sprites connector gateway, off the
  Sprite. Keys are entered through secure routes only. Never ask for a key,
  password or code in chat. Never put a secret in the repository, in frontend
  source, in a document or in a log.
- The film is processed on the Sprite and forgotten after processing. Check
  history, findings, frame evidence and conversation messages are kept with
  the check and deleted when the owner deletes the check.
- Client films and their extracted text are sensitive. Treat film names, card
  text and frames as private owner data.
- Owner surfaces, history, setup and re-check, are protected by a private
  owner link with a secret token only Paul holds. Never expose the token in a
  share link, a screenshot or a demo post.
- Share links are read-only, one report each, no login, no expiry during the
  hackathon, revocable by the owner from history. Share readers may use the
  conversation. A share link never reaches history, setup or re-check.
- Dwell never edits the film, never deletes anything in Box and never sends
  anything to anyone. The only external write is the report and summary back
  into the owner's Box folder, idempotent per check.
- No analytics, no tracking, no reader accounts, no payments.

## Design rules, short form

Full detail lives in FRONTEND_SPEC.md. The short form every change must obey:

- Direction: instrument bench. A measurement instrument for motion typography.
- Dials: DESIGN_VARIANCE 6, MOTION_INTENSITY 4, VISUAL_DENSITY 8.
- Recognisable feature: readout rails framing every frame, identifying Dwell
  in monochrome with no imagery. One selected finding drives frame, crop
  previews, dwell readouts, reel position, conversation context and URL
  together. No stale combination is ever visible.
- Navigation: floating toolbar on the landing page, contextual navigation in
  the bench. Ordinary links, predictable back, refresh and direct links.
- Hero: scroll-led frame scrub over exact sample frames, verdict updating
  beside the current frame, poster and reduced-motion stepped alternative.
- Sections: feature sequence with changing anchor plus layered story. Footer:
  contained artwork closing with a real film frame. Interior: gesture-led
  reel, findings rail, conversation tied to the exact finding, crop tabs,
  phone finding bottom sheet.
- Aesthetic: industrial utilitarian plus cinematic. Restrained palette, one
  signal accent, status always colour plus word plus icon, never colour alone.
  Space Grotesk display, Inter body, JetBrains Mono numerals. Hairline
  borders, square frame and readout corners.
- Backgrounds: hybrid premium. Hero scroll-scrubbed real frames with
  atmospheric gradient and fine real texture, coded grid over texture in how
  it works, solid anchor surface in what it checks, layered frames with glow
  in sample verdict, contained artwork with texture surround in the footer,
  solid instrument surfaces in the app. Texture licence recorded per asset.
  No stock illustration, no generated imagery, no decorative video, no 3D.
- Brand: typographic wordmark only, D favicon, no invented logo mark. The
  name Dwell is approved; an unrelated Bible audio app shares the name, so
  never imply affiliation with it. Hand-authored inline SVG icons, one
  family, one stroke weight.
- Mockup: real device showcase only, authentic bench capture in a device
  frame with flat screenshot fallback, labelled prototype until captures are
  authentic. Never generated screen content.
- Surfaces: spacing scale 4, 8, 12, 16, 24, 32, 48, 64; bench dense,
  landing calmer; small panel radius, elevation only for floating toolbar,
  sheet and dialog; single z-index map; light theme included with the same
  tokens remapped. Routes are landing, bench, history and setup. Plain link
  footer inside the app.
- Reachable states only: waiting for a film, analysing, verdict ready,
  uncertain card, film unreadable, connector failure, conversation
  unavailable, empty history, share link copied, setup incomplete, setup
  complete. Re-checking a film asks once. Conversation text and history
  filters survive refresh.
- Accessibility: WCAG 2.2 AA target. Keyboard equivalent for every gesture,
  visible focus everywhere, pinch zoom enabled, minimum viewport 360 CSS
  pixels checked at 320. Reduced motion keeps every state change and removes
  decorative movement. Readouts and verdict words never animate.

## Deferred until authorisation: rules governing each item

These five items are approved in principle and deferred only because Paul
held implementation. None starts before his explicit authorisation. Full
what, where, how and acceptance detail is in BUILD_GUIDE.md section 1.7.

- Reference research: instrument and measurement interface references from
  discovery sources only, Pinterest, Behance, Mobbin, Landdding, Motion In
  Design, Wonderlist, Footer.design and Backgrounds Supply. Discovery gives
  no asset rights. Every kept reference records source, what to learn, what
  not to copy and how the result is checked side by side at full size. Combo,
  not copy: anatomy from real examples, identity always Dwell's own.
- Texture selection with licence record: fine real texture for the hybrid
  premium backgrounds, sourced from licensed libraries such as Unsplash or
  Pexels, licence checked per asset for the actual use and recorded with
  source, licence, author where required and date. Never generated filler,
  stock placeholder or unlicensed material. If no suitable licensed texture
  exists, use the solid surface and gradient fallback and say so plainly.
- Sample film production: a premium rendered motion film with planted
  faults, labelled sample everywhere, used in the hero scrub, sample verdict,
  bench demo and submission video. Faults are deliberate and known, so
  verdicts can be checked against planted timings. Never present it as client
  work or real usage.
- Measured contrast ratios: token contrast is measured, not assumed, in both
  dark and light themes, including text over film frames and texture.
  Ratios are recorded as evidence. A failing pair is fixed in the token or
  surface, never explained away.
- Repo and account creation: public repo dr4ken-soul/Dwell on main, commits
  as Paul; Fly, Box and Gemini free accounts each on Paul's explicit go, no
  card, no spend, keys through secure routes into the connector gateway.
  The Fly $1 credit window starts at signup, so timing protects the
  deadline. Nothing is created early to get ahead.

## Mandated tools

- Python 3.12 standard library for the agent, the web server and SQLite check
  history. No framework, no extra runtime dependency without Paul's approval.
- FFmpeg and ffprobe 9.1 for frame extraction, duration and crop simulation.
- Tesseract 5.3.4 for OCR of burned-in text with bounding boxes and confidence.
- Box connector for intake watching, film download and report write-back.
  Credential held by the connector gateway, never on the Sprite.
- Gemini connector for conversation answers and plain-language fix summaries
  only. Conversation cites measured values and never changes a verdict.
- Build and visual QA: build every surface from FRONTEND_SPEC.md and
  APP_BLUEPRINT.md, screenshot each route and reachable state at 320, 360,
  tablet and desktop widths in both themes, compare against the spec, and
  iterate until the acceptance criteria pass.
- Fonts Space Grotesk, Inter and JetBrains Mono, open licence, self-hosted.

No other runtime dependency, component registry, agent skill or MCP server is
approved. Anything new needs Paul's approval first, with task, licence, cost
and security stated.

## Code rules

- Vanilla web: hand-built HTML, CSS and JavaScript served by the Sprite.
  Styling through CSS custom properties carrying the approved tokens. No
  build step.
- Motion through native CSS transitions and WAAPI. One timeline owner per
  property, interruptible, offscreen pausing, reduced-motion paths.
- Responsive web app plus Sprite agent, not native. Never claim native
  conventions, never trap page scroll, never hide navigation.
- Commits as Paul, under his identity, never showing as an AI agent. Public
  repo dr4ken-soul/Dwell, branch main, created only after authorisation.
- No card, no spend, free tiers only. Fly runs on the $1 no-card credit
  window with light sleeping use. Never add a payment method.
- Nothing is installed, connected or created without Paul's explicit
  authorisation. Account creation needs his explicit go each time, inside the
  credit and deadline window.
- Failure behaviour is specified, not improvised: named errors, retry with
  duplicate protection, no fake percentages, leaving the page never cancels
  analysis, superseded reports stay dated in history.

## Complete implementation rule

This rule applies only after Paul approves the specifications and explicitly
authorises a complete build. It does not override the gate workflow, and
implementation is currently held until Paul gives that authorisation.

Whenever Paul says "build completely," it means implementing everything from
beginning to end: every requested feature, function, integration,
configuration and deployment. This includes actual live integrations, not
just local implementations, mockups or partial builds.

Nothing should be skipped, postponed or left unfinished. Complete the
implementation, run all possible tests, verify functionality and fix any
issues found.

The only acceptable remaining steps are providing .env credentials or
secrets that require Paul's input, final live testing or confirmation
that requires Paul's participation, and Paul approving the exact public
demo post wording before anything posts in his name.

Never claim a task is complete while any implementation remains unfinished.
If genuinely blocked by an external dependency or permission, clearly
explain the blocker and what is needed.

Definition of done: everything requested is fully built, integrated both
locally and live, configured and verified, with nothing outstanding except
the explicitly permitted steps above.

Any agent reading this file must follow this rule as a command when Paul says
"build completely," within the approval boundary stated above.
