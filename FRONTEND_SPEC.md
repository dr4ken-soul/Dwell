# Dwell: Frontend Specification

Status labels used throughout, per Paul's brief: **approved**, **proposed**,
**undecided** or **deferred**, with the source noted beside each item. This
document was approved by Paul at Gate 9 on 2026-12-28, including the values
and copy inside it. It authorises no application code, packages, accounts or
service connections. Paul held implementation on 2026-12-28, so work resumes
only on his separate explicit authorisation.

## 1. Spec metadata

- **Project:** Dwell (approved, Gate 3, 2026-12-28). Abstract single word
  naming the measurement itself, dwell time. Collision noted: an unrelated
  Bible audio app uses the name (approved note, Gate 3).
- **Spec owner and date:** RAJIN for Paul A., 2026-12-28 (approved, Gate 9).
- **Status:** Approved by Paul at Gate 9 on 2026-12-28. Implementation held
  by Paul, not yet authorised.
- **Approved gates:** Gate 0 identity and dials, Gate 1 product task, Gate 2
  platform, Gate 3 information architecture and name, Gate 4 interaction
  contracts, Gate 5 composition, Gate 6 visual and motion system, Gate 7
  backgrounds and assets, Gate 8 technical plan. All closed 2026-12-28
  (approved, Gates 0 to 8).
- **Target output:** Responsive web app plus Sprite agent, not native
  (approved, Gate 2).
- **Requested scope:** Landing page, bench report, checks history, connect Box
  setup, share-link read-only bench (approved, Gate 3).
- **Out of scope:** Native apps, film editing, deleting or sending anything,
  3D anywhere, decorative video, stock illustration, generated imagery
  (approved, Gates 1, 4, 5 and 7).
- **Source repo:** New public repo dr4ken-soul/Dwell on main, created only
  after implementation authorisation, commits as Paul (approved plan, Gate 8).
  This spec currently lives in the project folder, not yet in that repo
  (deferred, implementation held by Paul).
- **Companion documents:** APP_BLUEPRINT.md approved at Gate 9; CLAUDE.md and
  BUILD_GUIDE.md approved and created 2026-12-28.
- **Deadline:** Hack-mas submission before midnight PST 1 Jan 2027, 09:00
  Lagos 2 Jan 2027 (approved fact, Gate 9).

### Evidence and assumptions

| Statement | Label | Source | Confidence or open question |
|---|---|---|---|
| Personal agent on a Fly.io Sprite, Box connector intake | approved | Gates 1 and 8 | Accounts not yet created, plan only |
| Reading time rule 0.4s plus 0.35s per word | approved | Gate 1 | Formula fixed by Paul |
| Frame extraction and OCR pipeline ran locally | approved fact | Gate 1 | No Box, Sprite or end-to-end run yet |
| Exact colour token values in section 4 | approved | Gate 9 document approval | Approved as written |
| Type scale numbers in section 4 | approved | Gate 9 document approval | Approved as written |
| Reference research results | deferred | Gate 7 | Research approved, results pending |
| Texture asset selection | deferred | Gate 7 | Real sourced, licence checked, not yet chosen |
| Sample film production | deferred | Gates 1 and 7 | Planted faults, labelled sample |
| Copy in section 6 | approved | Gate 9 document approval | Approved as written |
| Coded visual build checked against this spec | approved | Paul's direction, 2026-12-28 | Screenshots at 320, 360, tablet and desktop, both themes |

## 2. Product and user task

- **Product purpose:** Prove every word in a rendered motion film can be read,
  before the client sees it (approved promise, Gate 0).
- **Primary user:** Motion designers shipping launch films for tech clients,
  working alone, checking a render in the last minutes before sending or
  posting. Paul is user zero (approved, Gate 1).
- **Supporting users:** The client and Hack-mas judges reading a no-login share
  link (approved, Gate 1).
- **Primary task:** Drop the exported film into a Box folder and get a verdict
  on every burned-in text card, with timestamps and the exact fix (approved,
  Gate 1).
- **Most important action:** Open the report and see failing cards first, worst
  at the top, each with frame, measured dwell, required dwell and crop survival
  (approved, Gate 1).
- **Success outcome:** Every text card either passes reading time or is flagged
  with a fix before publishing. For the hackathon, a demo film with planted
  faults where the agent catches all of them live, submitted before the
  deadline (approved, Gate 1).
- **Constraints:** No card, no spend, free tiers only. Sprite light and
  sleeping when idle on the $1 no-card credit window. Agent never edits the
  film. Sprite processes and forgets, keeping only check history (approved,
  Gates 1 and 8).
- **Identity fingerprint:** Measurement instrument for motion typography.
  Timeline spine, selected frame large with crop overlays, findings rail, one
  selected timestamp driving every readout. Real film frames are the only
  imagery. Precise type character, tabular numerals, calm feedback-only motion
  (approved, Gate 0).
- **Design dials:** DESIGN_VARIANCE 6, structured bench layout with a
  recognisable identity. MOTION_INTENSITY 4, scrubbing and state feedback only.
  VISUAL_DENSITY 8, instrument packing of timestamps, dwell values and verdicts
  (approved, Gate 0).

### Business rules that change behaviour (approved, Gate 1)

- Reading time: required dwell equals 0.4 seconds plus 0.35 seconds per word.
  Pass at or above required. Caution within 20 percent below required. Fail
  beyond that.
- Crops checked: 9:16, 1:1 and 4:5 against the 16:9 master, including
  platform interface zones.
- Low OCR confidence means uncertain, never fail. The frame is shown and no
  reading is invented.
- The agent never edits the film. It reports and recommends.
- Films and reports stay in the user's Box. The Sprite keeps only check
  history.

### User journey

```text
Drop film in Box folder
  to agent wakes and analyses (stage named, no fake percentage)
  to verdict ready, failing cards first
  to select finding, frame and readouts move together
  to read fix, ask conversation about that finding
  to share read-only link, or re-check after fixing the film
Error branch: unreadable film, connector failure or uncertain card
  to named state, what to do next, retry without duplicate analysis
```

- Preserved on back, refresh and return: open report, selected finding,
  conversation text, history filters, list position and focus (approved,
  Gate 4).
- Permission-sensitive: connecting Box, creating accounts, any spend. None of
  these happen before Gate 9 authorisation (approved, Gates 8 and 9).
- Shown before action: re-check asks once because it replaces the current
  verdict view (approved, Gate 4).

### Route, access and return behaviour (approved, Gates 3 and 4)

