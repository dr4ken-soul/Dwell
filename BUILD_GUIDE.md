# Dwell: Build Guide

Approved by Paul on 2026-12-28, together with FRONTEND_SPEC.md and
APP_BLUEPRINT.md. Gates 0 to 9 are complete on the document side. Paul held
implementation on 2026-12-28 with the words "not yet, hold implementation".
Nothing in this guide authorises work by itself. Implementation resumes only
on Paul's explicit authorisation, given separately from document approval.

Deadline: Hack-mas submission before midnight PST 1 Jan 2027, which is 09:00
Lagos time on 2 Jan 2027. Every step in this guide is planned backwards from
that deadline, and the Fly credit window is planned around it, not spent
before it.

Product in one line: Dwell is a personal agent on a Fly.io Sprite that checks
rendered motion films frame by frame for burned-in text reading time and crop
safety, with Box connector intake and a web bench report served by the Sprite.
Promise, approved at Gate 0: prove every word in your film can be read, before
your client sees it.

## 0. Complete implementation rule

This rule is a command. It applies only after Paul has approved the completed
specifications and explicitly authorised a complete build. It does not
override the gate workflow, and it authorises nothing by itself.

Whenever Paul says "build completely", it means implementing everything from
beginning to end: every requested feature, function, integration,
configuration and deployment. This includes actual live integrations, not just
local implementations, mockups or partial builds.

Nothing should be skipped, postponed or left unfinished. Complete the
implementation, run all possible tests, verify functionality and fix any
issues found.

The only acceptable remaining steps are providing .env credentials or secrets
that require Paul's input, and final live testing or confirmation that
requires Paul's participation.

Never claim a task is complete while any implementation remains unfinished. If
genuinely blocked by an external dependency or permission, clearly explain the
blocker and what is needed.

Definition of done: everything requested is fully built, integrated both
locally and live, configured and verified, with nothing outstanding except the
explicitly permitted steps above.

For Dwell, the permitted remaining steps are named in advance so they are
never used as an excuse for unfinished work: entering credentials through
secure cards when Fly, Box or Gemini accounts need them; final live testing
with Paul; and Paul approving the exact public demo post wording before
anything posts in his name. Everything else, including live Box intake, live
Sprite deployment, live share links and live conversation, must be built,
integrated and verified by the agent.

## 1. Before writing code

Do these in order. Do not write application code, install packages, create
accounts or connect services until Paul's explicit authorisation exists and
the step that needs each item is reached.

### 1.1 Read the governing documents

Read these completely, in chunks of 150 lines or fewer, before touching
anything:

- FRONTEND_SPEC.md: tokens, type, layout per route, copy, motion values,
  responsive behaviour, accessibility, asset briefs, acceptance criteria.
- APP_BLUEPRINT.md: system boundary, routes, flows, state model, data model,
  integrations, privacy, dependencies, lifecycle, implementation sequence.
- CLAUDE.md: the truth rules, privacy rules and design rules in short form.
  Paul's approved gate decisions, Gates 0 to 9 all closed on 2026-12-28, are
  recorded across these documents. Where CLAUDE.md and the spec or blueprint
  appear to conflict, the spec and blueprint govern detail, Paul's approved
  gate decisions as recorded in these documents govern intent, and Paul's
  latest instruction governs everything.

If any document is missing or unreadable, stop, name it, and ask Paul. Do not
reconstruct it from memory.

### 1.2 Reference research

Approved at Gate 7: RAJIN researches instrument and measurement interface
references from discovery sources such as Pinterest, Behance, Mobbin,
Landdding, Motion In Design, Wonderlist, Footer.design and Backgrounds
Supply. These sources are discovery only. No asset rights are inferred from a
screenshot or a saved reference.

For every reference kept, record in the project notes:

- Source: accessible filename or URL, and date accessed.
- What to learn: the specific layer, such as hierarchy, readout density,
  rail composition, timeline treatment or state presentation.
