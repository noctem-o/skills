# Principle register (optional prose or table)

For each entry:
- ID and title; scope (project/subsystem, applicable decisions, exclusions).
- Statement (what should be preserved or preferred); class: hard constraint / preference / assumption.
- Rationale; concrete implication; counterexample or condition under which it does not apply.
- Status: ratified / proposed / inferred / unknown / conflicted. A ratified entry needs an explicit human decision, its locator, exact revision/date and scope. Do not infer from a README or agent report alone.
- Original source / author / locator / revision or date; limitations; conflicting sources.
- Explicit precedence or exception rules, if any, with their authority. Otherwise unresolved.
- Amendment history (previous ID/revision, proposed change, reason, impacts and decision needed).

Example (synthetic): P-01, “Prefer deterministic replay for auditable transitions.” Preference, proposed, scope: development tooling. Implication: prefer a replayable trace over an opaque dashboard when both answer the question. Counterexample: a disposable UI prototype with no audit requirement. This is not a ban on all nondeterminism or evidence that replay works. A hard constraint needs a different, explicitly ratified statement.
