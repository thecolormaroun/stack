# CDO quality checklist

Apply relevant checks to the requested scope. Mark a check observed, planned,
unresolved, or not applicable with a reason. This checklist supports review; it
does not replace Stack's design-guidance evaluation or runtime promotion gates.

## Design decision

- The direction serves the primary task and explicit brand requirements.
- Existing intentional systems and requested scope are respected.
- Selected resources contribute a named technique or implementation; sources
  and inspection limits are clear.
- Visual vocabulary, component behavior, layout, assets, and motion have clear
  owners and compatible integration boundaries.
- Shared colors, complete typography roles, spacing, surfaces, and motion resolve
  through the project system. Scales can vary by brand and platform.
- Relevant parts, variants, states, modes, and responsive behavior are
  implementable; inherited mappings and exceptions are explicit.
- Content has a clear hierarchy. Supporting copy and repeated views help
  understanding or action.

## Implemented interface

- Equivalent controls remain consistent across selected libraries and composed
  patterns. Scope and active mode reach popups and portals.
- Fonts and icons actually load, including required weights/styles; fallbacks
  and license or availability gaps are reported.
- Keyboard, touch, focus, labels, forms, disabled states, and recovery work where
  affected. Assess rendered contrast under the project's accessibility
  requirements; source declarations alone cannot establish it.
- Layout works at relevant widths without clipped controls or unintended page
  overflow. Density supports the task and input targets remain usable.
- Motion clarifies a state change, uses the chosen role, handles interruption,
  and respects reduced motion. Check lifecycle and performance; particular
  CSS properties are not a universal performance guarantee.
- Build/source checks, rendered review, interaction tests, and owner feedback
  are reported separately. Unrun or unavailable checks remain open.

## Evaluation discipline

Judge fonts, colors, grids, symmetry, and motion by task fit and rendered quality.
Do not fail an interface merely for using Inter, a three-column grid, a neutral
palette, equal-size cards, or another project's legitimate brand choice. Generic
taste presets cannot override the project contract or accessibility needs.

For a substantial direction, compare actual outputs under comparable content,
states, viewports, assets, and skill/tool conditions. Revise weak outcomes before
owner review. Report unsupported mappings and uninspected scope. A green build,
static screenshot, or owner preference alone does not prove complete fidelity or
that a new Stack default improves results.
