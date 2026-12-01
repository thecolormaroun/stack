# Design Specification: [Project or feature]

Use this inside the existing plan or project design document. Include only
decisions relevant to the task. Link established definitions instead of copying
values into another source of truth. Remove unused sections and placeholders.

## Scope and direction

- Task, primary action, and content hierarchy:
- Requested scope and shared consumers affected:
- Existing system to retain or explicit redesign objective:
- Brand traits, density, platforms, viewports, and modes:
- Selected direction, concrete references, and reason:
- Alternative or tradeoff requiring comparison, when relevant:

## Sources and composition

| Role | Selected resource or existing implementation | Contribution and fit | Inspection and constraints | Integration owner |
| --- | --- | --- | --- | --- |
| Visual vocabulary | | | | |
| Behavioral primitives | | | | |
| Layout or product pattern | | | | |
| Specialist ingredient | | | | |
| Font and icon assets | | | | |

Keep private evidence in its authorized location. Mark unknown compatibility,
license, asset availability, or behavior explicitly. Record rejected candidates
only when they explain a decision that matters.

## Shared definitions and component mapping

- Owning theme/token sources and mode mechanism:
- Typography roles: family, weight, size, line height, and tracking:
- Color roles, spacing/density, surfaces, edges, and elevation:
- Asset files/imports, required weights, and active fallbacks:
- Layout structure and data encodings that remain application decisions:

| Component / part | Existing wrapper or source | Effective token/variant/state mapping | Scope, adapter, or exception | Verification |
| --- | --- | --- | --- | --- |
| | | | | |

Include relevant states: default, focus, hover/pressed, disabled, loading,
empty/error, selected, and portalled surfaces. Do not invent unsupported states
or aliases. Record shared inheritance when it changes the reach of an edit.

## Motion and responsive behavior

| Role and trigger | Properties | Timing / driver mapping | Interruption and input behavior | Reduced-motion behavior |
| --- | --- | --- | --- | --- |
| | | | | |

- Narrow-layout recomposition, content widths, and overflow handling:
- Keyboard, touch, focus, form, and dismissal requirements:

## Implementation and evidence

- Integration order and owning files:
- Representative screen and difficult states for rendered comparison:
- Project-native build and behavior checks:
- Actual visual, interaction, motion, and asset evidence:
- Coverage and supported preserved exceptions:
- Unresolved decisions, unsupported mappings, and untested behavior:

Treat checks as planned until run. Compare alternatives using the same content
and conditions. Preserve the project's delivery gates.