| Route or surface | Entry condition | Direct-link behaviour | Back or close | State preserved |
|---|---|---|---|---|
| Landing | Public | Opens landing | Browser back normal | Scroll position |
| Bench report | Owner, or share-link reader read-only | Opens exact report | Back to history or landing with position restored | Selected finding, crop tab |
| Bench finding | Owner or share-link reader | Opens bench at that timestamp, finding selected | Back to bench state before deep link | Finding, crop, reel position |
| History | Owner only | Opens history | Back restores filters, position, focus | Filters, scroll, focus |
| Setup | Owner only | Opens current setup step | Back steps within setup, completed setup never reopens on back | Completed steps |

Route paths themselves are proposed in section 5 as build-time detail. No login
is required to read a share link (approved, Gate 1). Owner-only surfaces are
protected by a private owner link with a secret token (approved, Gate 9).
Share links have no expiry during the hackathon, are revocable from history,
and share readers may use conversation (approved, Gate 9).

## 3. Creative direction

- **Chosen concept:** Instrument bench. The whole product feels like a
  precision measuring instrument for motion typography (approved, Gate 5).
- **Why it fits:** The user is a motion designer under deadline pressure who
  needs measurements, not marketing. Readouts, rails and tabular numerals speak
  the language of the timeline they just exported from (approved rationale,
  Gates 0 and 5).
- **Recognisable feature:** Readout rails framing every frame, identifying
  Dwell in monochrome with no imagery (approved, Gate 5).
- **Aesthetic:** Industrial utilitarian plus cinematic. Instrument bench in
  the app, frame as light source on the landing hero (approved, Gate 6).
- **Trend signal:** None required as a label. Quiet utility and information
  craft informed the direction during gate work (approved direction, Gate 5).
- **What to avoid:** Card-grid feature walls, invented metrics or logos,
  decorative motion, generated frames, fake UI, colour-only verdicts, hover
  only actions, scroll-jacking (approved, Gates 1, 2, 4, 6 and 7).
- **Distinctiveness check:** Remove colour and imagery. The timeline spine,
  readout rails, findings rail and one-selected-finding synchronisation still
  identify the product and differ from a generic dashboard or landing template
  (approved test, Gate 5).

### Direction comparison record (approved, Gate 5)

| Candidate | What differs | Best fit | Tradeoff | Paul's choice |
|---|---|---|---|---|
| Instrument bench | Timeline spine, readout rails, dense bench | Repeat use, measurement identity | Density can intimidate at first glance | Chosen |
| Editorial verdict | Oversized verdict statement, calmer bench | Shareable report reading | Slower repeat scanning | Not chosen |
| Film-strip field | Frames as layout material, lit selected frame | Visual memorability | Verdict hierarchy fights imagery | Not chosen |

Reference evidence: research into instrument and measurement interface
references was approved at Gate 7 and is deferred. No reference result is
claimed in this document. When research lands, each reference will record source,
what to learn, what not to copy, and a side-by-side check against the result
(approved method, Gate 7; results deferred).

## 4. Platform and design system

- **Platform:** Responsive web app served by the Sprite, plus the agent behind
  it. Not native, no native conventions claimed (approved, Gate 2).
- **Devices:** Desktop full bench, tablet full bench, phone stacked reading
  surface. Minimum viewport 360 CSS pixels, checked at 320 (approved, Gate 2).
- **Browsers:** Current Chrome, Edge, Firefox and Safari, last two major
  versions. No WebGL dependency (approved, Gate 2).
- **Inputs:** Pointer and keyboard first, touch fully supported, keyboard
  equivalent for every scrub action (approved, Gate 2).
- **Stack:** Python plus vanilla web, CSS custom properties, no build step,
  native CSS and WAAPI motion (approved, Gate 8).
- **Navigation model:** Floating toolbar on landing, contextual navigation in
  the bench, ordinary links, predictable back, refresh and direct links, pinch
  zoom enabled (approved, Gates 2 and 3).

### Shared overlay and motion contract

One z-index map for the whole product (approved principle, Gate 6; exact values
approved at Gate 9):

| Layer | Approved z-index | Owner | Pointer behaviour |
|---|---:|---|---|
| Page content | 0 | Route | Normal |
| Sticky readout rails and timeline | 10 | Bench | Normal, never covers frame centre |
| Floating toolbar | 40 | Landing and app shell | Normal, compact on phone |
| Phone finding sheet | 60 | Bench | Sheet scrolls, page scroll locked beneath |
| Navigation disclosure | 70 | Toolbar | Outside press closes |
| Dialog, including re-check confirm | 80 | Invoking surface | Focus trapped, Escape cancels |
| Toast and status announcements | 90 | App shell | Non-blocking, never the only feedback |

Motion tokens are defined once in section 7 (approved grammar, Gate 6;
durations and easing approved at Gate 9). Status announcements use one live region
plus visible inline status, never toast alone (approved, Gate 4).

### Design tokens

Token roles, palette strategy and status behaviour are approved (Gate 6).
Literal values below were approved by Paul at Gate 9. Restrained palette:
neutral dark surfaces, one signal accent reserved for the selected finding and
primary action. Status always colour plus word plus icon, never colour alone.
Light theme included for report reading in bright rooms, same tokens remapped.

Dark theme, approved values:

| Token | Approved value | Use |
|---|---|---|
| --surface | #0B0D0F | Page and bench ground |
| --surface-raised | #12161A | Panels, findings rail, toolbar |
| --surface-overlay | #171D23 | Sheet, dialog, disclosure |
| --border | #262E36 | Hairline rules and panel edges |
| --text | #EDF1F4 | Primary text |
| --text-muted | #9AA7B2 | Secondary text, labels |
| --accent | #59D6C9 | Selected finding, primary action, focus ring base |
| --accent-ink | #06231F | Text on accent fills |
| --status-pass | #3ECF7A | Pass, always with word and icon |
| --status-caution | #FFB224 | Caution, always with word and icon |
| --status-fail | #FF5A52 | Fail, always with word and icon |
| --status-uncertain | #A78BFA | Uncertain, always with word and icon |
| --frame-glow | rgba(89, 214, 201, 0.14) | Cinematic glow around hero frame only |

Light theme remap, approved values:

| Token | Approved value | Use |
|---|---|---|
| --surface | #F4F5F3 | Page and bench ground |
| --surface-raised | #FFFFFF | Panels, findings rail, toolbar |
| --surface-overlay | #FFFFFF | Sheet, dialog, disclosure |
| --border | #D5DAD6 | Hairline rules and panel edges |
| --text | #14181C | Primary text |
| --text-muted | #55606A | Secondary text, labels |
| --accent | #007A6E | Selected finding, primary action |
| --accent-ink | #FFFFFF | Text on accent fills |
| --status-pass | #137333 | Pass with word and icon |
| --status-caution | #8A5A00 | Caution with word and icon |
| --status-fail | #B3261E | Fail with word and icon |
| --status-uncertain | #5E35B1 | Uncertain with word and icon |
| --frame-glow | rgba(0, 122, 110, 0.10) | Hero frame glow, light theme |