- What not to copy: branding, copy, exact colours, layout identity, assets.
- Check method: how the finished Dwell surface will be compared side by side
  against the reference at full size before review.

Real examples are measured, not guessed. Any known real-world object or UI
element, including the prompt-style conversation input, crop tab set, finding
row and floating toolbar, is designed from measured anatomy of real examples
combined with Dwell's own colours, type, copy and identity. Combo, not copy.

Exit check: reference record exists, each entry has source, learn, not-copy
and check method, and no reference asset is used as product material.

### 1.3 Licensed texture

Approved at Gate 7: hybrid premium backgrounds use fine real texture behind
the hero and footer, coded grid over texture in how it works, solid anchor
surface in what it checks, layered frames with glow in sample verdict, and
contained artwork with texture surround in the footer.

- Source real premium texture from licensed libraries such as Unsplash or
  Pexels. Check the licence per asset for the actual use, and record source,
  licence, author where required, and date in the project notes.
- Never hardcode placeholder boxes, stock filler or generated images. If a
  suitable licensed texture cannot be found, the fallback is the solid
  surface and gradient treatment already specified. State that plainly rather
  than substituting generated material.
- Optimise the texture to rendered size, keep it quiet and copy-safe, and
  confirm text contrast over it in both themes.

Exit check: texture file selected with licence recorded, or the solid
fallback decision recorded with the reason.

### 1.4 Build from the spec, screenshot QA against it

FRONTEND_SPEC.md and APP_BLUEPRINT.md are the design and system truth. Build
every surface directly from them: tokens, spacing, type roles, copy, layout
per route, motion values, states and acceptance criteria are already
specified there. No separate design stage sits between the documents and the
build.

Build and check these surfaces, at desktop and phone widths:

- Landing: floating toolbar, scroll-led frame scrub hero with readout rails,
  how it works layered story, what it checks feature sequence with changing
  anchor, sample verdict layered story with real device showcase, contained
  artwork footer.
- Bench: contextual toolbar, frame with crop overlay and readout rails,
  findings rail, gesture reel, crop tabs, conversation workspace, analysing
  state, verdict ready state, uncertain card state, connector failure state.
- History: browse to detail list, empty state, filters, superseded report.
- Setup: guided steps with progress, back, incomplete and complete states.
- Share bench: read-only bench as client and judges see it.
- Phone finding sheet and mobile navigation disclosure, with the specified
  focus and close behaviour.
- Light and dark themes for bench and report reading.

Tokens in code must match FRONTEND_SPEC.md section 4 exactly. Type roles are
Space Grotesk display, Inter body, JetBrains Mono numerals. Icons are
hand-authored inline SVG, one family, one stroke weight. Wordmark is
typographic only, with the D favicon treatment. No invented logo mark.

Screenshot QA is the visual gate. Screenshot every route and reachable state
at 320, 360, tablet and desktop widths in both themes, compare each
screenshot against the spec and the reference record at full size, fix every
difference, and iterate until the acceptance criteria in section 3 pass.

Exit check: screenshots exist for every route and reachable state at all
four widths in both themes, each checked against the spec, and any
difference is either fixed in the build or raised with Paul before review.

### 1.5 Accounts: Fly, Box, Gemini

Plan-approved only. Each account needs Paul's explicit go at implementation
time. No card anywhere. No spend. Keys are entered through secure routes,
never in chat, never in source files, never on the Sprite filesystem.

- Fly.io: Free plan, no card, one-time $1 credit expiring after 7 days, up to
  3 Sprites. The credit window starts at signup, so account creation is timed
  to protect the submission window. A light sleeping Sprite is the plan. Do
  not add Grey or Bybit. With a card, exceeding $5 monthly usage moves the
  organisation to paid billing for the whole month, and Paul has not approved
  that risk or any spend.
