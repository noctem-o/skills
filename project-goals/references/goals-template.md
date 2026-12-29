# Goal register (optional prose or table)

For each entry:
- ID, outcome, beneficiary, scope, related parent goal(s), rationale and horizon.
- Status: ratified / proposed / inferred / unknown / conflicted; decision owner and original decision locator/revision/date if ratified.
- Indicator(s) or qualitative observation: definition, unit, population, denominator, exclusions, conditions, method, reference revision, uncertainty and limitations. State proxy risks and competing subsystem effects.
- Baseline: observed / reported / unknown. Value and units only when available; source author, exact locator/revision, scope and comparability. Unknown means no value (null for structured data), never an assumed zero.
- Target: aspirational / proposed / ratified; direction, threshold or qualitative criterion and rationale; horizon. If not defensible, leave unknown or propose calibration.
- Guardrails and acceptance gates: separate definitions, authority, revision, scope, outcome states and what blocks progression. Unknown or not-run is not pass.
- Evidence: original measurements or reports; distinguish calibration from evaluation and preserve exclusions/failures. Explain what is not established.
- Amendment: retain original criteria and results; document the new version and human decision needed.

Example (synthetic): G-01, reduce time to reconstruct a failed run without losing provenance. Indicator: median minutes on a fixed representative task set; denominator and exclusions to be defined before measurement. Baseline unknown, target unspecified until calibration. Guardrail: every included result must retain source identity. “Fewer clicks” alone does not establish G-01.