Contrast notes, approved checks before implementation sign-off: body text on
surface and surface-raised must meet WCAG 2.2 AA 4.5 to 1 in both themes.
Large display text and status words must meet 3 to 1 minimum, with the word
and icon carrying meaning regardless. Accent on dark surface is for selection,
focus and large elements; small accent text uses the light theme accent value
or text colour instead. Text over film frames sits on a solid or sufficiently
opaque backing panel, never directly on moving imagery without a contrast
check against the lightest and darkest frames. Exact measured ratios are
deferred to implementation review and must be recorded, not assumed.

Typography roles approved (Gate 6): Space Grotesk display, Inter body and
interface, JetBrains Mono numerals, timestamps and readouts. Open licence,
self-hosted. Scale numbers approved at Gate 9:

| Role | Approved size and line height | Weight | Use |
|---|---|---|---|
| Display XL | clamp(2.75rem, 6vw, 4.5rem), 1.02 | 600 | Hero verdict line |
| Display L | clamp(2rem, 4vw, 3rem), 1.05 | 600 | Section headings |
| Display M | 1.5rem, 1.15 | 600 | Bench finding statement |
| Body | 1rem, 1.55 | 400 | Reading text |
| Body small | 0.875rem, 1.5 | 400 | Rail text, help text |
| Label | 0.75rem, 1.3, letter-spacing 0.08em, uppercase | 600 | Rail labels, eyebrow labels |
| Readout | 0.875rem mono, 1.4, tabular | 500 | Dwell values, timestamps |
| Readout large | 1.25rem mono, 1.2, tabular | 600 | Selected finding values |

Spacing scale approved (Gate 6): 4, 8, 12, 16, 24, 32, 48, 64 pixels, exposed
as --space-1 to --space-8 in that order (proposed token names). Bench dense,
landing calmer. Landing measured column maximum 72rem (proposed). Bench full
width with rails (approved, Gate 6).

Shape and elevation approved (Gate 6): hairline 1px borders over shadows,
small panel radius approved 8px, square corners on frame and readout elements,
elevation only for floating toolbar, sheet and dialog. Approved shadow for
those three only: 0 12px 32px rgba(0, 0, 0, 0.35) dark theme, 0 12px 32px
rgba(20, 24, 28, 0.16) light theme.

### Brand marks and icons

- **Wordmark:** Typographic only. Dwell set in Space Grotesk, with a mono
  dwell-time readout beside it in the toolbar. Favicon is the letter D in the
  same treatment. No invented symbol or logo mark (approved, Gate 7).
- **Icons:** Hand-authored inline SVG, one family, one stroke weight
  (approved, Gate 6). Proposed construction: 24 by 24 viewBox, 1.75px stroke,
  round caps, currentColor, optical sizes 16, 20 and 24 pixels.
- **Icon set needed, proposed:** pass tick in frame, caution triangle, fail
  cross in frame, uncertain question mark in frame, play, pause, previous
  finding, next finding, crop, share, copy link, history, setup, close, back,
  disclosure chevron, retry, external Box folder.
- **Accessible names:** Every icon-only control has a visible label or
  aria-label naming the action, for example "Previous finding" (approved
  principle, Gates 2 and 4). Decorative icons are hidden from assistive
  technology. No emoji or typed symbols as icons (approved, brief section 3.7).

## 5. Information architecture and screens

Routes approved (Gate 3): landing, bench, history, setup. Path spellings
proposed:

```text
/                         Landing
/report/:reportId         Bench report, owner or share-link read-only
/report/:reportId/f/:findingId   Bench opened at one finding
/history                  Checks history, owner only
/setup                    Connect Box setup, owner only
```

### Screen inventory

| Screen or section | User purpose | Primary action | Key content or state | Recipe |
|---|---|---|---|---|
| Landing hero | See Dwell measure a real film | See the sample report | Scroll-scrubbed frames, live verdict readout | Scroll-led media sequence |
| How it works | Understand the three steps | Continue to sample | Layered story: drop, measure, verdict | Layered story |
| What it checks | See the four checks proven | Open sample bench | One anchor frame, checks change around it | Recipe 8 feature sequence |
| Sample verdict | Read a real labelled sample result | Open the sample report | Layered frames, failing card to fix to pass | Layered story |
| Footer closing | Decide to try Dwell | See the sample report | Contained real frame end frame | Recipe 16 contained artwork |
| Bench | Inspect every finding and fix | Select worst finding, read fix | Frame, rails, reel, findings rail, conversation | Recipes 17, 27, 23, example C |
| History | Find a past check | Open a report | Status-first list, filters | Recipe 18 browse to detail |
| Setup | Connect the Box folder | Complete guided steps | Progress, back, persist | Recipe 20 guided setup |
| Phone finding sheet | Read one finding near the thumb | Close or next finding | Finding detail sheet | Recipe 24 bottom task surface |
| Crop modes | Compare one frame across platform crops | Select 16:9, 9:16, 1:1 or 4:5 | One overlay and verdict update together | Recipe 13 tabbed explainer, approved Gate 5 |

Backgrounds per surface approved (Gate 7, hybrid premium): hero scroll-scrubbed
real frames with atmospheric gradient and fine real texture; how it works
coded grid over texture; what it checks solid surface with frame anchor; sample
verdict layered frames with glow; footer contained artwork with texture
surround; bench, history and setup solid instrument surfaces, coded grid only
inside timeline and crop overlays where it is measurement.

## 6. Page and screen specifications

Copy rule: all copy below was approved by Paul at Gate 9, including the Gate 0
promise as exact copy. No em dashes.
Sample data is labelled sample. No invented metrics, logos or testimonials.

### Shared element recipes, concrete CSS values approved

Styling is CSS custom properties with no build step (approved, Gate 8), so
these concrete values replace Tailwind class strings. Token roles are approved,
literal values approved in section 4.

