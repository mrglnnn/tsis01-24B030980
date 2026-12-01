# T3 — Software design and UML
One document with eight section IDs and semantic header, nav, main and footer. A content dictionary provides text in KK, RU and EN. The controller sets textContent, html lang, title, description and aria-pressed; links are fixed HTTPS URLs. No persistence, cookies, server-side code or form. A no-script notice provides graceful failure and GitHub contact. The diagrams and wireframes are editable Mermaid sources under docs/diagrams.

Decision D1: single-page anchors instead of three page trees. Less duplication, easier consistent switching and lower hosting complexity; a trade-off is fewer language-specific URLs and weaker per-language SEO.

Decision D2: plain JavaScript/CSS instead of a framework. No build step, external package or CDN, simple InfinityFree upload; trade-off is manual translation dictionaries and state management.

Decision D3: GitHub contact rather than a contact form. No sensitive data handling or server attack surface; visitors must use an external professional service. No account/login is implemented.
