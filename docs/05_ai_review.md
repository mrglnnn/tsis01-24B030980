# T7 — Agentic review and verification
AI-assisted self-review in the current ChatGPT session against course requirements, privacy, security, accessibility and maintainability. This is not independent student approval; student must inspect evidence and approve decisions.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Add privacy to header navigation | accepted | All key sections directly reachable | src/index.html; T-04 |
| R-02 | Disable language controls until JS initializes | accepted | No misleading interactive control without JS | src/index.html, src/app.js; T-11 |
| R-03 | Add explicit unknown-language rejection and textContent | accepted | Avoid injection and invalid state | src/app.js; T-13 |
| R-04 | Run direct local URL browser tests | corrected | Sandbox policy blocks HTTP/file navigation; inline-source harness is a narrower local check, not deployment | tests/check_site.py; T-12, T-18 |
| R-05 | Introduce localStorage to persist language | rejected | No persistence required; avoids needless browser state | src/app.js; T-16 |
| R-06 | Add a contact form/backend | rejected | GitHub contact covers requirement without collecting data | src/index.html; T-10,T-15 |

Review evidence: commits in local Git history; test logs and screenshots. The five decisions are AI-assisted development decisions, not a record of teacher or student acceptance. A separate student/agent review exchange and final approval still required.

## AI exchange record
One actual user request in this conversation initiated the work; exact prompt and first usable artifact saved in docs/evidence. The six exchange slots are explicitly unfinished. They contain suggested prompts for genuine future exchanges, not fabricated transcripts. Copy the exact prompts and complete responses from actual AI conversations into these slots, evaluate and save them before final grading. Do not treat the suggested prompts as executed.