| Element | Semantic structure | Concrete style values | States | Responsive |
|---|---|---|---|---|
| Floating toolbar | header, nav, wordmark link, link list, share action in bench context | position fixed; top 16px; left 50 percent; transform translateX(-50 percent); width min(72rem, calc(100 percent minus 32px)); display flex; gap var(--space-4); padding 10px 16px; background var(--surface-raised); border 1px solid var(--border); radius 8px; z-index 40 | Current link marked with accent underline and aria-current; focus ring 2px solid var(--accent), offset 2px | At 720px and below, links collapse to disclosure button; toolbar width calc(100 percent minus 16px); top 8px |
| Primary action | button or link, one per surface | background var(--accent); color var(--accent-ink); font Inter 600 0.9375rem; padding 12px 20px; radius 8px; border 1px solid transparent; min-height 44px | Hover brightness up 6 percent; focus ring as above; disabled muted with reason text | Full width only inside phone sheet and setup footer |
| Secondary action | button or link | background transparent; color var(--text); border 1px solid var(--border); padding 12px 20px; radius 8px; min-height 44px | Hover border var(--text-muted); focus ring as above | Same as primary |
| Readout rail | aside with label and mono values | background var(--surface-raised); border 1px solid var(--border); radius 0; padding var(--space-3); label style from section 4; values JetBrains Mono tabular | Selected value accent left border 3px; values never animate | Rails stack below frame on phone, order preserved |
| Finding row | button or link in findings rail list | display grid; grid-template-columns auto 1fr auto; gap var(--space-3); padding 12px; border-bottom 1px solid var(--border); text-align left; width 100 percent | Selected background var(--surface-overlay) with accent left border; status word and icon always present | Row height grows, timestamp and verdict stay on first line |
| Crop tab | tablist with tab buttons | padding 8px 14px; mono label; border 1px solid var(--border); radius 0; min-height 44px | Selected background var(--text); color var(--surface); aria-selected true | Tabs scroll horizontally on phone, selected stays visible |
| Status chip | span with icon and word | inline-flex; gap 6px; padding 4px 10px; border 1px solid currentColor; radius 999px; font 600 0.75rem uppercase | Colour from status token, word and icon always present | Never shrinks below word plus icon |

### Landing page

- **Purpose:** Show Dwell measuring a real film, then route to the sample
  report (approved, Gate 3).
- **Entry:** Public, direct link, share from demo post (approved, Gate 3).
- **Lead:** Scroll-scrubbed sample frames with verdict readout beside the
  current frame (approved hero, Gate 3).
- **Reading order:** Wordmark and toolbar, verdict line, frame stage with
  rails, primary action, how it works, what it checks, sample verdict, footer
  closing (approved order, Gates 3 and 5).
- **Composition:** Hero stage maximum 72rem, frame 16:9, readout rails left
  and right on desktop, stacked below on phone. Atmospheric gradient and fine
  real texture behind, frame glow token only around the frame (approved,
  Gate 7).
- **Navigation:** Floating toolbar, wordmark left, links How it works, What it
  checks, Sample report. Mobile disclosure with ordinary links (approved,
  Gate 3; labels approved at Gate 9).
- **Primary action:** "See the sample report" (approved label), opens sample
  bench. **Secondary:** "How it works" (approved), scrolls to layered story.
- **Layering:** Texture and gradient at z-index 0, frame and rails above,
  toolbar 40.

Approved hero copy:
- Eyebrow: "Dwell. Reading time, measured." (approved)
- Headline: "Prove every word in your film can be read, before your client
  sees it." (approved promise, Gate 0, headline placement approved at Gate 9)
- Support line: "Drop a rendered launch film into Box. Dwell reads it frame by
  frame and reports every text card that flashes past too fast, sits under
  platform interface, or dies in the crop." (approved)
- Readout example beside frame, labelled sample: "Card 07. Dwell 0.5s.
  Required 1.6s. Fail." (approved sample wording, values from sample film when
  produced, deferred)

How it works, layered story, approved copy:
- Heading: "Three steps. No setup inside your timeline." (approved)
- Layer 1: "Drop the export in Box." Support: "Your rendered film goes in the
  watched folder. Nothing to install in your editing project." (approved)
- Layer 2: "Dwell measures every frame." Support: "Burned-in text is read from
  the pixels, timed card by card, and checked against 9:16, 1:1 and 4:5
  crops." (approved)
- Layer 3: "You get verdicts with fixes." Support: "Failing cards first, each
  with its frame, measured dwell, required dwell, and the exact change to
  make." (approved)

What it checks, feature sequence with changing anchor, approved copy:
- Heading: "One frame. Four checks." (approved)
- Reading time: "Each card needs 0.4 seconds plus 0.35 seconds per word.
  Shorter than that is flagged, with the shortfall in seconds." (approved,
  formula approved Gate 1)
- Crop survival: "Text is tested in 9:16, 1:1 and 4:5, including the zones
  platform interface covers." (approved)
- Contrast: "Text is measured against the pixels behind it, across the whole
  hold, not just the first frame." (approved)
- Uncertain handling: "If Dwell cannot read a card with confidence, it says
  so and shows the frame. It never invents a verdict." (approved, rule
  approved Gate 1)

Sample verdict, layered story, approved copy:
- Heading: "A sample report, faults planted on purpose." (approved, sample
  labelling approved Gate 1)
- Layers: fast card, measurement, fix, pass. Closing line: "This film was
  built to fail. Yours does not have to." (approved)
- Real device showcase sits here: bench capture in device frame, phone
  reading surface in phone frame, flat fallback, labelled prototype until the
  bench exists (approved, Gate 7).

Footer, contained artwork closing, approved copy:
- Central value repeated in different words: "Every word, given its time."
  (approved)
- Primary action: "See the sample report." Secondary links: How it works,
  What it checks, History, Setup. Plain legal line with year and Dwell name
  (approved). No footer video (approved, Gate 3).

### Bench report

- **Purpose:** Inspect every finding, understand the fix, share the report
  (approved, Gates 1 and 3).
- **Entry:** Owner from history or Box summary link, client or judge from
  share link read-only, finding deep link at a timestamp (approved, Gate 3).
- **Lead:** Worst failing finding selected by default, frame large, verdict
  statement above the frame (approved most important action, Gate 1; default
  selection proposed).
- **Composition:** Contextual toolbar with film name, verdict summary and share
  action. Main area frame with crop overlay and readout rails. Findings rail
  right on desktop. Reel strip below frame. Conversation panel below findings
  rail on desktop, below frame on phone (approved patterns, Gates 3 and 5;
  exact grid proposed: desktop columns minmax(0, 1fr) 24rem, gap
  var(--space-4), padding var(--space-4), toolbar offset top padding 88px).
- **One selected finding** drives frame, crop previews, dwell readouts, reel
  position, conversation context and URL finding segment. No stale combination
  is permitted (approved, Gate 4).
- **Primary action:** Read the fix for the selected finding. Secondary: share
  link copy, re-check with one confirmation, previous and next finding
  (approved, Gate 4).
- **Data shown per finding:** Timestamp, card text as read, word count,
  measured dwell seconds, required dwell seconds, shortfall, verdict word with
  icon, crop survival per ratio, contrast result, OCR confidence state,
  suggested fix (approved content, Gate 1; field order proposed).
