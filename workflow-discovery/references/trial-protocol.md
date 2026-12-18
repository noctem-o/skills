# Candidate design and evaluation

## Draft

After selection, specify the candidate's name, trigger description (including paraphrases, near misses and non-triggers), input requirements, bounded procedure, outputs, stopping points, failure paths and authority limits. Keep SKILL.md concise with optional references. For alternative artifacts, give equivalent content appropriate to the form. Avoid encoding private identifiers, secrets, host-specific paths or stale details. Keep scope independent of a specific model where possible; describe required capabilities and text-only fallback. Show the user the exact draft or patch and any persistence destination as a proposal, never a write operation.

## Test before adoption

Predefine what would count as better, what must not regress, sample selection and evaluation method. Use the previous skill version or ordinary agent workflow as baseline. Include:
- Typical tasks on which the skill should fire and improve the result.
- Novel variants and held-out cases not used to design it.
- Negative triggers, neighbouring workflows and existing successes to preserve.
- Sparse evidence, conflicting instructions, missing tools and privacy/authority boundaries as applicable.

Compare baseline and candidate on equivalent tasks under the same model, access, context and environment where practical; isolate runs to limit carryover. Use synthetic or authorised redacted inputs. Prefer deterministic checks for objective outcomes and user or blinded review for quality. Track task success, instruction fidelity, unwanted side effects (hard failures), misfires and missed triggers, corrective turns, time/cost if actually measured, and maintenance burden. Count failures and missing runs; don't cherry-pick. Small samples are pilots, not statistical proof; report counts and uncertainty instead of pretending significance. If comparisons differ in meaningful ways, disclose confounds.

For live use, define a bounded observation window or number of relevant tasks, a baseline and a review point. Record version, case IDs, outcomes, actual invocation and user feedback. Do not add automatic monitoring, write logs or collect extra data without separate permission. No testing mandate for an ordinary user: offer a compact manual trial.

## Decision

Use one of these labels:
- proposed — not tested
- pilot — limited evidence with unresolved uncertainty
- supported — predeclared quality and safety bars met on adequate comparable cases, with supporting records; not universal proof
- revise — shortcomings indicate a concrete adjustment
- reject — not useful, unsafe or inferior
- inconclusive — insufficient/comparability problems

A safety regression blocks a recommendation to adopt, even with efficiency gains. User approval to install is separate from empirical effectiveness. Lack of use is not proof of uselessness unless there were eligible tasks. Reassess when workflows, tools, constraints or skill versions change. Do not self-modify or promote automatically. Delete or retire only as a proposal.

Return the decision, evidence, unresolved issues, next test or rollback proposal and version. Keep private trial records outside shared/public repositories, and only store on explicit request handled separately.
