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

Exchange 04 and 05 now contain actual chat prompts and full text responses; four other slots remain incomplete. Preserve six real exact prompts and complete responses from actual AI interactions, including planning, implementation, testing, debugging, refactoring and review. The student must evaluate them. The current personalization request and supplied details were used in this iteration; the resulting code is present in Git history. No invented dialogue or approval is claimed.

Follow-up review: peer feedback identified actual readability and spacing concerns. Mobile CSS changes and local T-27 are recorded; peer re-test remains pending. Student should review and approve changes.