- **Approved verdict copy patterns:**
  - Fail: "Fail. Card at 00:07 shows for 0.5s. It needs 1.6s. Hold it 1.1s
    longer, or cut four words." (approved pattern, values dynamic)
  - Caution: "Caution. Card at 00:12 is close. It shows for 1.3s and needs
    1.6s." (approved pattern)
  - Pass: "Pass. Every card in this film meets its reading time." (approved)
  - Uncertain: "Uncertain. Dwell could not read this card with confidence.
    The frame is shown so you can judge it yourself." (approved, rule approved
    Gate 1)
  - Crop fail: "Cut off in 9:16. This line sits outside the vertical crop."
    (approved pattern)
- **Analysing state copy, approved:** "Analysing launch-film.mp4. Reading
  frames." Stage names update, elapsed time shown, no fake percentage
  (approved behaviour, Gate 4).
- **Conversation:** Ask about the selected finding, answers cite measured
  values, asking never changes the verdict, unavailable state keeps all
  measurements visible with retry (approved, Gate 4). Approved placeholder:
  "Ask why this card failed." Approved unavailable copy: "Conversation is
  unavailable right now. Every measurement above still stands." Retry button
  labelled "Retry conversation." (approved)

### History

- **Purpose:** Find and reopen past checks (approved, Gate 3).
- **Composition:** Browse to detail list, status summary per film, filters for
  verdict and date, sort control, result count, empty state with reset
  (approved pattern, Gate 5; controls proposed).
- **Approved copy:** Heading "Checks." Empty state: "No checks yet. Drop a
  film in your Box folder and the first report will land here." (approved)
- **Behaviour:** Back restores filters, list position and focus. Superseded
  reports stay reachable and clearly dated (approved, Gate 4).

### Setup

- **Purpose:** Connect the Box folder in guided steps (approved, Gate 3).
- **Composition:** Progressive steps, progress shown, back always available,
  completed steps persist, primary action reachable on phone (approved,
  Gates 4 and 5).
- **Approved step copy:** "Connect Box." "Choose the watched folder." "Drop a
  test film." "Your first report." Each step states why access is requested
  before asking (approved wording, behaviour approved Gate 4).
- **Boundary:** Setup is specified only. Connecting Box happens after Paul's
  explicit implementation authorisation, which he has held (approved, Gate 9).

### Assets and image brief

| Asset | Role | Subject and composition | Safe area or crop | Source, licence, fallback |
|---|---|---|---|---|
| Sample film frames | Foreground proof and hero medium | Real rendered frames with burned-in text, planted faults labelled sample | 16:9 master, crops tested 9:16, 1:1, 4:5 | User-owned sample, production deferred; poster frame fallback |
| Fine texture | Background atmosphere | Macro material grain, quiet, behind hero and footer | Full bleed, copy-safe, low contrast | Real sourced premium texture, licence checked per asset, selection deferred; solid surface fallback |
| Atmospheric gradient | Background | Coded CSS gradient, frame glow token | Behind frame only | Coded, no asset, solid fallback |
| Coded grid | Background texture and measurement overlay | Hairline technical grid matching readout rails | How it works section, timeline, crop overlays | Coded CSS or SVG, no asset |
| Bench device showcase | Foreground proof | Real bench capture in device frame, phone surface in phone frame | Readable at landing width, flat fallback small screens | Authentic capture once built, labelled prototype before, approved Gate 7 |
| Wordmark and favicon | Brand | Dwell in Space Grotesk, mono readout, D favicon | Toolbar and browser tab | Typographic only, no invented mark, approved Gate 7 |
| Icons | Interface | Hand-authored inline SVG set in section 4 | 16, 20, 24 pixel optical sizes | Hand-authored, approved Gate 6 |

No stock illustration, no generated imagery, no decorative looping video, no
generated UI text anywhere (approved, Gate 7).

## 7. Interactions and state behaviour

All flows, failure behaviour, gestures, focus rules and states in this section
are approved (Gate 4). Exact gesture thresholds remain proposed build-time
detail; motion durations were approved at Gate 9.

### Interaction table

| Element | Trigger | State change | Feedback | Reverse or recovery | Keyboard or alternate |
|---|---|---|---|---|---|
| Film dropped in Box | New file in watched folder | Analysis starts, bench analysing | Film name, stage, elapsed time, no fake percentage | Leaving page does not cancel; return shows stage or verdict | Not applicable, agent initiated |
| Finding row | Tap, click, Enter | One selected finding updates frame, rails, reel, conversation, URL | Immediate selection, brief highlight, announced | Select another finding; back restores prior selection | Arrow keys move in rail, Enter selects |
| Reel strip | Horizontal drag or swipe | Frame moves, snap to text-card boundaries | Frame and timestamp update together | Drag back; selection retargets mid-drag from current position | Left and right arrows step one frame; shift plus arrows step one second; previous and next finding buttons |
| Crop tabs | Tap, click, arrow keys | One selected crop, overlay and verdict update | Selected tab state, announced | Select 16:9 to return to master | Tablist keyboard model, Home and End |
| Conversation ask | Submit question | Answer tied to selected finding, verdict unchanged | Pending state naming the finding, then cited answer | Retry on failure, measurements stay visible | Full keyboard form operation, labels visible |
| Share action | Tap or click | Report link copied | Visible confirmation plus live announcement, never toast only | Copy again any time | Button reachable by tab, Enter activates |
| Re-check | Tap or click | Confirmation dialog, then new analysis supersedes | Dialog names film and consequence | Cancel keeps current verdict; old report dated in history | Escape cancels, focus returns to opener |
| Setup steps | Continue and back | Step advances, completed steps persist | Progress and remaining effort shown | Back always available, completed setup never reopens on back | Full keyboard operation |
| History row | Tap, click, Enter | Opens bench report | Selection preserved for return | Back restores filters, position, focus | List keyboard navigation |
| Mobile disclosure | Tap menu button | Links disclosure opens | Focus moves in, expanded state announced | Escape, outside press or close returns focus to button | Button plus ordinary links |
| Phone finding sheet | Tap finding on phone | Bottom sheet with finding detail | Focus moves in, visible close control | Close button or Escape; outside press does not dismiss | Close reachable by tab, focus returns to row |

No stacked sheets or dialogs: at most one sheet, disclosure or dialog is open at a time, and opening one closes any other first (approved, Gate 4). Gesture ownership, approved rules with proposed thresholds: horizontal drag on
the reel belongs to the reel, vertical scroll belongs to the page, axis lock
after 8px movement (proposed). Pointer capture released on all exit paths.
Wheel over the reel scrolls the page, never the reel (proposed). Pinch zoom
stays enabled and belongs to the browser. No long press, no hover-only action.
Every gesture has a button or keyboard equivalent (approved, Gate 4).

