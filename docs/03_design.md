# T3 — Software design and UML
Single semantic static HTML page with eight mandatory data-section markers plus journal, lab and workflow. Three language dictionaries, separate CSS and JS. The black/silver MRG identity is rendered using original inline SVG paths and CSS gradients, with floating lines, orbital rings and a pause control. Iteration 5: dark is permanent; obsolete theme preference is ignored. Original silver SVG paths form a fixed decorative viewport layer behind content. A dark gradient behind the hero text and dark panels protect readability. The existing pause control and system reduced motion apply to both core and background. Project cards use a responsive bento grid and native details. The skill map uses accessible buttons; each shows a localized learning context. Backend Lab includes deterministic HTTP and fictional room simulations, and a terminal with five predefined commands. Quick navigation uses a native dialog, search, keyboard shortcut and focus restoration. Nothing executes arbitrary commands or sends API requests. No server, database, authentication or runtime library is required.

## Design decisions and trade-offs
- D1: Single-page anchors instead of duplicated pages; lower complexity but no separate localized routes.
- D2: Plain JS/CSS instead of a framework; no build/dependency overhead but manual state and dictionary maintenance.
- D3: GitHub contact instead of collecting visitor information; fewer privacy risks but external contact dependency.
- D4: Guarded localStorage for optional preferences; convenient but actual hosted reload still needs verification.
- D5: Native details and dialog; built-in semantics, but focus behavior requires explicit regression testing.
- D6: Original CSS/SVG motion rather than external animation video or heavy 3D; lightweight design and reduced motion, but stylized rather than photorealistic.
- D7: Browser simulations with explicitly fictional data rather than a real API; safe to host statically, but no actual server/network or real booking claims.
- D8: Remove current portrait, use MRG monogram; less personal exposure but no photographic identity.

Editable sitemap, sequence, component and wireframe sources are in docs/diagrams/.

- D9: Full-viewport SVG with three independently drifting ribbons rather than a background video; visible motion beyond the core, no asset download or runtime dependency, but it must remain behind readable content.

## Iteration 6 — core motion controller
D10: Bounded random targets with exponential interpolation and pointer attraction rather than physics or WebGL. The panel-relative pointer produces tilt and soft glow; drift continues without a mouse. Limits scale with viewport; CSS clips decoration. requestAnimationFrame is cancelled on pause, reduced motion, hidden tab or offscreen panel. No pointer coordinates are stored beyond current transient state or transmitted. Trade-off: organic motion rather than exact physical simulation. The core is decorative; all content remains available without it.
