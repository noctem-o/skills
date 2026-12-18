# Experiment protocol

## Evidence and claims

Use ESTABLISHED (well-supported within stated scope), REPORTED (attributed and not independently verified), INFERRED, HYPOTHESIS, SPECULATIVE and UNKNOWN where useful. Cite source version and conditions for material claims. A repository README is evidence of a reported claim, not proof of a benchmark. Separate a source's original result, attempted reproduction, and extension to another system.

## Decision patterns

| Design | Minimum discriminating structure | Interpretation limit |
|---|---|---|
| Performance/kernel comparison | Same task, inputs, precision/quality target, hardware, power/clock policy where relevant, warm-up, synchronisation, repeat measurements, end-to-end vs isolated timing | Kernel speed alone does not establish whole-system speed or cross-device benefit |
| Numerical or formal model | Explicit reference semantics/oracle, representative and adversarial inputs, error metric/tolerance, boundary cases, deterministic witnesses where applicable | Agreement on sampled inputs is not a proof of universal equivalence |
| Agent/memory architecture | Matched model, tool and resource budgets, fixed tasks, baseline without candidate mechanism, controls for retrieval/context, blind scoring when possible, failure and leakage checks | A helpful anecdote or synthetic score alone does not establish deployment utility |
| Statistical or learned behaviour | Specify population/inputs, primary outcome, comparison, seed/split policy, repeated independent units, effect and uncertainty, calibration/holdout separation | Post-hoc selection, reused holdout or underpowered null results do not establish absence of effect |

Adapt rather than blindly applying these patterns. For a deterministic equivalence check, exhaustive coverage or a proof may be preferable to statistical repetition. For noisy results, estimate variability in a pilot and justify sample size or precision targets. Record the unit of replication; repeated measurements on one input are not independent generalisation evidence.

## Decision table

Declare conditions before evaluation:
- **Pass:** valid run meets the predeclared criterion, including required quality/correctness constraints.
- **Fail:** valid run fails a criterion sufficient to reject the scoped claim.
- **Inconclusive:** valid evidence is too imprecise, mixed or incomplete to decide.
- **Invalid:** violated preconditions, corrupted data, protocol deviation or failed instrumentation prevents interpretation.

Specify distinct engineering vs scientific acceptance scope. Never convert invalid or inconclusive into a pass. Report unexpected results as exploratory; any revised hypothesis/threshold requires fresh prospective evidence. Avoid optional stopping after a favourable result; declare budget and stopping conditions in advance.

## Portable brief checklist

- ID/version, question, decision, class, provenance and scope.
- Main claim, competitor/null, predictions, baseline, controls and variables.
- Inputs/splits, instrumentation, reference, metrics/units, tolerances and rationale.
- Procedure, repetitions or proof obligations, analysis, uncertainty, decision and abort rules.
- Expected artifacts, reproducibility and independent-review requirements.
- Resource bounds, preconditions, potential confounders and transfer limitations.
- Explicit authorisation outstanding (if any), next step, disposition if result is negative or inconclusive.

If the evidence is insufficient to specify a credible protocol, deliver a bounded feasibility/calibration proposal and the information needed for a later frozen design instead.
