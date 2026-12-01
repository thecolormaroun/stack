# Design craft

Put short, actionable rules at the pack root. Write `applies_when` as a list
of situations where the rule changes a decision. Name web or CSS explicitly
for web techniques. Use platform-neutral triggers for universal rules.

Store deeper examples, studies, or reference corpora in
`resources/<slug>/REFERENCE.md`. Rename imported skill entrypoints to
`REFERENCE.md` and use pack-root-relative `resources/` links. These files
consume zero idle context tokens and load when a rule or task calls for them.

Capture verified implementation lessons with `ce-compound` and use
`$emil-learn-taste` to record approved design judgments. Promote recurring,
situational guidance to a rule and keep supporting evidence in resources.
