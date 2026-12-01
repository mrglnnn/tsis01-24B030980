# T3 — Software design and UML
One semantic static document with eight required data-section markers and an additional journal section. Fixed HTTPS links connect the portfolio to previous repositories. content.js contains three matching dictionaries. app.js controls language, document metadata, translated portrait alt, theme and category filtering. It uses textContent, allowlisted values, and guarded localStorage access. Native details/summary provide keyboard-operable case studies. style.css uses responsive grids, CSS theme tokens, visible focus and reduced-motion handling. The single optimized portrait is local. No database, authentication, analytics or runtime libraries.

Decision D1: single-page anchors rather than three duplicated page trees; consistent navigation and lower hosting complexity, but fewer language-specific SEO routes.
Decision D2: plain JavaScript/CSS rather than a framework; no build step or runtime dependencies, but translations and state require manual maintenance.
Decision D3: GitHub contact rather than a contact form; no message processing or personal data collection, but visitors must use an external service.
Decision D4: localStorage for optional language/theme preferences; improves repeat visits, but availability varies by browser and origin. Errors are caught; actual hosted reload still needs verification.
Decision D5: native details/summary and CSS artwork instead of custom modal widgets or remote images; simpler keyboard access and fewer assets, but less elaborate interaction.