- Box: Free Developer plan, 10 GB storage, 10,000 API calls a month, $0
  within limits. The watched intake folder and report archive live here. The
  Sprites Box connector holds the credential off the Sprite.
- Gemini: free tier through the Sprites Gemini connector, key held off the
  Sprite, used for conversation answers and plain-language fix summaries
  only. Gemini never produces measurements or verdicts.

Account verification may ask Paul for steps only he can complete. Those steps
are permitted remaining steps under section 0. Everything around them,
connector configuration, folder setup, key placement through secure routes
and live verification, is agent work.

Exit check: Sprite exists and wakes on request, Box folder is linked through
the connector with a test file listed, downloaded and written back, Gemini
connector answers a test prompt, and no credential exists in the repo, chat
or Sprite filesystem.

### 1.6 Repository

New public GitHub repo dr4ken-soul/Dwell, branch main, created only after
Paul's authorisation. Commits are made as Paul, under his identity, never
showing as RAJIN or any AI. Public because Hack-mas submission needs a code
link judges can open.

The repo holds FRONTEND_SPEC.md, APP_BLUEPRINT.md, CLAUDE.md and
BUILD_GUIDE.md alongside the code, so the approved decisions travel with the
build. Secrets never enter the repo. Sample data is labelled sample in the
repo exactly as it is in the product.

Exit check: repo is public on main, documents are present and current, and
the first commit is authored as Paul.

### 1.7 Deferred until authorisation: the five items explained

Paul approved all five items in principle at Gates 7 to 9 and deferred them
only by holding implementation on 2026-12-28. None of them starts before his
explicit authorisation. Each item below states what it is, where it is used,
how it is done and how it is accepted. Sections 1.2 to 1.6 carry the working
detail; this section is the single clear list so nothing is hidden inside
the word deferred.

1. Reference research. What: study of real instrument and measurement
   interfaces so Dwell is designed from measured anatomy, not guessed
   shapes. Where used: building the bench, readout rails, findings
   rows, crop tabs, conversation input and floating toolbar from the spec,
   and the screenshot QA check against the spec before review. How: discovery sources only, Pinterest,
   Behance, Mobbin, Landdding, Motion In Design, Wonderlist, Footer.design
   and Backgrounds Supply, per section 1.2. Each kept reference records
   source, what to learn, what not to copy and check method. No asset rights
   come from discovery. Acceptance: reference record complete, built surfaces
   checked side by side at full size, no copied branding, copy or assets.
2. Texture selection with licence record. What: the fine real texture in
   the hybrid premium backgrounds. Where used: behind the hero frames, under
   the coded grid in how it works, and around the contained artwork footer.
   How: source from licensed libraries such as Unsplash or Pexels, check the
   licence per asset for the actual use, record source, licence, author
   where required and date, optimise to rendered size, per section 1.3.
   Acceptance: licence on record and text contrast over the texture passing
   in both themes, or the solid fallback recorded with its reason. Never
   generated filler.
3. Sample film production. What: a premium rendered motion film with
   deliberately planted faults, labelled sample everywhere. Where used: the
   hero frame scrub, the sample verdict section, the live bench demo and the
   submission video. How: produced to Paul's craft standard at build Step 9,
   with at least one fast card failing reading time, one caution card, one
   card cut off in 9:16, one contrast problem and passing cards, planted
   timings known in advance. Acceptance: Dwell catches every planted fault
   live and verdict values match the planted timings, with any miss disclosed
   rather than hidden.
4. Measured contrast ratios. What: numeric contrast evidence for the
   approved tokens, instead of assumed readability. Where used: every text
   and status pairing in dark and light themes, including text over film
   frames, texture and glow. How: measure each pairing during build and
   record the ratios in the acceptance evidence, section 3.3. Acceptance:
   ratios recorded for both themes and meeting WCAG 2.2 AA, status never
   carried by colour alone, any failing pair fixed in token or surface.
