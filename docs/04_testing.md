# T6 — Testing, security and quality
## Iteration 4 — historical local candidate: 6 December 2026
32 local Chromium checks (T-32 to T-63) passed on the iteration 4 MRG source in an inline-source browser harness. Direct local HTTP navigation was blocked by the environment; scripts and stylesheet were inserted from the exact source files. T-39 uses an in-memory storage adapter; T-62 denies storage access. No claim of real hosted reload, live HTTPS availability, external link reachability, browser compatibility beyond Chromium, performance score or fresh peer testing for this iteration.

- Language keys, metadata, eight section markers, internal navigation and 375 px layout in KK/RU/EN.
- API simulation: successful GET requests, 404 unknown path, 405 unsupported method. Booking demo: available, overlap, adjacent time, outside hours, zero, excessive and fractional duration.
- Skill context, safe terminal, quick navigation including Escape, shortcut and focus, native project expansion, keyboard focus, reduced motion and manual pause, denied-storage and no-script fallback.
- First harness run contained a selector syntax error and a quick-dialog failure; intermediate run showed 31 PASS and 1 FAIL. Explicit Escape and navigation-focus handling corrected the latter. Initial log and final results retained in docs/evidence. No failures erased from historical evidence.

## Prior published version (1 December 2026)
Earlier T-01 to T-31 rows concern the old portfolio and are historical, not regression results of MRG. The student supplied hosted screenshots in three languages and dark mode, and reported the CSS update and GitHub push. Peer on reported iPhone 17 Pro Max found small text and cramped mobile spacing; local CSS correction was tested. Follow-up reported on iPhone 15 Pro Max: «все четко». Seven prior live checks were individually reported; remaining checks not confirmed. This prior feedback motivated keeping larger mobile text and spacing. A new hosted check and peer review of MRG are still required before claiming current deployment verification.

## Security and dependability
Use textContent for translated text and JSON; allowlisted routes, language/filter and fixed terminal commands. Reject invalid time/duration, use fictional data, no eval or backend calls. Optional storage errors handled. No current photo, private ID, forms, authentication, analytics or external runtime dependencies. Fixed HTTPS project links are inspected for scheme, not independently checked for response. Keyboard controls, semantic headings and reduced-motion preference supported. Review actual hosted assets, all languages, layout at 375 px, real reload and links after upload. Student should inspect code and confirm translation quality and privacy.

## Iteration 5 — current local regression
33/33 PASS (T-64–T-96) in the exact-source inline Chromium harness. T-71 confirms dark-only appearance, absence of theme selector and language storage adapter. T-88 checks reduced motion and pause/resume. T-96 samples computed SVG transform before and after 900 ms and confirms the fixed layer, pointer transparency and stable transform while paused. All previous rows T-01–T-63 are historical. No hosted motion, live reload, fresh peer test or external link reachability is claimed. Evidence: docs/evidence/mrg5-test-log.txt and mrg5-test-results.csv. Reproducible command: python3 tests/check_mrg_dark.py. The old harnesses test historical requirements and are not current release checks.

## Iteration 6 — targeted local checks
T-97–T-101: 5/5 PASS in Chromium, exact-source inline harness. Autonomous transform changes, left/right pointer tilt (-15.1/+14.9 degrees), pause/resume, reduced-motion centering, bounded 375 px motion/no overflow verified. Earlier 33 checks from iteration 5 remain historical; the full regression suite has not been rerun for iteration 6. Run `python3 tests/check_mrg_core.py`. Hosted verification still required.
