# T1 — Requirements and Agile plan
Audience: KBTU classmates, instructor and potential collaborators. Goal: a readable personal learning portfolio that explains academic interests and shows existing project work without exposing private details. Scope: one multilingual page, section navigation, project links, privacy and professional contact. No accounts, backend, payments, tracking or contact form. Constraints: free hosting on InfinityFree; UTF-8; KK/RU/EN; 375 px; exact submission structure. Risks: unreviewed translations and portrait publication, translation quality, hosting restrictions, inaccessible controls, incomplete human evidence. Do not invent personal facts.

## Requirements baseline
- FR-01: Switch among KK, RU and EN from the page header.
- FR-02: Read introduction and education.
- FR-03: Browse selected learning subjects and projects.
- FR-04: Read interests, achievements and extracurricular profile.
- FR-05: Read future learning and career plans.
- FR-06: Open professional GitHub contact and project links.
- FR-07: Navigate directly to every named section.
- FR-08: Read the privacy notice and see graceful feedback when scripts are unavailable.

- NFR-01: Responsive at 375 px without horizontal overflow.
- NFR-02: Usable with consistent headings, labels and clear focus.
- NFR-03: Accessible keyboard controls, semantic landmarks and meaningful language metadata.
- NFR-04: Privacy: no private identifiers, grades, credentials or trackers on the site.
- NFR-05: Security: static files, no authentication, no unsafe HTML injection, HTTPS deployment.
- NFR-06: Performance and maintainability: no external runtime packages; separate content, CSS and JS.

## Stories and acceptance criteria
- US-01: As a visitor I want to change the language so I can understand the site.
  - AC-01: Given the page, when each language button is clicked, then the document language, title, metadata and essential visible text change.
- US-02: As a visitor I want to navigate to education and projects quickly.
  - AC-02: Given the header, when each navigation link is activated, then its matching section exists and is reachable.
- US-03: As a reviewer I want to inspect learning and project evidence.
  - AC-03: Given the projects and subjects sections, when read, then descriptive content and known GitHub links are present.
- US-04: As a mobile visitor I want to read without horizontal scrolling.
  - AC-04: Given a 375 px viewport, when the page is opened, then no horizontal scrolling occurs.
- US-05: As a keyboard visitor I want to operate language controls and links.
  - AC-05: Given keyboard navigation, when Tab and Enter activate language controls, then focus is visible and selection works.
- US-06: As a privacy-conscious visitor I want a professional contact method without exposing private details.
  - AC-06: Given contact and privacy sections, when read, then the professional GitHub link and privacy notice are present, without private details.
- US-07: As a visitor I want useful fallback when JavaScript is unavailable.
  - AC-07: Given scripts disabled, when the site opens, then an English fallback notice and contact link remain.
- US-08: As a reviewer I want the deployed site to use HTTPS and serve all assets.
  - AC-08: Given the hosted HTTPS URL, when all languages and local resources are accessed, then the site loads without broken essential assets.

## Prioritized backlog
| Iteration | Priority | Work | Actual status |
|---|---|---|---|
| 1 | High | requirements, content, structure, first usable page | Local implementation |
| 2 | High | translations, keyboard, responsive design, local verification | Local implementation |
| 2 | High | human review, teacher checkpoints, InfinityFree, form | Deployment and peer testing reported; teacher records and form outstanding |
| 3 | High | add confirmed education, portrait, backend focus and hobbies | Implemented locally |
| 3 | Medium | theme, preferences, project filtering and journal | Implemented locally |
| 3 | High | review public content, human and hosted testing | Peer testing and seven live checks reported; review and five live checks outstanding |

These are local development iterations, not claims of teacher approval. The final student statement confirms no teacher supervision occurred; see docs/08_checkpoints.md.

