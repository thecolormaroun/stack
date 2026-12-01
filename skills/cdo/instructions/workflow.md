# CDO workflow

## Understand the actual interface

Read the brief or plan, project instructions, existing theme, shared components,
and representative consumers. Identify the primary user action, content hierarchy,
supported platforms and modes, and the requested scope. Establish which visual
decisions are intentional. Edit redundant content before decorating it.

For a small improvement, continue from the existing system. For a new product or
requested redesign, identify brand traits and task constraints before selecting
resources. Use concrete references to explain choices. "Premium" is not a
sufficient direction.

## Compose a project decision

Use [design composition](../references/design-composition.md) when establishing
or combining systems. Resolve distinct concerns:

- Visual vocabulary: typography roles, color roles and modes, spacing, surfaces,
  density, and assets.
- Behavioral foundation: installed primitives, wrappers, keyboard and form
  behavior, positioning, and popup lifecycles.
- Product patterns: navigation, composition, hierarchy, data encodings, and
  responsive structure.
- Specialist ingredients: useful components, interactions, assets, or motion
  techniques, with their sources and integration boundaries.

Select ingredients that improve this task. Define how each reaches the project's
tokens and components; name unsupported treatments. Reuse existing source and
resource contracts rather than making another catalog.

## Specify what implementation must resolve

Use the existing design document or append/update `## Design Specification` in
the CPO plan. [The template](../templates/design-spec.md) is a menu of relevant
decisions, not a requirement to fill every section.

Include owning definitions and component mappings. Make anatomy, variant,
state, mode, and responsive behavior explicit where they matter. A palette and a
font pair alone leave too much undecided. Choose motion by role and purpose,
including interrupted and reduced-motion behavior; translate reference timing
into the host's animation API deliberately.

New compositions can use existing shared controls. A new primitive library,
parallel token scale, or global reset needs a task justification and an assessment
of its consumers. Preserve project dependency and publication policy.

## Render, inspect, and revise

For a substantial new direction, compare distinct options on the same
representative screen with the same content, states, assets, and viewport. Use
the smallest comparison that resolves uncertainty. For a local edit, review the
changed interface and affected shared consumers.

Inspect hierarchy, content density, actual fonts/icons, modes, keyboard/focus,
popups, narrow layouts, and motion as relevant. Fix issues at their owning source.
Record observations and untested behavior; a screenshot cannot establish motion
or interaction quality.

Hand the contract and scoped coverage to the project implementation task in `ce-work`. During
authorized implementation, use rendered feedback to refine it. Keep deliberate
changes in the project's owning definitions. Later intentional project decisions
take precedence over a downloaded snapshot or an earlier generated spec.