### State inventory

Reachable states only (approved, Gate 4): waiting for film, analysing, verdict
ready, uncertain card, film unreadable, connector failure, conversation
unavailable, empty history, share link copied, setup incomplete, setup
complete, connection dropped with last report readable. No offline mode is
promised.

| Flow | Initial | Loading | Empty | Success | Error and retry | Stale handling |
|---|---|---|---|---|---|---|
| Analysis | Waiting for film | Stage named, elapsed shown | Not applicable | Verdict ready, failures first | Named error, next step, retry, duplicate analysis prevented | Newer check supersedes, older report dated |
| Conversation | Prompt for selected finding | Pending naming finding | No question yet | Answer citing measured values | Unavailable copy, retry, measurements visible | Answer for a deselected finding is discarded, never shown against a new selection |
| History | List or empty state | Skeleton rows with status text | Empty copy with reset | Report opens | Named load error with retry, filters kept | Older list response never overwrites newer filter result |
| Setup | First incomplete step | Step pending state | Not applicable | Setup complete, route to bench or history | Named step error, input preserved | Completed steps persist across refresh |

Transition rules, approved: analysis pending to ready, unreadable or connector
failure; failure to retry to pending with duplicate protection; verdict ready
to re-check confirmation to pending, cancel returns to verdict ready unchanged;
conversation pending to answer or unavailable, retry returns to pending for the
same selected finding only.

### Motion and transitions

Grammar approved (Gate 6): MOTION_INTENSITY 4, feedback and explanation only,
readouts and verdict words still, one timeline owner per property, interruptible,
reduced motion keeps every state change. Durations and easing approved at Gate 9:

| Motion | Trigger and purpose | Start to end | Duration and easing, approved | Reduced motion and interruption |
|---|---|---|---|---|
| Hero frame scrub | Scroll maps to exact sample frames, verdict updates beside frame | Frame index follows scroll progress across a pinned distance of 240vh maximum | Direct mapping, no easing, coalesced per animation frame | Stepped frames with previous and next buttons, poster still, no pinning trap |
| Layered story | Scroll reveals each layer in order | Layer opacity 0 to 1, translateY 24px to 0, settled state fully readable | 360ms, cubic-bezier(0.2, 0.8, 0.2, 1), one group at a time | All layers visible together, no transform |
| Feature anchor change | Section scroll or check selection | Anchor frame crossfades, readouts swap at midpoint | 240ms opacity, same easing | Instant swap, state announced |
| Finding selection | Select finding | Rail highlight and frame swap | 120ms highlight fade, frame swap immediate | Instant, announcement kept |
| Reel snap | Drag release | Reel settles to nearest card boundary | 180ms, cubic-bezier(0.2, 0.8, 0.2, 1), retargets on new input | Snap without animation, keyboard steps unchanged |
| Sheet and disclosure | Open and close | TranslateY 16px and opacity 0 to settled, reverse on close | 200ms, same easing, interruptible | Instant appearance, focus rules unchanged |
| Dialog | Open and close | Opacity 0 to 1, scale 0.98 to 1 | 160ms, same easing | Instant, focus trap unchanged |
| Analysis stage change | Stage updates | Text swap with brief highlight | 120ms highlight | Text swap only, announced |
| Toolbar state | Scroll or route change | Background and border settle | 160ms | Instant |

What stays still, approved: numerals, timestamps, dwell values, verdict words,
status chips, body copy. No stagger on every list, one entrance per visual
group. Continuous motion pauses offscreen and when the tab is hidden. Hero
scrub seeks only after frame metadata is ready, with poster fallback on load
failure or save-data (proposed handling, behaviour approved Gate 4).

## 8. Responsive and adaptive behaviour

Breakpoints and values proposed, behaviour approved (Gates 2 and 4). Minimum
360 CSS pixels, checked at 320. No horizontal overflow, no hover-only content,
content order and task priority preserved.

| Context | Layout change, proposed values | Navigation and input | Must remain visible |
|---|---|---|---|
| Small phone, 320 to 479px | Single column, frame full width 16:9, rails stacked below frame, findings list below rails, conversation last, padding 16px | Floating toolbar compact with disclosure, finding opens bottom sheet, crop tabs scroll horizontally | Verdict summary, worst finding, share action, selected frame |
| Large phone, 480 to 719px | Single column, larger frame, rails two columns where width allows | Same as small phone, sheet for finding detail | Same as small phone |
| Tablet, 720 to 1023px | Bench columns minmax(0, 1fr) 20rem, findings rail right, reel below frame | Toolbar full links, contextual bench controls | Frame, findings rail top, verdict summary |
| Desktop, 1024px and above | Bench columns minmax(0, 1fr) 24rem, landing column maximum 72rem, hero rails both sides of frame | Pointer and keyboard primary, full toolbar | Frame, both rails, findings, conversation entry |
| Landscape short viewport | Hero pin distance shortened, bench frame height capped at 62vh with rails scrolling independently | Reel and keyboard steps unchanged | Frame centre, verdict line, primary action |
| Larger text and zoom | Layout reflows to single column before text clips, rails wrap, no fixed heights on text containers | Pinch zoom enabled, targets stay 44px minimum | All verdict words, values and actions |

Hero crop rule: sample frames keep native 16:9 aspect, never cover-cropped
behind copy. Phone hero stacks verdict line above frame, readout below. Footer
artwork frame contained at source aspect on portrait, never cover-cropped
behind links (approved pattern behaviour, Gate 3 recipe 16).

## 9. Accessibility and usability requirements

Target WCAG 2.2 AA (approved, Gate 2). Compliance is not claimed from this
checklist; it is verified in implementation review.

- **Semantics:** Landmarks for header, nav, main and footer. Headings in
  reading order. Findings as a list of buttons or links. Crop control as a
  tablist. Reel as a labelled region with buttons. Conversation as a form with
  visible label (proposed structure, target approved).
- **Keyboard and focus order:** Toolbar, verdict summary, frame controls, crop
  tabs, findings rail, reel buttons, conversation, share. Focus visible with
  2px accent ring and 2px offset on every surface, including over frames where
  controls sit on backing panels (proposed values).
- **Focus management:** Disclosure and sheet move focus in on open and return
  it to the opener on close. Dialog traps focus, Escape cancels. Back restores
  focus in history (approved, Gate 4).
- **Announcements:** One polite live region for analysis stage, verdict ready,
  selection change, share copied and conversation answer ready. Status never
  by colour, position, animation or sound alone (approved, Gates 4 and 6).
