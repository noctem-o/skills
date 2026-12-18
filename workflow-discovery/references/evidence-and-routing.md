# Evidence and routing

## Evidence model

Prefer a task episode with the original user request, relevant actual actions/results, subsequent correction or acceptance and enough surrounding context to understand scope. A user statement is strong evidence of what they requested, not necessarily evidence that a procedure works. Tool receipts and artifacts support outcomes; an agent self-report is reported evidence. A summary, recalled preference or incomplete excerpt is a lead, not equivalent to a complete record. Use a private locator or locally meaningful pseudonymous ID for traceability; cite dates and revisions when material. Avoid raw quotes unless essential and appropriate to the private context.

Evidence confidence for a pattern:
- supported: at least two independent relevant episodes with consistent direct evidence, or a current explicit scoped user instruction (label the latter as an instruction, not recurrence).
- provisional: one relevant example, partial evidence, or an inference from observed actions without explicit confirmation.
- conflicted: material counterexamples, incompatible user directions or unresolved applicability; narrow scope or ask.
- unknown: relevance, evidence access or outcome is insufficient.

Confidence is separate from impact and from the effectiveness of the proposed change. Don't count a user's correction twice because it is quoted in a handoff. Don't assume silence means approval. Distinguish counterexamples from changed requirements; preserve the earlier context, don't globally override it. Prefer explicit present intent to inferred habits.

Search a balanced sample: include routine successful episodes, failures, recent and relevant older work, and known counterexamples. Explain sampling bias (e.g. only summaries, only one project, only failures, truncated results). Don't expose private chat text in public artifacts. No user categorisation, personality scores or sensitive-trait inference. Examine process and outputs, not presumed mental states.

## Intervention routing

| Signal | Smallest candidate | What to check |
|---|---|---|
| Recurring multi-step work with identifiable entry and exit | Reuse, revise or propose a skill | Similar skill exists? Reliable trigger? Actual friction? |
| Repeated direction applying broadly | Scoped rule or preference | User explicitly wants generalisation? Exceptions? |
| Repeatable output structure or starting text | Template | Does procedural guidance add value beyond a template? |
| Repeated fragile exact calculation or verification | Deterministic helper | Inputs, failure modes, reproducibility, security |
| Repeated timed or event-driven action | Automation proposal | Consent, schedule, review, side effects, noise |
| Stable project facts or decisions | Project documentation | Source of truth and revision |
| Missing access or tool capability | Capability/configuration proposal | Necessary and authorised? Simpler manual alternative? |
| Skill rarely relevant, overlaps or misfires | Narrow trigger, consolidate, propose retirement | Actual opportunity denominator; no removal based on absence alone |
| One-off, low impact, resolved, unconfirmed or costly to encode | No change / gather evidence | What would change this assessment? |

A skill isn't a repair for every failure. Fix the root constraint first if the intervention cannot affect it. Reuse external candidates only after reading their actual instructions and verifying trust, permissions, dependencies and license; never install or execute discovery results. External search should use generic task terms only and never private identifiers or content. Disclose search unavailable if appropriate; don't invent competitors.

Prioritise high-confidence, high-value, low-overhead candidates. Give hypotheses rather than fabricated time/token savings. Note if a candidate is highly useful but still unproven, or if a guardrail is important despite rare occurrence. Ask only questions that could change the recommendation.