5. Repo and account creation. What: the public code home and the three free
   service accounts the product runs on. Where used: repo dr4ken-soul/Dwell
   on main is the Hack-mas code link; the Fly Sprite hosts the agent and web
   bench; Box is intake and archive through its connector; Gemini powers
   conversation only through its connector. How: per sections 1.5 and 1.6,
   each account on Paul's explicit go, no card, no spend, keys through
   secure routes into the connector gateway, Fly signup timed so the $1
   seven-day credit window covers build, judging and submission.
   Acceptance: repo public with documents and Paul-authored commits, Sprite
   waking and serving, Box connector listing, downloading and writing back a
   test file, Gemini connector answering, no credential in repo, chat or
   Sprite filesystem.

## 2. Build sequence

Build in this order. Each step has an exit check. A step is not done until
its exit check passes on evidence, not on intention. If a step fails, fix it
or disclose the blocker under section 6 before moving on.

### Step 1: Guides and repository

CLAUDE.md and this BUILD_GUIDE.md already exist and were approved and created
on 2026-12-28. Create the public repo dr4ken-soul/Dwell on main after
authorisation, copy the governing documents into it unchanged, and commit
them as Paul.

Exit check: repo public, documents present, no secret in any file, commit
authorship is Paul.

### Step 2: Reference research and texture

Complete sections 1.2 and 1.3. Reference record with learn and not-copy
notes, licensed texture with licence recorded or solid fallback recorded.
Section 1.4 then governs every build step that follows: build from
FRONTEND_SPEC.md and APP_BLUEPRINT.md, screenshot QA against the spec.

Exit check: reference record complete, texture licence on record or solid
fallback recorded with its reason.

### Step 3: Accounts and connectors

On Paul's explicit go per account, create Fly, Box and Gemini free access as
specified in section 1.5, configure the Sprites Box and Gemini connectors,
and prove each one live with a harmless test.

Exit check: Sprite wakes and serves a placeholder page, Box connector lists,
downloads and writes back a test file, Gemini connector answers, credit
balance and expiry noted, no card added anywhere.

### Step 4: Agent core, measurement and verdict logic

Build the deterministic core first, before any interface polish:

- Intake: detect new films in the watched Box folder through the connector,
  record seen file IDs, start exactly one check per film version.
- Frame extraction: FFmpeg and ffprobe read duration, dimensions and frame
  rate, extract frames, and support crop simulation for 9:16, 1:1 and 4:5
  against the 16:9 master including platform interface zones.
- OCR: Tesseract reads burned-in text from the actual pixels, with bounding
  boxes and confidence per card.
- Card tracking: group frame readings into text cards with first seen, last
  seen, dwell seconds, word count and required seconds.
- Verdict logic: required dwell equals 0.4 seconds plus 0.35 seconds per
  word. Pass at or above required, caution within 20 percent below required,
  fail beyond that. Low OCR confidence is uncertain, never fail, with the
  frame shown and no reading invented.
- Crop and contrast checks: crop survival per ratio, contrast measured
  against the pixels behind the text across the whole hold.
- Store: SQLite check history, findings, frame evidence and setup state.
  Film file forgotten after processing, check history kept.
- Report writer: bench data plus report and summary written back to Box,
  idempotent per check so retry never creates a divergent copy.

Tests for this step, written and run before the bench exists:

- Generated test film with known burned-in text: extraction, OCR reading,
  dwell measurement and verdict all match the known values.
- Fast card test: a card below required dwell fails with the correct
  shortfall in seconds.
- Caution band test: a card within 20 percent below required is caution.
- Uncertain test: low-confidence reading is uncertain with frame evidence,
  never fail.
- Crop test: text outside the 9:16 crop is flagged cut off, text inside all
  crops passes crop survival.
- Duplicate test: the same film version dropped twice produces one active
  check, never double analysis.