- **Contrast:** Section 4 contrast notes apply in both themes. Status word and
  icon always accompany status colour (approved, Gate 6).
- **Touch targets:** 44px minimum height for primary controls, tabs and rows,
  spacing at least 8px between adjacent targets (proposed values).
- **Reduced motion:** Section 7 reduced-motion column applies throughout.
  Scrub becomes stepped frames, layers appear together, state changes kept
  (approved, Gate 6).
- **Text scaling and zoom:** Pinch zoom enabled, no user-scalable restriction,
  layout reflows at 200 percent zoom without horizontal scrolling (approved,
  Gate 2; reflow behaviour proposed).
- **Media alternatives:** Sample film frames carry alt text naming the card
  text and verdict where informative, empty alt where purely atmospheric
  texture. Interface text is always real and selectable, never baked into an
  image (approved principle, Gate 2).
- **Errors:** Named error, what happened, next useful step, input preserved,
  focus moved helpfully after failed submit (approved, Gate 4).

## 10. Technical approach and tools

All items approved as plan (Gate 8). Nothing installed, connected or created
by this document.

| Item | Category | Task | Version, licence, cost |
|---|---|---|---|
| Python standard library | Runtime | Agent, web server, SQLite check history | 3.12, PSF licence, $0, tested locally 2026-12-28 |
| FFmpeg and ffprobe | Runtime tool | Frame extraction, duration, crop simulation | 9.1, LGPL or GPL by build, $0, tested locally |
| Tesseract | Runtime tool | OCR of burned-in text with boxes and confidence | 5.3.4, Apache-2.0, $0, tested locally |
| Fly.io Sprite | External service | Agent host, serves landing, bench and share links | Fly terms, $1 no-card credit window, light sleeping use |
| Box connector | External service | Watch intake folder, write report and summary back | Free Developer, $0 within 10 GB and 10,000 calls a month, credential off Sprite |
| Gemini connector | External service | Conversation answers and plain-language fix summaries only, never measurements | Free tier, $0 within limits, key off Sprite |
| Space Grotesk, Inter, JetBrains Mono | Assets | Display, body, numerals | Open licence, self-hosted, $0 |

No other runtime dependency, component registry, agent skill or MCP server is
approved. Styling CSS custom properties, motion native CSS and WAAPI, no build
step. Repository dr4ken-soul/Dwell public on main after Gate 9 authorisation,
commits as Paul. Fly, Box and Gemini accounts are plan-approved only, each
needs Paul's explicit go at implementation, no card, keys through secure
routes, never in chat or source files. Performance intent, proposed: landing
poster first, frames lazy by scroll position, texture compressed and sized to
rendered dimensions, bench data small JSON per report, no WebGL, no large
JavaScript bundle because there is no framework bundle.

## 11. Acceptance criteria

Observable criteria. Visual and functional checks run at implementation review,
not claimed now.

- [ ] A film dropped in the Box folder produces a bench report with failing
  cards first, worst at top, each with frame, measured dwell, required dwell,
  crop survival and fix.
- [ ] Reading time verdicts follow 0.4s plus 0.35s per word, with caution
  within 20 percent below required and fail beyond it.
- [ ] Low OCR confidence shows uncertain with the frame, never a fail verdict.
- [ ] Selecting any finding updates frame, rails, reel, conversation context
  and URL together, with no stale combination visible at any point.
- [ ] Reel drag, arrow keys, shift plus arrows and previous and next finding
  buttons all reach the same frames, and page scroll is never trapped.
- [ ] Crop tabs 16:9, 9:16, 1:1 and 4:5 update overlay and verdict together,
  keyboard operable, selected state announced.
- [ ] Conversation answers cite the selected finding's measured values, and
  conversation failure leaves every measurement visible with retry.
- [ ] Share link opens the read-only bench with no login, finding link opens
  the bench at that timestamp, back and refresh preserve selection.
- [ ] Analysis shows named stages and elapsed time, never a fake percentage,
  and leaving the page does not cancel the job.
- [ ] Connector failure, unreadable film and duplicate submission follow Gate 4
  behaviour, with retry and no double analysis.
- [ ] Landing hero scrubs exact sample frames with verdict updates, poster and
  reduced-motion stepped alternative both work.
- [ ] Layouts hold at 320, 360, tablet and desktop widths with no horizontal
  overflow and no clipped verdict text. Coded surfaces are screenshot-checked
  against the tokens, copy, spacing and states in this spec at those widths,
  in both themes, with keyboard and reduced-motion passes.
- [ ] Keyboard-only completion of bench inspection, history opening, setup
  steps and share copy, with visible focus throughout.
- [ ] Reduced-motion pass keeps every state change and removes decorative
  movement.
- [ ] Sample data is labelled sample, bench captures are authentic or labelled
  prototype, texture licence is recorded, no invented metrics or logos appear.
- [ ] Status is never colour alone in either theme, contrast ratios recorded
  for both themes.
- [ ] No application code, account or connection exists before Paul's explicit
  implementation authorisation, which is currently held.

## 12. Handoff notes

- **Open questions for Paul:** None on approved content. Colour token values,
  type scale numbers, copy wording and motion durations were approved at
  Gate 9. Owner protection is decided: private owner link with secret token.
  Share links have no expiry during the hackathon, are revocable from history,
  and share readers may use conversation. Frame evidence and conversation
  messages are kept with the check and deleted with it. Route path spellings
  and gesture thresholds remain proposed build-time detail.
- **Deferred:** the five items explained in section 12.1 below. All deferred
  because implementation is held by Paul. Deferred means approved and planned,
  not optional and not forgotten: each item states what it is, where it is
  used, how it will be done, and the check that closes it.

### 12.1 Deferred work, explained

1. **Reference research (approved, Gate 7).** What: study of real instrument
   and measurement interfaces before building, so Dwell is built from
   measured real examples, never guessed shapes. Where used: bench layout,
   readout rails, findings rail, hero scrub and footer composition in
   sections 5 and 6. How done: discovery sources Pinterest, Behance, Mobbin,
   Landdding, Motion In Design, Wonderlist, Footer.design and Backgrounds
   Supply, discovery only with no asset rights taken; each selected reference
   records source, what to learn, what not to copy, and a side-by-side check
   of the finished surface against it at full size. Acceptance check: a
   reference record exists for every major surface, and no reference branding,
   layout or copy is copied.
2. **Texture selection with licence record (approved, Gate 7).** What: one
   fine real macro material texture for the hybrid premium backgrounds.
   Where used: behind the hero frame, under the coded grid in how it works,
   and as the footer surround, per section 5. How done: sourced from a
   licensed library such as Unsplash or Pexels, licence terms checked for
   that exact asset and recorded with source and date; never generated,
   never stock filler; compressed and sized to rendered dimensions.
   Acceptance check: asset table in section 6 names the file, source and
   licence, and the solid surface fallback still reads correctly without it.
