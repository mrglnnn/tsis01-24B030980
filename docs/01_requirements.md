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
| 2 | High | human review, teacher checkpoints, InfinityFree, form | Pending student |
| 3 | High | add confirmed education, portrait, backend focus and hobbies | Implemented locally |
| 3 | Medium | theme, preferences, project filtering and journal | Implemented locally |
| 3 | High | review public content, human and hosted testing | Pending student |

These are local development iterations, not claims of teacher approval. Checkpoint changes remain pending until real supervision occurs.

## Iteration 3 — personalized requirements
- FR-09: Switch light/dark theme and remember language and theme where storage is available.
- FR-10: Filter projects and expand localized case studies.
- FR-11: Read personalized education, skills and learning journal.
- NFR-07: Gracefully handle unavailable browser storage.
- NFR-08: Provide meaningful translated portrait alt text and remove image metadata.
- US-09: As a visitor I want to choose a comfortable theme.
- AC-09: Given either theme, when I switch it, then state and labels update; the preference adapter stores and reads both settings when available.
- US-10: As a reviewer I want to find and expand relevant project cases.
- AC-10: Given projects, when selecting filters and expanding a case, then matching cards and localized case text appear.
- US-11: As a visitor I want language and theme controls to work even when storage is blocked.
- AC-11: Given storage throws, when changing language or theme, then controls still work.
The student supplied the school, major, year, direction, interests and a portrait; no formal awards or group were supplied. The new project follows these inputs.