- Unreadable test: unsupported or corrupt file produces the named unreadable
  state, never a partial verdict presented as complete.

Exit check: all core tests pass on local and Sprite runs, a real dropped film
produces a real verdict and a Box write-back, and measurements come only from
deterministic logic, never from a model.

### Step 5: Box connector intake and write-back, live

Prove the full intake loop live: film dropped in the Box folder, agent wakes,
analysis runs with named stages, verdict lands in history, report and summary
appear back in Box beside the film, link written into the summary.

Failure behaviour proven live, not just coded: connector failure pauses with
state kept and retry offered; duplicate drop joins or refuses with the running
check named; leaving the bench page does not cancel analysis; write-back
failure keeps the report on the Sprite with idempotent retry.

Exit check: end-to-end Box loop works live twice in a row, failure and retry
paths exercised, no double analysis, no file edited, moved or deleted in Box.

### Step 6: Bench with reel, findings, conversation and crop tabs

Build the main working surface to FRONTEND_SPEC.md and APP_BLUEPRINT.md:

- Contextual toolbar: film name, verdict summary, share action, back.
- Frame stage with crop overlay and readout rails framing every frame.
- Findings rail: failing cards first, worst at top, each row with timestamp,
  verdict word and icon, measured and required dwell.
- One selected finding drives frame, crop previews, readouts, reel position,
  conversation context and URL together. No stale combination at any point.
- Gesture reel: horizontal drag with snap to text-card boundaries, arrow keys
  step one frame, shift plus arrows step one second, previous and next
  finding buttons, page scroll never trapped.
- Crop tabs 16:9, 9:16, 1:1, 4:5 with tablist keyboard model and announced
  selection.
- Conversation workspace: ask about the selected finding, answers cite
  measured values, asking never changes the verdict, unavailable state keeps
  every measurement visible with retry, draft survives refresh, stale answers
  for a deselected finding are discarded.
- Phone finding bottom sheet with focus in on open, return on close, visible
  close control, Escape closes, outside press does not dismiss.
- Analysing, verdict ready, uncertain, unreadable, connector failure and
  connection dropped states, named stages with elapsed time, no fake
  percentage.

Exit check: a judge can open a report cold, select the worst finding, scrub
the reel by drag and keyboard, switch crops, ask the conversation why a card
failed and receive an answer citing its measured values, all with no stale
state and no colour-only verdict.

### Step 7: Landing with scrub hero, sections, footer and mockup

Build the landing page to FRONTEND_SPEC.md:

- Floating toolbar with wordmark, links and primary action, mobile disclosure
  of ordinary links.
- Scroll-led frame scrub hero: scroll maps to exact sample frames, verdict
  readout updates beside the current frame, poster first, reduced-motion
  stepped frames with buttons, pinned distance limited, no scroll trap,
  hybrid premium background of atmospheric gradient and licensed texture.
- How it works layered story over coded grid and texture: drop, measure,
  verdict.
- What it checks feature sequence with changing anchor: one frame, four
  checks, reading time, crop survival, contrast, uncertain handling.
- Sample verdict layered story: fast card, measurement, fix, pass, labelled
  sample, with real device showcase of the bench capture and phone reading
  surface, flat fallback, labelled prototype until captures are authentic.
- Contained artwork footer: real film frame as end frame with texture
  surround, central value repeated in different words, one primary action,
  secondary links distinct, no footer video.

Exit check: landing proves the product with real frames and real verdicts,
sample labelled, no invented metrics, logos or testimonials, scrub and
reduced-motion paths both work, mockup screens are authentic captures.

### Step 8: History, setup, share links and owner token

- History: browse to detail list, status summary per film, verdict and date
  filters, sort, result count, empty state, back restores filters, position
  and focus, superseded reports dated and reachable.
- Setup: guided steps with progress, back always available, completed steps
  persist, explanation before the connect step, completed setup never reopens
  on back.
