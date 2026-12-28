# Dwell: Application Blueprint

Companion to FRONTEND_SPEC.md. Dwell is a personal agent on a Fly.io Sprite
that checks rendered motion films frame by frame for burned-in text reading
time and crop safety, with Box connector intake and a web bench report served
by the Sprite. Status labels used throughout, per Paul's brief: approved,
proposed, undecided or deferred, with source noted. The template label set is
not used, because Paul's brief controls (approved, Paul's brief).

Template placement note (approved, Paul's brief): this template has no
dedicated personal agent runtime, connector intake or background processing
section. Agent and connector material therefore sits inside sections 1, 5, 6,
11 and 14 of this blueprint.

## 1. Blueprint status and source of truth

- Project: Dwell (approved, Gate 3). Abstract single word naming dwell time.
- Date and owner: 2026-12-28, Paul A. (approved, Gate 1, user zero).
- Status: approved by Paul at Gate 9 on 2026-12-28, including proposed values
  and draft copy inside it. Implementation held by Paul: not yet, nothing
  built, installed, created or connected, resume only on his explicit
  authorisation (approved, Gate 9).
- Related spec: FRONTEND_SPEC.md in this project folder, approved by Paul at
  Gate 9 on 2026-12-28 and cross-checked against this blueprint at section
  level: routes, screens, states, patterns and breakpoints match (approved,
  Gate 9). CLAUDE.md and BUILD_GUIDE.md are also approved and created.
- Existing repository and branch: none yet. New public repo dr4ken-soul/Dwell
  on main, created only after Paul gives explicit implementation
  authorisation, commits as Paul (approved, Gate 8 and Gate 9).
- Approved gates: Gate 0 identity, Gate 1 product, Gate 2 platform, Gate 3
  information architecture, Gate 4 interaction, Gate 5 composition, Gate 6
  visual and motion, Gate 7 assets, Gate 8 technical plan, Gate 9
  specification and blueprint review. All closed 2026-12-28, documents
  approved, implementation held (approved, Gates 0 to 9).
- Deadline: Hack-mas submission before midnight PST 1 Jan 2027, 09:00 Lagos
  2 Jan 2027 (approved, Gate 9).
- Specifications are approved. No application code, packages, accounts or
  service connections until Paul explicitly authorises implementation
  (approved, Paul's brief rule 3.4.12 and Gate 9 hold).

### Decisions and evidence

| Statement | Label | Source | Confidence or unresolved question |
|---|---|---|---|
| Promise: prove every word in your film can be read, before your client sees it | approved | Gate 0 | Confirmed |
| Audience: motion designers shipping launch films, Paul user zero, desktop, last minutes before sending or posting | approved | Gate 1 | Confirmed |
| Dials: DESIGN_VARIANCE 6, MOTION_INTENSITY 4, VISUAL_DENSITY 8 | approved | Gate 0 | Confirmed |
| Reading time rule: 0.4s plus 0.35s per word; pass at or above, caution within 20 percent below, fail beyond | approved | Gate 1 | Confirmed |
| Crops 9:16, 1:1, 4:5 against 16:9 master, including platform interface zones | approved | Gate 1 | Confirmed |
| Low OCR confidence is uncertain, never fail | approved | Gate 1 | Confirmed |
| Agent never edits the film, never deletes, never sends | approved | Gate 1 and Gate 4 | Confirmed |
| Sprite processes and forgets the film, keeping only check history | approved | Gate 1 | Confirmed |
| Responsive web app plus Sprite agent, not native | approved | Gate 2 | Confirmed |
| WCAG 2.2 AA target | approved | Gate 2 | Target, not a compliance claim |
| Name Dwell, routes landing, bench, history, setup | approved | Gate 3 | Confirmed |
| Floating toolbar plus contextual navigation | approved | Gate 3 | Confirmed |
| Scroll-led frame scrub hero, feature sequence plus layered story, contained artwork footer | approved | Gate 3 and Gate 5 | Confirmed |
| Reel and conversation interior, bench main working surface | approved | Gate 3 and Gate 5 | Confirmed |
| Instrument bench direction, readout rails recognisable feature, no 3D | approved | Gate 5 | Confirmed |
| Industrial utilitarian plus cinematic, Space Grotesk, Inter, JetBrains Mono, hand-authored inline SVG icons | approved | Gate 6 | Confirmed |
| Hybrid premium backgrounds, real device showcase, wordmark only, no generated imagery | approved | Gate 7 | Confirmed |
| Python plus vanilla web, CSS custom properties, native CSS and WAAPI | approved | Gate 8 | Confirmed |
| Fly, Box and Gemini accounts plan-approved only, no card, explicit go each at implementation | approved | Gate 8 | Accounts do not exist yet |
| Frame extraction and OCR pipeline ran locally and read burned-in text | approved | Gate 1 proof | Local test only, no end-to-end run yet |
| Exact route paths, endpoint shapes, data field names | proposed | This blueprint | Approved as proposed values at Gate 9; finalised at build time |
| Exact copy beyond the Gate 0 promise | proposed | Gate 3 copy rule | Draft copy approved at Gate 9 as part of the documents |
| CLAUDE.md and BUILD_GUIDE.md | approved | Gate 9 | Approved and created 2026-12-28 |

### System boundary

```text
[Box folder: film dropped by owner]
        |
        v
[Sprites Box connector: credential held off the Sprite]
        |
        v
[Sprite agent: FFmpeg frames, Tesseract OCR, dwell and crop measurement]
        |                                   |
        v                                   v
[SQLite check history on Sprite]   [Report and summary written back to Box]
        |
        v
[Sprite web server: landing, bench, history, setup, share links]
        |
        +--> [Owner browser: full bench]
        +--> [Client or judge browser: read-only share bench]
        |
[Sprites Gemini connector: conversation answers only, key off Sprite]
```

- The Sprite agent owns: watching for new films through the Box connector,
  frame extraction, OCR, dwell and crop measurement, verdict calculation,
  check history, report generation, and serving every web surface (approved,
  Gate 1, Gate 4, Gate 8).
- Box owns: film storage, intake folder, report and summary archive. Dwell
  reads films and writes reports through the connector. Dwell never edits,
  moves or deletes anything in Box (approved, Gate 4).
- The Sprites connector gateway owns: credential storage for Box and Gemini.
  No credential enters the Sprite or the frontend source (approved, Gate 8).
- Gemini owns: conversation answer wording and plain-language fix summaries
  only. Gemini never produces measurements or verdicts (approved, Gate 8).
- Outside scope: film editing, rendering, publishing, sending messages,
  payments, user accounts for report readers, native apps, 3D (approved,
  Gate 1, Gate 2, Gate 4, Gate 5).
- External assumptions, marked: Box connector can list, download and upload
  in the watched folder, and Gemini connector exists for conversation calls.
  Both were checked against official material on 2026-12-28 and neither
  account exists yet (approved plan, Gate 8; live behaviour unverified until
  implementation).

## 2. Product structure

### Route and screen map

Route paths are proposed. Route set and order are approved (Gate 3).

```text
/                       landing (proposed path, approved route)
├── /bench/:checkId     bench report, main working surface
│   └── ?finding=:id    same bench, opened at that finding and timestamp
├── /history            owner checks history
├── /setup              owner guided Box setup
└── /share/:shareId     read-only bench for client and judges
    └── ?finding=:id    read-only bench at that finding
Overlays, state owned by the bench route:
├── phone finding sheet (recipe 24, approved Gate 5)
└── mobile navigation disclosure (approved Gate 4)
```

| Route or screen | User purpose | Entry conditions | Direct link or refresh | Back or close | State preserved |
|---|---|---|---|---|---|
| Landing | Understand Dwell, enter sample bench | None, public (approved, Gate 3) | Opens landing, hero scrub at poster frame (proposed) | Browser back leaves site | Scroll position on return (proposed) |
| Bench | Inspect verdict, findings, crops, conversation | A check exists, or sample check (approved, Gate 3) | Refresh keeps report and selected finding (approved, Gate 4) | Back to history or landing with selection and scroll restored (approved, Gate 4) | Selected finding, crop tab, conversation draft (approved, Gate 4) |
| Bench finding link | Open bench at one timestamp | Valid check and finding IDs (approved, Gate 3) | Direct link opens that finding (approved, Gate 4) | Back returns to previous view (approved, Gate 4) | Finding selection in URL query (proposed) |
| History | Find and reopen past checks | Owner token surface (approved, Gate 3 and Gate 9) | Refresh keeps filters (approved, Gate 4) | Back from bench restores list position, focus, filters (approved, Gate 4) | Filters, list position, focus (approved, Gate 4) |
| Setup | Connect Box folder in guided steps | Owner token surface, real connection only after Paul's explicit implementation authorisation (approved, Gate 8 and Gate 9) | Refresh keeps completed steps (approved, Gate 4) | Back always available, completed setup never reopens on back (approved, Gate 4) | Completed steps persist (approved, Gate 4) |
| Share bench | Client or judge reads verdict, no login | Valid share link (approved, Gate 1) | Direct link opens exact report (approved, Gate 4) | Browser back only, no owner controls (proposed) | Selected finding in URL query (proposed) |

- URL state: check ID and share ID in path, finding ID in query, crop tab in
  query (proposed). Selection must survive refresh and direct links
  (approved, Gate 4).
- Authentication: no reader accounts. Owner surfaces are protected by a
  private owner link with a secret token only Paul holds; history, setup and
  re-check are unreachable without it (approved, Gate 9). Token mechanics are
  a build-time implementation detail (proposed).
- Share link scope: one report, read-only, no history, no setup, no
  re-check. No expiry during the hackathon, revocable by Paul from history,
  and share readers may use conversation (approved, Gate 1 and Gate 9).
- Redirects: unknown check, share or finding IDs show a named not-found state
  with a route back, never a blank bench (proposed, from Gate 4 named-error
  rule).

### Navigation ownership

- Primary navigation: floating toolbar on landing, wordmark, links, primary
  action (approved, Gate 3).
- Secondary and contextual navigation: bench bar carries film name, verdict
  summary, share action and back where it belongs; history and setup carry
  contextual back (approved, Gate 3).
- Mobile variation: toolbar collapses to a disclosure of ordinary links;
  phone finding opens as bottom sheet (approved, Gate 4 and Gate 5).
- Keyboard and assistive navigation: every destination is a real link,
  current location indicated, focus visible, tab order follows reading order
  (approved, Gate 2 and Gate 4).
- Navigation state source: URL for route, check, share and finding; local
  state for disclosure and sheet open state (proposed).
- Footer: contained artwork closing on landing, plain link footer in the app
  (approved, Gate 3).

## 3. User flows and interaction contracts

Main task flow (approved, Gate 4):

```text
[film dropped in Box] -> [agent wakes] -> [analysing, stage named]
        |                                        |
        v                                        v
[connector failure: pause, retry]        [verdict ready: fails first]
                                                 |
                          [select finding] -> [frame, crops, readouts,
                                                 reel, conversation sync]
                                                 |
                          [fix film] -> [re-check, asks once] -> [new verdict,
                                                 old report dated in history]
```

| Flow or action | Trigger | Preconditions | State or side effect | User feedback | Cancel or recovery | Persistence |
|---|---|---|---|---|---|---|
| Box drop and analysis | New film in watched folder | Setup complete, connector live | Check created, analysing stages run | Bench names film and stage, elapsed time, no fake percentage (approved, Gate 4) | Leaving page does not cancel; connector failure pauses with retry (approved, Gate 4) | Check and stage in SQLite (proposed) |
| Verdict review | Analysis completes | Findings measured | Verdict ready, failing cards first, worst at top (approved, Gate 1) | Verdict summary plus findings rail | None needed, read-only review | Report in history and Box (approved, Gate 1) |
| Select finding | Tap, click, keyboard, reel snap, finding link | Verdict ready | One selected finding drives frame, crops, readouts, reel, conversation (approved, Gate 4) | Selected state with word and icon, announced | Select another finding, retargets cleanly | Finding ID in URL (proposed) |
| Reel scrub | Horizontal drag, swipe, arrows, buttons | Verdict ready | Frame changes, snap to text-card boundaries (approved, Gate 4) | Current timestamp and frame readouts update | Release keeps frame; vertical scroll stays with page | Selected frame derives from finding or timestamp (proposed) |
| Crop tabs | Tab select, keyboard | Finding selected | One crop overlay and verdict update together (approved, Gate 4) | Selected tab announced | Select 16:9 to return to master | Crop in URL query (proposed) |
| Conversation ask | Owner or share reader submits question | Finding selected | Answer cites measured values, verdict unchanged (approved, Gate 4) | Pending, then answer or unavailable with retry | Retry; measurements stay visible throughout | Draft survives refresh (approved, Gate 4) |
| Share link copy | Share action | Verdict ready | Read-only link copied | Visible and announced confirmation, not toast only (approved, Gate 4) | Copy again | Share ID stored with check (proposed) |
| Guided setup | Owner opens setup | After Paul's explicit implementation authorisation for real connection | Steps complete in order, progress shown | Step state and remaining effort | Back always; completed steps persist (approved, Gate 4) | Setup state in SQLite (proposed) |
| History open | Owner selects past check | History not empty | Bench opens that check | Back restores position, focus, filters (approved, Gate 4) | Browser back | Filters and position preserved (approved, Gate 4) |
| Re-check film | Owner requests re-check | Film still in Box | Asks once, then new check supersedes current view (approved, Gate 4) | Confirmation names consequence | Cancel keeps current verdict | Old report dated in history (approved, Gate 4) |
| Duplicate protection | Same film dropped or requested twice | Analysis running | Second request joins or is refused, never double analysis (approved, Gate 4) | Message names existing running check | Wait or open running check | One active check per film version (proposed key) |

- Consequential actions: writing report and summary back to Box is the only
  external write. It is idempotent per check: retry writes the same report,
  never a second divergent copy (proposed mechanism, approved boundary,
  Gate 4).
- No destructive actions exist, so no destructive confirmation (approved,
  Gate 4). Re-check confirmation is the only confirmation (approved, Gate 4).
- Provider failure: Box failure pauses analysis with state kept; Gemini
  failure disables conversation only; measurements and verdicts never depend
  on Gemini (approved, Gate 4 and Gate 8).

### Gesture and input ownership

| Surface | Pointer or touch behaviour | Scroll or browser gesture owner | Keyboard alternative | Assistive alternative |
|---|---|---|---|---|
| Reel frame strip | Horizontal drag or swipe, snap to card boundaries (approved, Gate 4) | Horizontal drag owned by reel, vertical scroll owned by page, pinch zoom stays browser (approved, Gate 2 and Gate 4) | Arrow keys one frame, shift plus arrows one second, previous and next finding buttons (approved, Gate 4) | Findings list in reading order, selected finding announced (proposed) |
| Hero frame scrub | Scroll scrubs exact frames (approved, Gate 3) | Page scroll owns movement, pinned distance limited, no scroll trap (approved, Gate 4 and Gate 6) | Stepped frame buttons, reduced-motion still (approved, Gate 6) | Verdict text beside frame, real selectable text (approved, Gate 2) |
| Findings rail | Tap or click selects (approved, Gate 4) | Rail scrolls independently on desktop, page scrolls on phone stack (proposed) | Tab through findings, enter selects | List semantics, verdict word and icon per finding (approved, Gate 6) |
| Crop tabs | Tap or click selects crop (approved, Gate 4) | Page | Arrow keys between tabs, selected announced (approved, Gate 4) | Tab semantics with selected state (proposed) |
| Phone finding sheet | Tap finding opens, drag or close dismisses | Sheet scrolls internally, page scroll locked while open (approved, Gate 4) | Escape closes, focus returns to opener (approved, Gate 4) | Dialog semantics, labelled close control (proposed) |
| Navigation disclosure | Tap toggles ordinary links | Page | Escape and outside press close, focus returns (approved, Gate 4) | Disclosure button with expanded state (proposed) |
| Conversation input | Tap, type, submit | Page | Full keyboard operation, draft preserved (approved, Gate 4) | Labelled input, answer announced without focus theft (proposed) |

- No pinch, no long press, no hover-only action (approved, Gate 4).
- No stacked sheets or dialogs: at most one overlay open at a time, opening one closes any other first; URL unchanged beneath an overlay (approved, Gate 4).
- Writing rule: no em dashes anywhere in interface copy or project documents, British English throughout (approved, Paul's standing rule).
- Reel drag details to specify in FRONTEND_SPEC.md: hit area, drag threshold,
  axis lock, pointer capture, commit and cancel thresholds, focus after
  release (proposed detail, required by template).

## 4. State model and ownership

| State | Owner | Source of truth | Derived views | Lifetime | Persistence or reset |
|---|---|---|---|---|---|
| Check lifecycle state | Sprite agent | SQLite check row (proposed) | Bench stage, history status, Box summary | Life of check | Persisted in history (approved, Gate 1) |
| Selected finding ID | Bench route | URL query (proposed) | Frame, crop overlay, readouts, reel position, conversation context, rail highlight | Bench session | Survives refresh and direct link (approved, Gate 4) |
| Selected crop | Bench route | URL query (proposed) | Crop overlay, crop verdict, tab selected state | Bench session | Survives refresh (proposed) |
| Reel frame position | Bench, derived | Selected finding timestamp, or scrub timestamp (proposed) | Frame image, timestamp readout | Transient while scrubbing | Settles to finding or card boundary (approved, Gate 4) |
| Conversation messages | Sprite server | SQLite per check (proposed) | Conversation workspace | Life of check | Draft text survives refresh (approved, Gate 4); messages kept with the check and deleted with it (approved, Gate 9) |
| Setup progress | Sprite server | SQLite setup row (proposed) | Setup steps, intake readiness | Until reset by owner | Completed steps persist (approved, Gate 4) |
| History filters and position | History route | URL plus session state (proposed) | Filtered list, restored focus | Session | Survive back and refresh (approved, Gate 4) |
| Sheet and disclosure open | Bench or toolbar | Local UI state (proposed) | Sheet, menu, scroll lock, focus | Transient | Reset on route change (proposed) |
| Share access | Sprite server | Share ID on check (proposed) | Read-only bench | No expiry during hackathon, until revoked by Paul from history or check deleted (approved, Gate 9) | Revocation mechanics build-time detail (proposed) |

- One selected finding ID drives every dependent surface. No copied verdict
  state in separate components (approved, Gate 0 and Gate 4).
- Server-owned: checks, findings, measurements, history, setup, share IDs.
  URL-owned: route, check, share, finding, crop. Session: filters, draft.
  Transient: sheet, disclosure, scrub position (proposed ownership split).

### State transition table

| Current state | Event | Guard | Next state | Visible feedback | Failure or retry |
|---|---|---|---|---|---|
| Waiting for film | Film appears in Box folder | Setup complete | Analysing | Film name and first stage named | Connector failure state with retry |
| Analysing | Stage completes | Frames and OCR succeed | Analysing, next stage | Stage name and elapsed time update | Stage failure names stage and next step |
| Analysing | All cards measured | Verdicts calculated | Verdict ready | Fails first, worst at top | None |
| Analysing | Film unreadable or unsupported | Decode fails | Film unreadable | Named error, what to do next, no partial verdict as complete (approved, Gate 4) | Drop a supported export and re-check |
| Analysing | Box connector fails | Provider error | Connector failure | Paused, state kept, retry offered (approved, Gate 4) | Retry resumes, duplicate protection holds |
| Verdict ready | Card confidence low | OCR below threshold, threshold value proposed in spec | Uncertain card within verdict | Uncertain word and icon, frame shown, never fail (approved, Gate 1) | Owner judges from frame |
| Verdict ready | Re-check requested | Owner confirms once | Analysing, new check | New stage display, old report dated | Cancel before confirm keeps verdict |
| Verdict ready | Conversation asked | Gemini available | Conversation pending, then answered | Answer cites measured values | Unavailable state with retry, measurements stay |
| Conversation unavailable | Retry succeeds | Gemini responds | Answered | Answer appears, focus not stolen (proposed) | Retry again |
| Setup incomplete | Step completed | Valid step input | Setup incomplete, next step | Progress and remaining effort | Back without losing completed steps |
| Setup incomplete | Final step completed | Box folder linked | Setup complete, waiting for film | Intake ready state | Completed setup never reopens on back (approved, Gate 4) |
| History empty | First check completes | None | History populated | Check appears with verdict summary | None |
| Any bench state | Connection drops | Network loss | Last report readable, offline notice | Bench says connection dropped, keeps loaded report (approved, Gate 4) | Reconnect refreshes state |
| Share bench | Invalid share ID | None | Not found | Named state with route to landing (proposed) | Check link |

## 5. Data model and contracts

Agent and connector data contracts live in this section, per the placement
note in section 1 (approved placement, Paul's brief). Field names and types
are proposed. Business rules inside them are approved (Gate 1).

| Entity or value | Fields and types | Source | Validation or units | Sensitive | Freshness or retention |
|---|---|---|---|---|---|
| Film | boxFileId string, name string, sizeBytes integer, durationSeconds number, width integer, height integer, fps number, droppedAt timestamp | Box connector and ffprobe (proposed fields) | Supported export only, exact format list proposed in spec | Client work, treat as sensitive | Film forgotten after processing, metadata kept with check (approved, Gate 1) |
| Check | checkId string, film reference, state enum, stage string, startedAt, finishedAt, supersedesCheckId nullable, shareId nullable, sample boolean | Sprite agent | One active check per film version (proposed) | Contains client film name | Kept in history, old checks dated (approved, Gate 4) |
| Text card | cardId string, checkId, text string, wordCount integer, firstSeenSeconds number, lastSeenSeconds number, dwellSeconds number, requiredSeconds number, boundingBox, ocrConfidence number | Tesseract OCR plus measurement logic (proposed fields) | Required equals 0.4 plus 0.35 per word (approved, Gate 1) | Text from client film | Kept with check history (approved, Gate 1) |
| Finding | findingId string, cardId, kind enum (dwell, crop, contrast, uncertain), verdict enum (pass, caution, fail, uncertain), measuredValue, requiredValue, fixText string, cropSurvival per crop | Measurement logic (proposed fields) | Caution within 20 percent below required, fail beyond (approved, Gate 1) | Derived from client film | Kept with check history |
| Frame evidence | findingId, timestampSeconds, image reference | FFmpeg extraction (proposed) | Real frame only, never generated (approved, Gate 7) | Client film frame | Kept with check history, deleted with the check (approved, Gate 9) |
| History entry | checkId, film name, finishedAt, verdict summary counts, sample boolean | SQLite (proposed) | Counts derive from findings, never stored separately (proposed) | Client film names | Kept with check history; deleting the check deletes its frame evidence and conversation (approved, Gate 9); delete control mechanics build-time detail (proposed) |
| Conversation message | messageId, checkId, findingId, role enum (owner, share reader, agent), text, citedValues, createdAt | Owner, share reader and Gemini connector (proposed fields) | Agent answers cite measured values, never change verdict (approved, Gate 4) | May quote client text | Kept with the check, deleted with it (approved, Gate 9) |
| Setup state | step enum, boxFolderId, completedAt | Owner and Box connector (proposed) | Folder must be readable before complete (proposed) | Folder identifier | Persisted (approved, Gate 4) |

- Contrast measurement is in the approved capability list from Gate 3
  sections. Its numeric threshold is a proposed value in FRONTEND_SPEC.md,
  approved as part of the documents at Gate 9 and confirmed at build time
  (proposed value, approved document).
- Sample data: planted-fault demo film and its check carry sample true and
  are labelled sample everywhere they appear (approved, Gate 1 and Gate 3).
- Malformed data: a card with no readable text becomes an uncertain finding
  with its frame, never a fabricated reading (approved, Gate 1).

### Requests and mutations

Endpoint shapes are proposed. Side-effect boundaries are approved (Gate 4).

| Operation | Request shape | Response shape | Loading or empty | Error mapping | Retry or idempotency |
|---|---|---|---|---|---|
| List history | GET history with filter query | Checks with verdict summaries | Empty history state | Named load failure with retry | Safe to retry, read-only |
| Get check report | GET bench by checkId or shareId | Check, cards, findings, frame evidence references | Analysing state if running | Not found, unreadable, connector failure states | Safe to retry, read-only |
| Poll analysis stage | GET check state | State, stage, elapsed | Stage display updates | Connector failure state | Polling interval proposed in spec, stale responses ignored (approved, Gate 4) |
| Request re-check | POST re-check for film | New checkId | Confirmation first, then analysing | Duplicate running check named | Idempotent per film version, duplicate protection (approved, Gate 4) |
| Ask conversation | POST question with findingId | Answer with cited values | Pending state in workspace | Conversation unavailable with retry | Retry safe, verdict never mutated |
| Copy share link | POST or GET share link for check | Share URL | Immediate confirmation | Named failure, link not shown as copied | Same share ID returned, no duplicates (proposed) |
| Setup step submit | POST step data | Next step or complete | Progress state | Field errors tied to inputs, input preserved (proposed) | Completed steps persist, safe retry |
| Box intake poll | Agent lists watched folder via connector | New film references | Waiting state | Connector failure pauses intake | Seen file IDs recorded, no double analysis (proposed) |
| Box report write-back | Agent uploads report and summary via connector | Box file references | Written after verdict ready | Failure keeps report on Sprite, retry offered | Same check writes same report, idempotent (proposed) |

- No optimistic verdicts. Success shows only after measurement completes
  (approved, Gate 4).
- Caching: frame evidence and report data may cache per check because a
  completed check never changes; a re-check is a new check (proposed).

## 6. Integrations, permissions, and privacy

Agent and connector integrations live in this section, per the placement note
in section 1 (approved placement, Paul's brief).

| Integration | Purpose | Data sent or received | Auth or permission | Failure behaviour | Selected tool or source |
|---|---|---|---|---|---|
| Fly.io Sprite | Host agent and serve all web surfaces | Film processing, history, reports, pages | Paul's Fly account, no card, $1 credit window (approved, Gate 8) | Sleep wakes on request; credit exhaustion stops new resources, stated honestly in setup (proposed wording) | Fly Sprites, checked 2026-12-28 |
| Sprites Box connector | Watch intake folder, download film, upload report and summary | Film file in, report files out, folder listing | Credential held by connector gateway, never on Sprite (approved, Gate 8) | Pause with state kept, retry, duplicate protection (approved, Gate 4) | Box Free Developer, 10 GB, 10,000 API calls a month, $0 (approved, Gate 8) |
| Sprites Gemini connector | Conversation answers and fix summaries only | Finding measurements and owner question out, answer text in | Key held by connector gateway, never on Sprite (approved, Gate 8) | Conversation unavailable state, bench unaffected (approved, Gate 4) | Gemini free tier, $0 within limits (approved, Gate 8) |
| GitHub | Public code link for submission | Source code and docs | Paul's account, commits as Paul (approved, Gate 8) | Submission blocked until repo public, no runtime effect | dr4ken-soul/Dwell on main, after Paul's explicit implementation authorisation (approved, Gate 8 and Gate 9) |

- User data collected: films dropped by the owner, extracted text and
  measurements, check history, conversation questions, setup folder reference
  (approved scope, Gate 1 and Gate 4).
- Sensitive data and handling: client films and their text are sensitive.
  Film file is processed on the Sprite and forgotten after processing,
  keeping only check history (approved, Gate 1). Frame evidence is kept with
  the check history so bench and share reports stay verifiable, and deleted
  with the check (approved, Gate 9).
- Persistence and deletion: history kept on the Sprite in SQLite (proposed
  store, approved retention, Gate 1). Deleting a check deletes its frame
  evidence and conversation messages with it (approved, Gate 9); delete
  control mechanics are a build-time detail (proposed). Dwell itself never
  deletes anything in Box (approved, Gate 4).
- Permission timing: Box connection requested inside guided setup at the
  point of clear value, with explanation before the connect step (approved,
  Gate 4 setup flow; draft copy approved at Gate 9).
- Share link scope: read-only single report, no login, no history, no setup,
  no re-check. Anyone with the link can read that report and use
  conversation. No expiry during the hackathon, revocable by Paul from
  history (approved, Gate 1 and Gate 9).
- Owner surface protection: history, setup and re-check are protected by a
  private owner link with a secret token only Paul holds (approved, Gate 9).
- Secrets handling: no secret in frontend source, repository or Sprite
  filesystem. Box and Gemini credentials live in the Sprites connector
  gateway. Keys entered through secure routes, never in chat (approved,
  Gate 8).
- Analytics, tracking, payments, reader accounts: none (approved, Gate 1 and
  Gate 4 boundaries).
- Security and privacy sources reviewed: Fly, Box and Gemini official
  material checked 2026-12-28 for plan limits and connector credential
  handling (approved plan, Gate 8). Live account behaviour unverified until
  implementation.

## 7. Component and code organization

Stack: Python standard library plus vanilla web, CSS custom properties, no
build step (approved, Gate 8). Folder layout is proposed.

```text
dwell/
├── agent/
│   ├── intake.py        Box folder watch through connector
│   ├── measure.py       FFmpeg frames, Tesseract OCR, dwell and crop logic
│   ├── verdict.py       pass, caution, fail, uncertain rules
│   ├── report.py        report and summary generation, Box write-back
│   └── store.py         SQLite checks, findings, history, setup
├── server/
│   ├── app.py           HTTP server, routes, share links
│   ├── conversation.py  Gemini connector calls, cited answers
│   └── pages.py         landing, bench, history, setup rendering
├── web/
│   ├── css/             tokens and component styles, custom properties
│   ├── js/              scrub, reel, tabs, sheet, conversation client
│   ├── icons/           hand-authored inline SVG symbols
│   └── fonts/           Space Grotesk, Inter, JetBrains Mono, self-hosted
└── sample/              labelled sample film and planted-fault check data
```

| Module or component | Responsibility | Inputs or outputs | State owner | Reuse boundary |
|---|---|---|---|---|
| Intake watcher | Detect new films, start checks once | Box listing in, check rows out | Agent | Agent only |
| Measurement pipeline | Frames, OCR, dwell, crop, contrast inputs | Film in, cards and findings out | Agent | Agent only, deterministic, no model |
| Verdict rules | Apply approved thresholds | Measurements in, verdicts out | Agent | Shared by report and bench data |
| Report writer | Bench data, Box report and summary | Findings in, files out | Agent | One writer, idempotent per check |
| Web server | Routes, share scope, owner token guard (approved, Gate 9) | HTTP in, pages and JSON out | Server | All surfaces |
| Bench client | Reel, findings rail, crop tabs, readouts | Report data in, selection state out | Bench route | Bench and share bench, read-only flag |
| Conversation client | Ask, pending, answer, retry | Question out, cited answer in | Bench route | Owner bench and share bench (approved, Gate 9) |
| Landing client | Hero scrub, layered story, feature anchor | Sample frames in, scroll state out | Landing route | Landing only |
| Token stylesheet | Gate 6 tokens, light and dark themes | Custom properties | Shared | Every surface |

- Existing components or tokens to preserve: none, greenfield after Paul's
  explicit implementation authorisation (approved, Gate 8 and Gate 9).
- New reusable components: readout rail, finding row, verdict badge with word
  and icon, crop tab set. Reuse is real across bench, share bench and landing
  sample (proposed).
- Media lifecycle owner: bench client owns reel and frame rendering, landing
  client owns hero scrub; both pause offscreen and honour reduced motion
  (approved, Gate 6).
- Form and validation owner: setup client plus server validation, errors
  tied to fields, input preserved (proposed, from Gate 4 rules).
- Error boundary owner: server renders named error states; client never
  shows a blank bench on data failure (proposed, from Gate 4 named-error
  rule).

## 8. Platform, accessibility, and responsive behavior

| Platform or viewport | Layout or behaviour change | Navigation or safe area | Input differences | Special fallback |
|---|---|---|---|---|
| Desktop, wide | Full bench, findings rail beside frame, readout rails (approved, Gate 5) | Floating toolbar landing, contextual bench bar (approved, Gate 3) | Pointer and keyboard first (approved, Gate 2) | No WebGL dependency (approved, Gate 2) |
| Tablet | Bench stacked with rail below frame (proposed) | Same toolbar and contextual bar | Touch and pointer | Flat screenshot fallback for device showcase (approved, Gate 7) |
| Phone, 360 CSS pixels and checked at 320 | Stacked reading surface, every verdict readable (approved, Gate 2) | Disclosure navigation, finding bottom sheet (approved, Gate 4 and Gate 5) | Touch targets sized for fingers, tap and drag reel | Reduced-motion stepped frames (approved, Gate 6) |
| Current Chrome, Edge, Firefox, Safari, last two versions | Same behaviour, no legacy support (approved, Gate 2) | Browser back, refresh, direct links predictable (approved, Gate 2) | Pinch zoom enabled (approved, Gate 2) | Poster frame if scrub media fails (approved, Gate 6) |

- Semantic structure and accessible names: landmarks, headings in reading
  order, labelled controls, icon-only actions named (proposed detail, WCAG
  2.2 AA target approved, Gate 2).
- Focus entry and return: sheet and disclosure move focus in and return it
  to the opener; visible focus on every control including over frames
  (approved, Gate 4).
- Screen-reader announcements: analysis stage, verdict ready, selected
  finding, crop change, share copied, conversation answer, without stealing
  focus (proposed, from Gate 4 feedback rules).
- Keyboard behaviour: full bench operation, arrow frame steps, shift plus
  arrows one second, finding and tab navigation, Escape closes overlays
  (approved, Gate 4).
- Contrast and non-colour cues: status always colour plus word plus icon;
  contrast checked on text over film frames, both themes (approved, Gate 6).
- Text scaling and zoom: pinch zoom enabled, layout survives enlarged text
  (approved, Gate 2).
- Reduced-motion equivalent: state changes kept, decorative movement
  removed, scrub becomes stepped frames with buttons (approved, Gate 6).
- Non-visual equivalent: every verdict, measurement and fix exists as real
  selectable text; frames have text alternatives naming timestamp and card
  (approved, Gate 2; alt wording proposed).
- Platform guidance checked: WCAG 2.2 AA as target (approved, Gate 2). No
  compliance claim is made from this blueprint; verification happens on the
  built product (proposed verification, Gate 8 review tooling).

## 9. Visual and motion linkage

Exact composition, copy, tokens, styles, asset briefs and motion contracts
live in FRONTEND_SPEC.md. This section links, it does not duplicate.

- Identity fingerprint: measurement instrument for motion typography, promise
  to prove every word can be read, dials 6, 4, 8 (approved, Gate 0).
- Signature interaction: one selected finding drives frame, crops, readouts,
  reel and conversation together; readout rails frame every frame (approved,
  Gate 0, Gate 4, Gate 5).
- Shared selection contract: selected finding ID in URL, all dependent views
  derive from it, no copied state (approved, Gate 4; URL mechanism proposed).
- Motion system owner and cleanup: native CSS and WAAPI, one timeline owner
  per property, interruptible, offscreen pausing, reduced-motion paths
  (approved, Gate 6 and Gate 8).
- Exact component and style definitions: FRONTEND_SPEC.md, CSS custom
  property tokens, no Tailwind (approved, Gate 8).
- Visual assets and provenance: real sample frames, real sourced texture with
  licence recorded, real device showcase with flat fallback, wordmark only
  (approved, Gate 7). Asset manifest lives in FRONTEND_SPEC.md (proposed).

## 10. Dependencies, tools, and install plan

Specifications are approved. Nothing is installed, connected or created
before Paul explicitly authorises implementation (approved, Paul's brief
rule 3.4.12, Gate 8 and Gate 9 hold). Install commands are therefore not
listed as instructions here; exact commands come from current upstream
documentation at implementation time (proposed process).

| Tool or service | Category | Task it enables | Why current stack is insufficient | Version or licence | Install scope | Files changed, auth, cost |
|---|---|---|---|---|---|---|
| Python standard library | Runtime | Agent, server, SQLite history | Nothing else needed, it is the stack | 3.12, PSF licence (approved, Gate 8) | Sprite image or system package, after authorisation | Repo code only, no auth, $0 |
| FFmpeg and ffprobe | CLI | Frame extraction, duration, crop simulation | Python cannot decode film alone | 9.1, LGPL or GPL by build (approved, Gate 8) | Sprite system package, after authorisation | No auth, $0, tested locally 2026-12-28 |
| Tesseract | CLI | OCR burned-in text with boxes and confidence | Measurement needs real pixel text | 5.3.4, Apache-2.0 (approved, Gate 8) | Sprite system package, after authorisation | No auth, $0, tested locally 2026-12-28 |
| Fly.io Sprite | Service | Host agent, serve web surfaces | Product must run on a Sprite by hackathon rule | Fly terms, $1 no-card credit, 7 days (approved, Gate 8) | Account created only on Paul's explicit go | No card, light sleeping use |
| Box connector | Service | Intake watch, film download, report write-back | Hackathon requires a connector, Box is the chosen surface | Box Free Developer, 10 GB, 10,000 calls a month (approved, Gate 8) | Account and connector only on Paul's explicit go | Credential in connector gateway, $0 within limits |
| Gemini connector | Service | Conversation answers, fix summaries | Wording help only, never measurement | Free tier model (approved, Gate 8) | Key through secure route only on Paul's explicit go | Key in connector gateway, $0 within limits |
| Space Grotesk, Inter, JetBrains Mono | Assets | Display, body, numeral type roles | System fonts would lose instrument character | Open licence, self-hosted (approved, Gate 6) | Font files in repo, after authorisation | No auth, $0 |
| GitHub | Service | Public code link for submission | Submission requires code link | Paul's account (approved, Gate 8) | Repo created only after Paul's explicit implementation authorisation | Commits as Paul, $0 |

- No other runtime dependency, component registry, agent skill or MCP server
  is approved (approved, Gate 8). Anything new needs Paul's approval with
  task, licence, cost and security stated first.
- Browser review uses the existing browser here; no Playwright install
  proposed unless a check cannot be done without it and Paul approves
  (approved, Gate 8).

## 11. Loading, failure, and lifecycle

Agent lifecycle material lives in this section, per the placement note in
section 1 (approved placement, Paul's brief).

| Resource or operation | Loading behaviour | Timeout or error | Fallback | Retry or cleanup |
|---|---|---|---|---|
| Sprite wake on request | Bench shows waking or analysing stage honestly, no fake percentage (approved, Gate 4) | Wake failure names the problem and next step (proposed) | Last loaded report stays readable (approved, Gate 4) | Retry request; Sprite sleeps when idle to protect credit (approved, Gate 8) |
| Box intake poll | Waiting for film state | Connector failure pauses intake, state kept (approved, Gate 4) | Manual re-check once connector returns | Retry with duplicate protection |
| Film download and decode | Analysing stage named with elapsed time | Unreadable or unsupported film state, no partial verdict as complete (approved, Gate 4) | Named error, drop supported export | Re-check after replacing film |
| Frame extraction and OCR | Stage updates per phase (proposed phases) | Stage failure named | Uncertain cards shown with frames, never invented readings (approved, Gate 1) | Re-check; temporary frames cleaned after processing (proposed) |
| Report write-back to Box | Verdict ready on Sprite first | Upload failure keeps report on Sprite | Bench and share link still work | Idempotent retry writes same report |
| Bench report load | Skeleton readouts only where layout would jump (proposed) | Named load failure with retry | Cached completed report where available (proposed) | Safe retry, read-only |
| Frame evidence images | Poster or previous frame retained until next decodes (proposed) | Missing frame shows timestamp and verdict text | Text verdict never depends on image | Retry load |
| Hero scrub media | Poster frame first, scrub when frames ready (approved, Gate 6) | Media failure leaves poster and verdict text | Reduced-motion stepped frames (approved, Gate 6) | No retry loop |
| Conversation call | Pending state in workspace | Unavailable state, measurements stay (approved, Gate 4) | Read measurements directly | Retry, draft preserved |
| Connection drop | Offline notice, last report readable (approved, Gate 4) | Stale stage data marked as last known (proposed) | Read-only loaded report | Reconnect refreshes, stale responses ignored (approved, Gate 4) |
| Route change mid-analysis | Analysis continues on Sprite (approved, Gate 4) | None | Return shows current stage | No cancellation from navigation |
| Duplicate film drop | Existing running check named | Second analysis refused or joined (approved, Gate 4) | Open running check | One active check per film version (proposed) |
| Superseded report | New check replaces current view after confirmation | Old report stays dated in history (approved, Gate 4) | Open old report from history | No deletion by Dwell (approved, Gate 4) |

- Visibility and cleanup: hero scrub, reel rendering and polling pause when
  the page is hidden or surfaces are offscreen; observers, listeners and
  timers are disposed on route change (proposed implementation contract,
  motion rules approved Gate 6).
- Credit lifecycle: the $1 no-card credit expires after 7 days and light
  sleeping use is the plan. Account creation timing must protect the
  submission window, and expiry behaviour must be stated honestly in setup
  copy (approved facts, Gate 8; draft copy approved at Gate 9).
- Font and texture loading: text remains readable before fonts load, texture
  is decorative and never blocks verdict content (proposed).

## 12. Implementation sequence

Sequence is proposed within approved constraints. Specifications are
approved; nothing starts before Paul's explicit build authorisation, which
he has held for now (approved, Paul's brief and Gate 9). Deadline for every step: submission before 09:00 Lagos 2 Jan 2027
(approved, Gates 0 to 9).

| Order | Milestone | Prerequisite | User-visible result | Dependency or tool needed |
|---|---|---|---|---|
| 1 | Coded visual build from FRONTEND_SPEC.md: landing, bench, history, setup, share, states, screenshot-checked at 320, 360, tablet and desktop, both themes, keyboard and reduced motion | Paul's explicit implementation authorisation | Coded surfaces matching spec tokens, copy, spacing and states | Vanilla web, existing browser |
| 2 | Reference and texture research recorded with licences | Paul's explicit implementation authorisation | Reference record, texture asset with licence | Discovery sources, licensed texture library |
| 3 | Accounts on Paul's explicit go each: Fly no card, Box Free Developer, Gemini free tier; connectors configured, keys in gateway | Paul's go per account | Sprite exists, Box folder linked, conversation key held off Sprite | Fly, Box, Gemini |
| 4 | Repository created public, dr4ken-soul/Dwell on main, commits as Paul | Paul's explicit implementation authorisation | Code link exists for submission | GitHub |
| 5 | Agent core: intake, FFmpeg frames, Tesseract OCR, dwell and crop verdicts, SQLite history, Box write-back | Steps 3 and 4 | Dropped film produces a real verdict and Box report | Python, FFmpeg, Tesseract, Box connector |
| 6 | Bench and share bench: reel, findings rail, crop tabs, conversation, sheet | Steps 1 and 5 | Report readable and scrubbable, share link works | Vanilla web, Gemini connector |
| 7 | History and setup screens with owner token protection, share revocation, check deletion | Step 6 | Past checks reopen, guided connection works, owner-only routes guarded | Vanilla web |
| 8 | Landing: hero scrub, feature sequence, layered story, device showcase, contained artwork footer | Steps 1, 2 and 6 for real captures | Judges see product story with real evidence | Sample film, texture, captures |
| 9 | Sample demo film with planted faults, labelled sample, end-to-end run | Step 5 | Demo catches every planted fault live | Sample film |
| 10 | Verification: 320, 360, tablet, desktop, keyboard, reduced motion, both themes, failure states | Steps 6 to 9 | Checked product, defects fixed | Existing browser |
| 11 | Demo post and submission: code link, public demo post tagging the organiser as rules require, short description | Step 10 | Submitted before 09:00 Lagos 2 Jan 2027 | X or Reddit, per account availability |

- Independent work: reference research can run beside agent core and the
  coded visual build (proposed).
- Verification requested: browser checks at named widths, keyboard and
  reduced-motion passes, failure-state checks (approved, Gate 8). No other
  test tooling approved.

## 13. Acceptance criteria and consistency review

Checked against this blueprint and the approved gate record on 2026-12-28. Items needing
the built product or FRONTEND_SPEC.md are marked as such, not claimed done.

- [x] Every approved route, screen and primary flow exists in the
  architecture: landing, bench, history, setup, share bench, eight Gate 4
  flows (approved, Gate 3 and Gate 4).
- [x] State ownership is clear and selected content cannot drift: one
  selected finding ID drives frame, crops, readouts, reel and conversation
  (approved, Gate 4).
- [x] Data, permissions and side effects match project truth: reads Box,
  analyses, writes report back, serves share links, never edits, deletes or
  sends (approved, Gate 4). Endpoint shapes are proposed, not claimed live.
- [x] Loading, empty, success, error, offline, cancel and recovery covered
  where reachable: section 4 transitions and section 11 lifecycle (approved
  states, Gate 4).
- [x] Back, refresh, deep link and return behaviour consistent: finding
  links, refresh preservation, history restore, setup never reopens
  (approved, Gate 4).
- [x] Gestures have a clear owner and accessible alternative: section 3
  ownership table, keyboard equivalents for scrub and selection (approved,
  Gate 4).
- [x] Security, privacy, data handling, licensing and integrations explicit:
  credentials off Sprite, film forgotten, share scope and retention decided
  at Gate 9 and stated in sections 2, 5 and 6 (approved boundaries, Gate 1,
  Gate 4, Gate 8, Gate 9).
- [x] Every dependency, skill, CLI or MCP has a concrete role and verified
  source: section 10, checked 2026-12-28, no extra items approved (Gate 8).
- [x] FRONTEND_SPEC.md and this blueprint agree on routes, copy, state,
  assets, input, motion and breakpoints: cross-checked at section level at
  Gate 9, routes, screens, states, patterns and breakpoints match
  (approved, Gate 9).
- [x] Every build-time or deferred item is labelled proposed or deferred; no
  assumption is presented as confirmed, and no undecided item remains.

## 14. Open questions and handoff

Agent and submission handoff material lives in this section, per the
placement note in section 1 (approved placement, Paul's brief).

- Decided at Gate 9, no longer open:
  - Owner surface protection: private owner link with secret token.
  - Frame evidence kept with check history, deleted with the check.
  - Share links: no expiry during the hackathon, revocable from history,
    share readers may use conversation.
  - Conversation messages kept with the check, deleted with it.
  - CLAUDE.md and BUILD_GUIDE.md approved and created.
- Build-time details, proposed values approved as part of the documents and
  confirmed during implementation:
  - Contrast threshold value (proposed in FRONTEND_SPEC.md).
  - OCR confidence threshold for uncertain (proposed in FRONTEND_SPEC.md).
  - Exact supported film formats (proposed in FRONTEND_SPEC.md).
  - Route paths, endpoint shapes, data field names, folder layout, token and
    revocation mechanics, polling and caching details (proposed in this
    blueprint).
- Approved assumptions: none presented as fact. Plan-approved accounts,
  connector behaviour and credit behaviour are stated as checked on
  2026-12-28 and unverified live until implementation (approved, Gate 8).
- Deferred scope: reference research results, texture asset selection with
  licence record, sample film production, measured contrast ratios,
  repository and account creation, all waiting on
  Paul's explicit implementation authorisation (deferred, Gate 7, Gate 8,
  Gate 9). Command surface, metrics, proof wall, device mockup tools and 3D
  are out of scope (approved, Gate 3, Gate 5, Gate 7).
- Deferred work, explained. Deferred means approved and planned, waiting on
  Paul's explicit implementation authorisation, not optional:
  1. Reference research (approved, Gate 7). What: study of real instrument
     and measurement interfaces. Where used: bench, rails, hero and footer
     design in FRONTEND_SPEC.md sections 5 and 6. How done: discovery
     sources Pinterest, Behance, Mobbin, Landdding, Motion In Design,
     Wonderlist, Footer.design and Backgrounds Supply, discovery only, each
     reference recorded with source, what to learn, what not to copy, and a
     side-by-side check. Acceptance: reference record per major surface, no
     copied branding, layout or copy.
  2. Texture selection with licence record (approved, Gate 7). What: one
     fine real macro texture. Where used: hero background, how it works grid
     backing, footer surround. How done: licensed library such as Unsplash
     or Pexels, licence checked for that exact asset and recorded, never
     generated. Acceptance: asset manifest names file, source and licence,
     solid fallback verified.
  3. Sample film production (approved, Gates 1 and 7). What: real rendered
     film with planted faults, labelled sample. Where used: hero scrub,
     sample report, end-to-end test and demo, sequence steps 8 and 9. How
     done: genuine launch-style film with known dwell, crop, interface-zone
     and contrast faults. Acceptance: agent catches every planted fault with
     the correct verdict, sample label visible everywhere it appears.
  4. Measured contrast ratios (approved, Gates 2 and 6). What: numeric
     contrast checks for all token pairings in both themes, including text
     over film frames. Where used: token sign-off and section 13 security
     and accessibility checks. How done: measured on built surfaces in
     implementation review, ratios recorded, values adjusted to WCAG 2.2 AA
     targets. Acceptance: recorded ratios meet 4.5 to 1 body and 3 to 1
     large text and status words, status never colour alone.
  5. Repository and account creation (approved plan, Gate 8). What: public
     repo dr4ken-soul/Dwell on main, Fly Free account with $1 no-card
     credit, Box Free Developer, Gemini free-tier key. Where used: repo is
     the submission code link, Fly hosts the Sprite, Box is intake and
     archive, Gemini is conversation wording only, sequence steps 3 and 4.
     How done: only after Paul's explicit authorisation and explicit go per
     account, no card, keys through secure routes into the connector
     gateway, Fly signup timed to the 7-day credit window and deadline.
     Acceptance: repo public with commits as Paul, Sprite live, Box watched,
     conversation answering, no card on any account.
- Research sources and dates: Fly Hack-mas, Fly pricing, Free plan and
  connector docs, Box pricing, Gemini model and free-tier material, all
  checked 2026-12-28 (approved plan, Gate 8). Reference and texture research
  still to run under Gate 7 approval, recorded with source, learn and
  not-copy notes.
- User approval status: Gates 0 to 9 closed. This blueprint and
  FRONTEND_SPEC.md were approved by Paul on 2026-12-28, including proposed
  values and draft copy. Implementation authorisation is separate from
  document approval, and Paul held it: not yet, nothing built, installed,
  created or connected (approved, Paul's brief and Gate 9).
- Next action: Paul gives explicit build authorisation when he chooses.
  First build step is then the coded visual build directly from
  FRONTEND_SPEC.md, screenshot-checked against the spec at 320, 360, tablet
  and desktop widths in both themes with keyboard and reduced-motion passes,
  followed by accounts only on Paul's explicit go each, inside the credit
  and deadline window ending 09:00 Lagos 2 Jan 2027. Coded visual QA is a
  build step in sequence step 1 and step 10, not a deferred item.

## Complete implementation rule

Specifications are approved. This rule applies only after Paul explicitly
authorises a complete build, which he has held for now (approved, Paul's
brief section 3.8 and Gate 9). It does not override the gate workflow.

Whenever Paul says "build completely," it means implementing everything from
beginning to end: every requested feature, function, integration,
configuration and deployment. This includes actual live integrations, not
just local implementations, mockups or partial builds.

Nothing should be skipped, postponed or left unfinished. Complete the
implementation, run all possible tests, verify functionality and fix any
issues found.

The only acceptable remaining steps are providing .env credentials or
secrets that require Paul's input, and final live testing or confirmation
that requires Paul's participation.

Never claim a task is complete while any implementation remains unfinished.
If genuinely blocked by an external dependency or permission, clearly
explain the blocker and what is needed.

Definition of done: everything requested is fully built, integrated both
locally and live, configured and verified, with nothing outstanding except
the explicitly permitted steps above.
