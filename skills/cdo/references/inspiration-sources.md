# Design Inspiration Sources

Curated by Maroun. These are the galleries, collections, and channels Studio should study for design intelligence. Not just "pretty sites" — these are sources that explain WHY design decisions work.

## Tier 1 — Primary Sources (check weekly)

### Full Site Design
- **Brian Lovin /sites** — https://brianlovin.com/sites
  - Curated by former GitHub/Meta designer. High bar. Real shipping products.
  - Best for: Overall site quality, navigation, layout, polish

- **Recent — Design Inspiration** — https://recent.design/
  - Daily-updated gallery of strong recent design found around the internet.
  - Best for: fresh visual references, current product/site patterns, quick taste-mining before a design pass.
  - Use when Studio/CDO needs contemporary examples without falling into stale Dribbble/Pinterest sludge.
  - Added from Maroun's design inspo request, 2026-06-21.

### Micro-Interactions & Delight
- **Design Spells** — https://www.designspells.com/
  - "Design details that feel like magic" by Chester & Duncan
  - Best for: Motion, transitions, hover states, subtle polish, "wow" moments
  - This is what separates good from great

- **Border beam** — https://beam.jakubantalik.com/
  - Animated border-beam component for React; free, lightweight, and well-tested.
  - Best for: buttons, cards, loaders, and other subtle edge-motion accents where a bespoke effect would be brittle.
  - Seen via Meng To’s X post, 2026-07-05.

### Component Libraries & Primitives

- **IconMCP — icons and agent-assisted contributions** — https://iconmcp.com/
  - Outline and solid icon library with semantic discovery through MCP. Dash's announcement describes missing-icon requests, issue reports, and agent-drawn fixes that enter community review before adoption.
  - Best for: finding less-common product UI icons and studying consistent icon families; use when the project's existing icon set lacks the needed concept.
  - MCP endpoint reference: https://iconmcp.com/mcp. The announced contribution tools are `request_icon`, `report_icon`, and `fix_icon`; these submit to an external community and are not read-only lookup operations.
  - Keep the existing product icon system as the default. Inspect the chosen SVG, small-size legibility, visual weight, and current license before reuse. The source describes MIT licensing, but the license text and live MCP behavior were not independently verified during this intake.
  - Saved as an optional reference only. Adding this reference does not connect or authorize the MCP server, install software, or submit requests, reports, or artwork.
  - Source: Dash (@creativedash), https://x.com/creativedash/status/2118192577849741393. Added from Maroun's Stack request, 2026-11-05.

- **useLayouts** — https://uselayouts.com/
  - Editable React components covering layouts, navigation, UI patterns, and animated interactions.
  - Best for: component anatomy, hover/drag/press/reveal behavior, and motion ideas to prototype when they fit the project's task.
  - Inspect the live demo and component documentation before borrowing a pattern; adapt tokens and density to the product, and verify keyboard access, reduced motion, and dependencies before reuse.
  - Added from Maroun's source request, 2026-10-01.

- **Fluid Functionalism** — https://www.fluidfunctionalism.com/
  - Docs: https://www.fluidfunctionalism.com/docs
  - Optional shadcn-compatible React component reference with Radix and Base UI variants, proximity hover, spring motion, and animated font-weight transitions.
  - Best for: selective interaction ideas for controls, forms, and AI interfaces such as prompt inputs, chat messages, and thinking states; adapt the components to the product's existing tokens and density.
  - Preserve keyboard access, visible focus, touch behavior, and reduced-motion support. Check the Inter variable-font setup before adopting font-weight animations.
  - Inspect the selected demo, component code, dependencies, license, and accessibility before reuse; licensing and accessibility have not been independently verified. This is an optional reference, not an installed dependency or production endorsement.
  - Added from Maroun's Stack option request, 2026-10-05.

- **Bencho** — https://bencho.dev/
  - Interactive React UI component and micro-interaction library with demos for press, hover, drag, slide, swipe, typing, and selection behavior.
  - Best for: interaction prototypes and product polish, including image comparison, upload dropzones, one-time-code inputs, reorderable lists, and inline confirmations.
  - Inspect the selected demo and component source before reuse; adapt tokens and density to the product, and verify keyboard/touch access, visible focus, reduced motion, performance, dependencies, and licensing. Keep this as an optional reference until the chosen component is reviewed.
  - Added from Maroun's Stack option request, 2026-10-05.