- Share links: read-only bench with no login, finding link opens at the
  timestamp, no expiry during the hackathon, revocable from history, share
  readers may use conversation. Copy action confirms visibly and by live
  announcement, never toast only.
- Owner token: history, setup and re-check sit behind Paul's private owner
  link with secret token. Share readers never see owner controls. Token never
  in the repo or chat.
- Retention as decided: frame evidence and conversation messages kept with
  the check, deleted with the check, film forgotten after processing.

Exit check: owner surfaces unreachable without the token, share link opens
read-only with conversation, revocation works, history restore and setup
persistence proven across refresh and back.

### Step 9: Sample film

Produce the labelled sample film with planted faults: at least one fast text
card that fails reading time, one caution card, one card cut off in 9:16, one
contrast problem, and passing cards for contrast. The film is a premium
motion piece in its own right, built to Paul's craft standard, with faults
planted deliberately and labelled sample everywhere it appears.

Exit check: Dwell catches every planted fault live, verdict values match the
planted timings, and no fault is caught by luck or missed without disclosure.

### Step 10: Live end-to-end test

Run the complete product live on the Sprite, from Box drop to share link,
exactly as a judge would meet it. Fix every failure found and rerun. This
step includes the acceptance matrix in section 3.

Exit check: full loop passes live, matrix rows pass or carry a disclosed
blocker under section 6, and Paul has done final live testing with his own
eyes on the bench and landing.

### Step 11: Demo video and submission

Record the demo, prepare the public demo post and short description, and
submit before 09:00 Lagos on 2 Jan 2027. Paul approves the exact post
wording before anything posts in his name. Section 5 is the checklist.

Exit check: submission confirmed, code link public, demo post live with the
required tag, description accurate, all before the deadline.

## 3. Test and acceptance matrix

Every row ties to FRONTEND_SPEC.md section 11 or APP_BLUEPRINT.md section 13.
Record pass or fail with evidence for each row. A row is not passed by
inspection of code alone where a live behaviour is named.

### 3.1 Measurement truth

| Check | Evidence required |
|---|---|
| Dropped film produces bench report, failing cards first, worst at top, frame, measured dwell, required dwell, crop survival and fix per finding | Live Box drop, bench screenshot, Box write-back |
| Reading time verdicts follow 0.4s plus 0.35s per word, caution within 20 percent below, fail beyond | Core tests with known timings, sample film verdict values |
| Low OCR confidence shows uncertain with frame, never fail | Uncertain test film or card, bench state capture |
| Crop tabs 16:9, 9:16, 1:1, 4:5 update overlay and verdict together | Bench run per crop, keyboard operation recorded |
| Conversation answers cite measured values, failure leaves measurements visible with retry | Live conversation run, forced unavailable run |
| Measurements never come from a model | Code path review, Gemini limited to wording |

### 3.2 Interaction and state

| Check | Evidence required |
|---|---|
| Selecting any finding updates frame, rails, reel, conversation and URL together, no stale combination | Rapid selection run, direct finding link run |
| Reel drag, arrows, shift plus arrows, previous and next buttons reach the same frames, page scroll never trapped | Desktop and phone runs, keyboard-only run |
| Share link opens read-only bench with no login, finding link opens at timestamp, back and refresh preserve selection | Fresh browser context run |
| Analysis shows named stages and elapsed time, never a fake percentage, leaving page does not cancel | Live analysis run with navigation away and back |
| Connector failure, unreadable film and duplicate submission follow Gate 4 behaviour with retry and no double analysis | Forced failure runs, duplicate drop run |
| Re-check asks once, cancel keeps verdict, old report dated in history | Live re-check and cancel runs |
| History back restores filters, position and focus; setup back never reopens completed setup | Browser back and refresh runs |
| Sheet and disclosure focus in, return on close, Escape and outside press rules as specified | Keyboard run on phone width |

### 3.3 Layout, themes and accessibility

