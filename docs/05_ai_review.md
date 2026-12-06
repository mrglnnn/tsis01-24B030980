# T7 — Agentic review and verification
AI-assisted review of the previous version and the personalized iteration. These are development decisions, not fabricated student or teacher approvals. The student must inspect and approve them.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Keep privacy in header navigation | accepted | Every required section reachable | src/index.html; T-04 |
| R-02 | Disable inactive controls until JS initializes | accepted | Useful no-script fallback | src/index.html, src/app.js; T-11 |
| R-03 | Allowlist values and use textContent | accepted | Avoid invalid state or injection | src/app.js; T-13 |
| R-04 | Verify preference persistence by direct local URL reload | corrected | Navigation blocked; in-memory adapter test is narrower, actual hosted reload pending | tests/check_site.py; T-20 |
| R-05 | Store language/theme | accepted | Student requested both themes; guarded storage handles failure | src/app.js; T-19,T-20,T-24 |
| R-06 | Add contact form/backend | rejected | GitHub contact meets scope without collecting visitor data | src/index.html; T-10,T-15 |
| R-07 | Use the supplied full portrait | corrected | Crop background passer-by and strip metadata | src/assets/portrait.webp; T-25 |

Six genuine exchanges are transcribed from the conversation. Exchange 01 covers deployment planning; the initial requirements prompt and first usable output are archived separately. Exchange 06 is repository review; source-level review is below. Interactive response controls are transcribed as visible labels, and historical links are retained as text. Observed student actions and follow-up feedback are identified in each exchange; personal evaluation and approval still require student review. No invented dialogue or teacher approval is claimed.

Follow-up review: real peer feedback identified readability and spacing issues. Mobile CSS changes and local T-27 are recorded; student reports upload and positive general peer follow-up (T-31). Student should review and approve the final documentation.

## Final read-only source review — 1 December 2026
The AI inspected src/app.js, src/index.html, src/style.css and the documented test evidence. Language and filter inputs are allowlisted, translations use textContent, and optional storage errors are caught. The controls have native buttons, aria-pressed and visible focus. Fixed HTTPS links and the lack of a contact form reduce input and privacy risks; they do not prove external link reachability. The local harness does not demonstrate real-origin reload persistence. The mobile readability correction is verified locally; a general peer report is not a measured hosted regression. Keeping one GitHub contact rather than adding an unneeded form is consistent with scope. These conclusions are source-level findings, not a claim of independent student verification. Verify external links, reload preferences and mobile layout before tagging.

## Iteration 4 — source-level review, 6 December 2026
Earlier portrait and launch decisions are historical. The current source omits the portrait and uses original SVG/CSS. The following findings were checked against source and the local regression run; student approval is still required.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-08 | Replace portrait with original MRG graphic | accepted | User requested removal; no third-party image | src/index.html; T-57 |
| R-09 | Make continuous motion optional | accepted | Reduced-motion and manual pause support | src/style.css; T-56 |
| R-10 | Use fixed routes and strict room validation | accepted | Honest deterministic demos, no real data | src/app.js; T-40–T-52, T-60 |
| R-11 | Rely on native dialog Escape behavior | corrected | Local test failed; explicit key handling and focus routing added | src/app.js; mrg-initial-test-log.txt; T-55 |
| R-12 | Treat local preference adapter test as real reload | rejected | It does not prove hosted origin persistence | tests/check_mrg.py; T-39 |

The initial HTTP navigation attempt was blocked by environment policy. The local harness was corrected to use the exact local sources inline. No independent hosted test or teacher approval is claimed.

## Iteration 5 — student feedback and follow-up source review
The student requested a dark-only interface and floating lines outside the core. Accepted: fixed original SVG backdrop, dark-only appearance and shared pause/reduced-motion controls. Verified with T-71, T-88 and T-96. The earlier theme-selection decisions and tests are historical. The user asked about commit counts: do not manufacture commits; group actual source and evidence changes in meaningful commits. Student review and current-host verification remain required.

## Iteration 6 — core follow-up review
Accepted bounded interpolated targets, pointer tilt and shared pause; rejected unbounded random jumps as distracting and potentially clipped. No external animation library. Verified by T-97–T-101. Student requested the behavior; latest regression and evidence review follow below.

## Final evidence audit — 6 December 2026
Rerun the complete prior regression on iteration 6 rather than treating historical PASS rows as current. Accepted: 33/33 regression plus 5/5 core checks passed (T-102–139). Corrected the release status using the student's screenshots and Git terminal evidence, not a claimed independent deployment. Rejected inferring all hosted checks from a positive peer comment or static screenshot; record limited observations T-140–143 and actual remaining gates. The student's statement confirms no teacher checkpoints. Existing accepted/corrected/rejected design decisions remain documented above. The student must personally review the code, decisions and complete AI transcripts.