- **Emil Kowalski — favorite UI libraries** — https://x.com/emilkowalski/status/2074169272717152716?s=12
  - "Some of my favorite UI libraries: NumberFlow for animating numbers. input-otp for one-time passwords. Liveline for real-time charts. Leva for customizable GUIs. cmdk for command menus. Virtuoso for virtualization. dnd kit for drag and drop. Sonner for notifications."
  - Best for: component primitives with excellent defaults and low adoption friction.
  - Seen via Emil Kowalski’s X post, 2026-07-06.

- **Emil Kowalski — /apple-design** — https://x.com/emilkowalski/status/2075188252877672732?s=12
  - 17 design and motion principles distilled from Apple WWDC videos; use as a review checklist for existing work or when starting something new.
  - Best for: motion decisions, UI polish, and taste checks on new interactions.
  - Seen via Emil Kowalski’s X post, 2026-07-10.

### Mobile Design
- **Handheld Design** — https://www.handheld.design/
  - Mobile design decisions you can explain to your PM. Weekly frameworks.
  - Best for: Mobile patterns, gesture design, decision rationale
  - Unique value: Explains the WHY, not just the WHAT

- **Featured Mobile** — https://featuredmobile.com/
  - Mobile app showcase
  - Best for: Mobile UI patterns, app design trends

### Interaction Design Essays & Playgrounds
- **Aresluna — Show your hands honor for the strange power they bring you** — https://aresluna.org/show-your-hands-honor/
  - Marcin Wichary essay on designing finger-friendly interactions, with 38 playgrounds.
  - Best for: touch ergonomics, motor memory, keyboard/finger interaction details, perceived speed, and explaining why tiny interaction choices matter.
  - Use when Studio/CDO needs principled backing for mobile gestures, physical affordances, latency polish, or “this detail feels small but changes the whole interaction” arguments.
  - Added from Maroun's design inspo request, 2026-06-20.

## Tier 2 — Deep Aesthetic Research

### Are.na Channels
Curated visual boards — superior to Pinterest for design thinking.

- **Tiny UI** — https://www.are.na/channels/tiny-ui
  - Small, focused interface moments
- **❖ interface** — https://www.are.na/channels/interface
  - General interface design collection
- **⚔ .branding .digital** — https://www.are.na/channels/branding-digital
  - Digital brand expression
- **Delightful Interactions** — https://www.are.na/channels/delightful-interactions
  - Interaction design patterns that spark joy

### Cosmos Channels
Another curated platform — higher signal than Dribbble.

- **Interface** — cosmos.so (Interface channel)
  - UI design collection
- **an interface zen** — cosmos.so
  - Calm, refined interface aesthetics
- **Mobile UI** — cosmos.so
  - Mobile-specific patterns
- **Elysian Space** — cosmos.so
  - Aspirational, premium aesthetic

## Tier 3 — Broader Discovery (use for specific searches)

- **Awwwards** — https://www.awwwards.com/ — Site of the Day
- **Dribbble** — https://dribbble.com/ — Individual components (lower signal-to-noise)
- **Behance** — https://www.behance.net/ — Case studies and process
- **Mobbin** — https://mobbin.com/ — Mobile UI pattern library
- **Refero** — https://refero.design/ — Real product screenshots
- **Product Hunt** — Design quality of new launches

### Product Presentation & Mockup Tooling

- **Ultramock** — https://ultramock.io/ — Turns product screens into premium customizable visuals, videos, and 3D mockups. Use when portfolio/case-study/launch assets need more polish than raw screenshots or stock device frames. Added from Maroun's saved-link request, 2026-06-19.

### Motion Design & Prompt Studies

- **Prompt Motion** — https://prompt-motion.com/
  - Optional gallery reference for creator-attributed AI motion videos, with the prompts and skill references behind the examples.
  - Best for: motion-graphics direction, animated brand/product presentations, and studying how prompts describe timing, scene transitions, and visual choreography.
  - Follow each selected entry's original creator post for context. Videos and prompts belong to their creators; check reuse terms and review any linked skill and dependencies before adoption.
  - Model attribution and prompt reproducibility have not been independently verified. Adapt ideas to the project's own direction and check performance, reduced motion, and accessibility before using them in an interface.
  - Added from Maroun's Stack reference request, 2026-10-06.

## How to Use These

### During `/tastemining` or `/research`
1. Start with Tier 1 sources — highest signal
2. Scrape recent additions with Firecrawl
3. Extract patterns that match the project's direction
4. Save findings to `memory/reference/research/taste-[project].md`

### During weekly design digest (cron)
1. Check Tier 1 sources for new content
2. Extract 3-5 standout patterns or examples
3. File into CDO references by category
4. Note trends across sources

### When Maroun sends new sources
1. Add to this file in the appropriate tier
2. Do an initial deep scrape
3. Extract foundational patterns
4. Update relevant design skills if patterns are reusable