| Check | Evidence required |
|---|---|
| Layouts hold at 320, 360, tablet and desktop with no horizontal overflow and no clipped verdict text | Screenshots at each width, landing and bench |
| Keyboard-only completion of bench inspection, history opening, setup steps and share copy, visible focus throughout | Keyboard-only run record |
| Reduced-motion pass keeps every state change, scrub becomes stepped frames, layers appear together | Reduced-motion run, landing and bench |
| Status never colour alone in either theme, contrast ratios recorded for both themes | Ratio record, both themes screenshots |
| Pinch zoom enabled, 200 percent zoom reflows without horizontal scrolling | Zoom run |
| Interface text real and selectable, frames carry text alternatives where informative | Selection test, alt text review |
| Landing hero scrubs exact frames with verdict updates, poster and stepped alternative work | Scroll run, reduced-motion run, media failure run |

### 3.4 Honesty and boundaries

| Check | Evidence required |
|---|---|
| Sample data labelled sample, captures authentic or labelled prototype, texture licence recorded, no invented metrics or logos | Asset record, landing review |
| Agent never edits, deletes or sends anything; only external write is report write-back to Box | Box folder before and after, code path review |
| Credentials off Sprite, out of repo and chat; owner token protects owner surfaces | Repo scan, share reader run, owner run |
| Film forgotten after processing, history kept, evidence and messages deleted with check | Sprite storage inspection after run |
| No code, account or connection created before authorisation | Account and commit dates against Paul's authorisation date |

## 4. Sponsor prizes

Dwell targets the cash prizes its design already fits. Each judge must see a
specific thing, live, without explanation from Paul.

### Grand Prize, $2,500

What the judge must see: a personal agent doing a real job end to end. Film
dropped in Box, agent wakes on the Sprite, measures every burned-in text card
from the pixels, and returns verdicts with fixes in a bench a motion designer
would actually use. The demo film catches every planted fault live. The
landing hero scrubs real frames with live verdicts. The craft is visible: the
sample film is premium motion, the bench is an instrument, and the product
solves the exact failure its maker lives with.

### Second Place, $1,500

What the judge must see: the same complete loop, plus depth that survives
questions. Uncertain handling that never invents a reading, duplicate and
stale protection, conversation answers citing measured values, share links a
client can read cold, and failure states that name the problem and the next
step. If Grand goes to a broader agent, Dwell wins Second on correctness,
honesty and finish.

### Box partner prize, $1,500

What the judge must see: Box as the product surface, not storage bolted on.
The watched folder is the intake, the report and summary are written back
beside the film, the summary carries the bench link, and the credential never
enters the Sprite because the Sprites connector holds it. Drop a film in Box,
get a verdict back in Box. That sentence must be demonstrable live in under a
minute of demo time.

Not targeted, stated plainly: Pinecone, WorkOS and Deepgram partner prizes do
not fit Dwell's approved design and are not chased by adding decorative
integrations. The Ugliest Sweater Award is not targeted; Dwell's identity is
instrument precision, and diluting it for a tackiness prize would weaken the
Grand and Box cases.

## 5. Submission checklist

Complete every item before 09:00 Lagos on 2 Jan 2027. Submission requires a
code link, a demo and a short description, with the demo posted publicly
tagging @flydotio, per the official Hack-mas page checked on 2026-12-28.

- [ ] Code link: public repo dr4ken-soul/Dwell on main opens for a judge with
  no login, README explains what Dwell does, how the agent runs on the
  Sprite, how the Box connector is used, and how to read the sample report.
- [ ] Live product: Sprite awake or waking honestly, sample report reachable,
  share link opens read-only, Box loop proven live within the credit window.
- [ ] Demo video: shows Box drop, analysis stages, verdict with planted faults
  caught, reel scrub, crop switch, conversation answer citing values, share
  link, and report back in Box. Sample labelled sample in the video itself.