## Iteration 3 — personalized requirements
- FR-09: Switch light/dark theme and remember language and theme where storage is available.
- FR-10: Filter projects and expand localized case studies.
- FR-11: Read personalized education, skills and learning journal.
- NFR-07: Gracefully handle unavailable browser storage.
- NFR-08 (iteration 3, superseded): provide translated portrait alt text and remove metadata. Iteration 4: omit personal portrait from current site; decorative SVG hidden from assistive technology.
- US-09: As a visitor I want to choose a comfortable theme.
- AC-09: Given either theme, when I switch it, then state and labels update; the preference adapter stores and reads both settings when available.
- US-10: As a reviewer I want to find and expand relevant project cases.
- AC-10: Given projects, when selecting filters and expanding a case, then matching cards and localized case text appear.
- US-11: As a visitor I want language and theme controls to work even when storage is blocked.
- AC-11: Given storage throws, when changing language or theme, then controls still work.
The student supplied the school, major, year, direction, interests and a portrait; no formal awards or numeric group were supplied; practice schedule Tuesday 13:00 - 16:00 was supplied. The new project follows these inputs.

## Iteration 4 — MRG / BEHIND THE INTERFACE (6 December 2026)
Student explicitly approved the black/silver concept, MRG identity, living background and interactive features. The previous portfolio is retained as the baseline in Git. New scope is client-only; no actual service API or campus booking.

- FR-12: Use browser-only HTTP playground.
- US-12: As a visitor I want to inspect simulated HTTP responses.
- AC-12: Given method and endpoint, when Send is activated, then show 200 for valid GET, 404 unknown endpoint or 405 disallowed method.
- FR-13: Check fictional room availability.
- US-13: As a visitor I want to try booking validation.
- AC-13: Given time and duration, when Check is activated, then return available, overlap or invalid without booking real rooms.
- FR-14: Explore technology contexts.
- US-14: As a visitor I want to inspect learning context.
- AC-14: Given a technology, when selected, then show the localized learning context and retain selection on language change.
- FR-15: Run predefined terminal commands.
- US-15: As a visitor I want to inspect portfolio facts.
- AC-15: Given a predefined command, when selected, then show only its safe static output.
- FR-16: Use searchable quick navigation.
- US-16: As a visitor I want to reach a section quickly.
- AC-16: Given the quick navigation dialog, when search, Escape, keyboard shortcut or result selection is used, then filtering, closing, focus and navigation work.
- FR-17: Control decorative animation.
- US-17: As a visitor I want to avoid unwanted motion.
- AC-17: Given system reduced motion or the pause control, when enabled, then continuous motion stops without hiding content.
- NFR-09: Reduced motion and manual animation pause.

| Priority | Work | Actual status |
|---|---|---|
| High | MRG core, privacy removal, three-language dark/light theme | Implemented and local tests executed |
| High | API simulation and fictional room validation | Implemented and local tests executed |
| Medium | Skills, terminal, command palette, bento layout and workflow | Implemented and local tests executed |
| High | Regression, source review and updated documentation | Local evidence available; see final release audit |

## Iteration 5 — dark-only and viewport-wide motion (6 December 2026)
Student observed that the background appeared black and requested removal of light mode. FR-09/US-09/AC-09 and US-11/AC-11 supersede the previous theme-selection requirements; FR-17/AC-17 now explicitly cover a fixed viewport layer with measurable movement and pause. The previous iterations and tests are retained as historical evidence. Current source and local regression implemented; final evidence audit below. No teacher approval claimed.

## Iteration 6 — responsive MRG core (6 December 2026)
Student request: «давай сделаем так чтобы ядро двигалось хаотично,и реагировало на мышку».
- FR-18: Decorative core drifts autonomously and reacts to mouse movement inside its panel.
- US-18: As a visitor I want to see an organic, responsive visual identity.
- AC-18: Given motion is enabled, the core drifts without input, tilts toward left and right cursor positions and remains bounded at mobile width.
- AC-17 still requires manual pause and system reduced motion. Implemented and five targeted local checks executed; final evidence audit below.

## Final evidence audit — 6 December 2026 (no new functional iteration)
All 18 FR, 9 NFR and 18 acceptance criteria remain unchanged. The final local regression and core tests were rerun on iteration 6 (38 PASS). The student supplied current screenshots and Git push evidence and reported positive peer feedback. The latest hosted gates and absent teacher checkpoints are explicitly documented in T6 and T8. The documentation-only update is not counted as a new product iteration.