3. **Sample film production (approved, Gates 1 and 7).** What: a real
   rendered motion film with faults planted on purpose, labelled sample
   everywhere. Where used: hero scroll scrub, sample verdict section, bench
   sample report, and the hackathon demo. How done: produced as a genuine
   launch-style film with known faults, a card held too briefly, text cut
   off in 9:16, text under a platform interface zone, and a low contrast
   card, so Dwell must catch each one; frames extracted from the real film,
   never generated. Acceptance check: every planted fault appears as the
   correct verdict in the sample report, and sample labelling is visible on
   every surface that shows it.
4. **Measured contrast ratios (approved, Gates 2 and 6).** What: numeric
   contrast measurement of every text and status pairing in section 4, in
   dark and light themes, including text over the lightest and darkest
   sample frames. Where used: token sign-off, status chips, readout rails
   and any text sitting over film frames. How done: measured on the built
   surfaces during implementation review, ratios recorded beside the tokens,
   values adjusted if a pairing misses WCAG 2.2 AA, 4.5 to 1 for body text
   and 3 to 1 for large text and status words. Acceptance check: recorded
   ratios for both themes meet the targets, and status is never colour alone.
5. **Repository and account creation (approved plan, Gate 8).** What: the
   public repo dr4ken-soul/Dwell on main, a Fly.io account on the Free plan
   with the one-time $1 no-card credit, a Box Free Developer account, and a
   Gemini free-tier key. Where used: repo holds code and these documents and
   is the submission code link; Fly hosts the Sprite; Box is intake and
   archive; Gemini powers conversation wording only. How done: only after
   Paul's explicit implementation authorisation, accounts only on his
   explicit go each, no card anywhere, keys entered through secure routes
   into the Sprites connector gateway, never in chat or source files;
   Fly signup timed so the 7-day credit window covers the submission
   deadline. Acceptance check: repo public with commits as Paul, Sprite
   serving the bench, Box folder watched, conversation answering, and no
   card added to any account.
- **Known risks:** OCR accuracy on stylised text, mitigated by uncertain state
  and controlled sample film. Hero scrub build cost, mitigated by poster and
  stepped fallback. Sprite credit window, mitigated by light sleeping design
  and no card. Gemini free-tier limits, mitigated by conversation-only use.
- **Implementation order, proposed:** coded visual build of landing, bench,
  history, setup and share surfaces directly from this spec, agent core with
  local test film, Box and Gemini connection, Sprite deployment, demo film
  and submission assets. Order is proposed, scope is approved. Coded visual
  QA is a build step, not a deferred item: every coded surface is
  screenshot-checked against this spec at 320, 360, tablet and desktop
  widths, in both themes, with keyboard and reduced-motion passes, and
  defects are fixed in code.

## 13. Spec completeness check

Answered honestly against the template checklist. Unchecked items are open
because they depend on deferred work while implementation is held, not
silently assumed.

- [x] Every requested route, screen, section and important state is
  represented. Landing, bench, history, setup, share bench, phone sheet and
  Gate 4 states are specified.
- [x] Each primary action has trigger, outcome, feedback and recovery.
  Section 7 interaction table covers all eight approved flows.
- [x] Data sources, calculations, permissions and side effects are truthful.
  Reading time formula, crop set, uncertain rule and real-actions boundary are
  approved Gate 1 and Gate 4 rules. Owner protection by private owner link
  with secret token was decided at Gate 9.
- [x] User-facing copy final where supplied. All copy in section 6 was
  approved by Paul at Gate 9, unknown facts marked.
- [x] Custom interactive systems specify inputs, outputs, constraints,
  lifecycle, reduced-motion and failure fallback, and responsive behaviour.
  Hero scrub, reel, layered story and conversation are specified in sections
  6 to 8.
- [x] Every visually important component has concrete CSS values, shared
  recipes defined once. Section 6 shared recipes plus section 4 tokens.
  Literal token values were approved at Gate 9.
- [x] Custom motion has initial and final values, trigger, timing, easing,
  interruption and reduced-motion fallback. Section 7 motion table, durations
  approved at Gate 9.
- [x] Breakpoints and responsive changes are concrete. Section 8 table with
  320, 360, tablet and desktop behaviour.
- [ ] Assets state role, provenance, crop and fallback. Roles, crops and
  fallbacks are specified. Texture provenance and sample film are deferred, so
  this item stays open until selection and production land.
- [x] The spec distinguishes approved, proposed, undecided and deferred items
  with sources throughout, per Paul's brief.
- [x] Every tool and service has a named job and reason, unused options remain
  uninstalled. Section 10 table, Gate 8 approved plan only.
- [x] No example prompt, recipe or project-specific value has silently become
  a requirement. Recipes are named as approved pattern choices, example
  documents contributed structure only.
- [x] Formulas, units, breakpoints, thresholds and acceptance criteria agree.
  Reading time formula, crop ratios, spacing scale, z-index map and state list
  are consistent across sections.
- [x] Parent and nested surfaces have clear input ownership. Gesture ownership,
  sheet and disclosure close rules, focus return and cancellation are in
  section 7.
- [x] Dependent selection surfaces read from one source of truth. One selected
  finding drives frame, rails, reel, conversation and URL, stale answers
  discarded.
- [ ] Spec saved in the project repository. Saved at the project path and
  approved at Gate 9. Repository creation is deferred because Paul held
  implementation, so this item closes only after his authorisation. The
  reusable template is unchanged.

## Complete implementation rule

Paul approved the completed specifications at Gate 9 and held implementation.
This rule applies only after he explicitly authorises a complete build. It does not override the gate workflow
and it authorises nothing by itself.

Whenever Paul says "build completely," it means implementing everything from
beginning to end: every requested feature, function, integration, configuration
and deployment. This includes actual live integrations, not just local
implementations, mockups or partial builds.

Nothing should be skipped, postponed or left unfinished. Complete the
implementation, run all possible tests, verify functionality and fix any
issues found.

The only acceptable remaining steps are providing .env credentials or secrets
that require Paul's input, and final live testing or confirmation that requires
Paul's participation.

Never claim a task is complete while any implementation remains unfinished. If
genuinely blocked by an external dependency or permission, clearly explain the
blocker and what is needed.

Definition of done: everything requested is fully built, integrated both
locally and live, configured and verified, with nothing outstanding except the
explicitly permitted steps above.

Any agent reading this file must follow this rule as a command when Paul says
"build completely," within the approval boundary stated above.