- [ ] Demo post: posted publicly on X or Reddit, tagging @flydotio, exact
  wording approved by Paul before posting, no claim the product cannot prove
  live, no invented metrics.
- [ ] Short description: one or two sentences, approved copy, naming the
  personal agent on a Sprite, the Box connector, and the reading-time
  measurement. Draft for Paul's approval: "Dwell is a personal agent on a
  Fly Sprite that reads a rendered motion film frame by frame from a Box
  folder and proves every burned-in text card can be read, with verdicts,
  crop checks and fixes in a web bench."
- [ ] Submission form: code link, demo link and description entered, partner
  prize fit for Box stated where the form allows, submitted and confirmed
  before the deadline, confirmation saved.
- [ ] Credit check at submission: Sprite still inside the $1 window or
  sleeping safely, no card added, no paid billing risk created.
- [ ] Honesty pass: every public claim checked against live behaviour, sample
  labelled, prototype captures replaced or labelled, texture licence on
  record.

## 6. Blockers to disclose rather than paper over

If any of these bite, say so plainly to Paul with the evidence and the
options. Never hide a blocker inside a progress claim, a demo shortcut or a
quietly dropped feature.

- Credit window: the $1 no-card Fly credit expires 7 days after signup and
  light sleeping use is an estimate, not a guarantee. If credit runs low or
  expires before judging, disclose the exact state, what stops working, and
  the options. Adding a card is Paul's decision only, with the auto-upgrade
  billing risk stated in full. It is never done silently.
- OCR limits: Tesseract on stylised, low-contrast or heavily animated text
  will misread some cards. The uncertain state exists for this. If the sample
  film or a real film shows weak OCR, disclose which cards, the confidence
  values and the mitigation. Never tune the demo to hide a systematic limit,
  and never present a model guess as a measurement.
- Account verification: Fly, Box or Gemini signup may demand verification
  steps, region checks or human confirmation that only Paul can complete, or
  may refuse a free route. Disclose the exact screen and requirement. Do not
  route around verification, borrow accounts or add payment methods to force
  progress.
- Connector behaviour: Box and Gemini connector behaviour was checked against
  official material on 2026-12-28 and is unverified live until implementation.
  If a connector cannot list, download, upload or answer as the blueprint
  assumes, disclose the gap and the smallest honest redesign before building
  around it.
- Prize payment to Nigeria: prize payment method and physical prize shipping
  to Nigeria were not confirmed in the rules checked. Nigeria is not on the
  exclusion list. If Dwell wins, payment route is confirmed with the
  organiser at that point. Do not promise Paul a payment method that has not
  been stated by Fly.
- Deadline pressure: if remaining time before 09:00 Lagos on 2 Jan 2027
  cannot carry the full approved scope to standard, disclose what is at risk,
  in what order, with the smallest cut that protects the live Box loop, the
  bench verdict and the demo. Scope cuts need Paul's approval. Quality claims
  are never kept by quietly lowering the bar.
- Visual quality against the spec: if screenshot QA at 320, 360, tablet
  and desktop in both themes shows a surface falling short of the spec or
  the reference record, disclose the screenshots and the gap, then iterate
  until the acceptance criteria pass. A surface is never presented as
  finished while its screenshots disagree with the spec.
- Sample film standard: if the sample film cannot reach premium motion
  standard in the time available, say so. A weak sample film undermines the
  Grand Prize case more than a simpler film made well.

## Closing note

Gates 0 to 9 are approved. Implementation is held. When Paul authorises the
build, this guide is the order of work, FRONTEND_SPEC.md is the visual and
interaction truth, APP_BLUEPRINT.md is the system truth, and CLAUDE.md is the
short-form rule set. Paul's approved gate decisions are recorded across these
four documents. Build Dwell completely, prove it live, disclose blockers
honestly, and submit before 09:00 Lagos on 2 Jan 2027.
