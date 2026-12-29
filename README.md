Current baseline: v0.2.0 (decision-foundations additions are candidates, pending review)

A collection of portable Agent Skills for research, independent learning and future Recension Research workflows. No model-specific tool calls, downloads, background services, credentials or automatic writes are required.

## Skill index

| Skill | Purpose | Entry point |
|---|---|---|
| interesting-things | Research discovery, evidence-weighted ranking and intellectual exploration | [SKILL.md](interesting-things/SKILL.md) |
| teach-me | Adaptive teaching, prerequisite maps and independent assessment | [SKILL.md](teach-me/SKILL.md) |
| catch-up | Read-only context reconstruction, decision provenance and proposed handoffs | [SKILL.md](catch-up/SKILL.md) |
| workflow-discovery | Evidence-led workflow improvement, skill discovery and evaluation proposals | [SKILL.md](workflow-discovery/SKILL.md) |
| touch-base | Cross-conversation synthesis, changed thinking and dormant research threads | [SKILL.md](touch-base/SKILL.md) |
| research-to-experiment | Bounded, falsifiable experiment proposals and explicit decision criteria | [SKILL.md](research-to-experiment/SKILL.md) |
| independent-research-review | Author–reviewer research with separate verdicts, bounded remediation and closure | [SKILL.md](independent-research-review/SKILL.md) |
| design-principles | Durable normative commitments and explicit design trade-offs | [SKILL.md](design-principles/SKILL.md) |
| project-goals | Project and subsystem outcomes, baselines, targets and guardrails | [SKILL.md](project-goals/SKILL.md) |

Each skill directory is self-contained. Use the same pattern for future skills: a short skill definition, supporting references as needed, and behavioural acceptance tests. Keep personal learner state outside the repository.

## Start

Copy each complete skill directory (`interesting-things/`, `teach-me/`, `catch-up/`, `workflow-discovery/`, `touch-base/`, `research-to-experiment/`, `independent-research-review/`, `design-principles/`, `project-goals/`) to the skill directory supported by your chosen agent, or use that agent's import interface if it supports folders/archives. Installation locations and automatic trigger behaviour depend on the host. Do not place the entire pack into a single skill folder. In a generic chatbot, paste the relevant SKILL.md and the referenced files, or attach them and ask the model to follow them. If automatic invocation fails, explicitly say to use the named skill.

Try:
- "Interesting things" — a numbered, sourced menu of discoveries.
- "Interesting things, but outside my current projects."
- "Challenge 3" or "Compare 2 and 4" after a menu.
- "Teach me 2, Socratic mode" after selecting from a menu.
- "Teach me Galois connections in a research lab format."
- "Quiz me on numerical stability; don't give hints until I answer."
- "Save state" or "Resume from this JSON."
- "Catch me up on Noetome PR #9" — reconstruct the known state without starting work.
- "Why did we decide that?" — trace the actual decision record.
- "What should I pass to Astra?" — draft a handoff without sending it.
- "What skills would help me?" — analyse relevant authorised examples and propose the smallest useful interventions.
- "Did this skill actually help?" — review evidence or design a bounded comparison without running one.

- "Touch base — what threads are coming together across our recent conversations?"
- "Touch base, archaeology mode: what promising ideas did we leave behind?"
- "Turn this architecture into a small experiment I could run locally." — propose a protocol without running it.

- "What design principles should guide this decision?" — reconstruct or propose commitments without ratifying them.
- "How should we measure success of this subsystem?" — define outcomes and keep unknown baselines unknown.

Default discovery: recent and archival sources, ranked for value with breadth and caveats. Default tutor: one question per turn; direct briefing and research lab are available. Teaching is not automatically triggered by ordinary explanation requests.

## How the skills fit together

Use interesting-things to discover candidates, touch-base to connect ideas across time, research-to-experiment to design a test of a selected claim, and teach-me to develop prerequisites. Use catch-up to reconstruct one undertaking and workflow-discovery to improve agent collaboration. These are optional transitions, not an automatically executed chain. Touch-base and research-to-experiment are read-only advisory skills; neither needs a persistent state file.

## Decision foundations (SKILLS-DECISION-FOUNDATIONS-001A)

Use design-principles for what a project should preserve or prefer; project-goals for what outcomes matter and how to assess them. These are independently installable, read-only advisory skills. Neither is a prerequisite for the other. Start with the user's question and use only as much structure as it warrants.

| Question | Skill |
|---|---|
| What commitments constrain this choice? | design-principles |
| What counts as success, and how could we measure it? | project-goals |
| What evidence would distinguish the options? | research-to-experiment |
| Can the result withstand a genuinely independent challenge? | independent-research-review |
| Who may accept or authorise it? | The human decision authority, not a skill |

The optional [decision protocol](design-principles/references/decision-protocol.md) and [JSON schema](design-principles/references/decision-record.schema.json) have byte-identical copies in each new skill so each directory works alone. They do not replace existing experiment or review protocols. Markdown is equally valid. No storage, automatic dispatch, decision ledger or gating engine is implied. The schema is advisory-only, with links to original evidence, candidate revision and scope. An existing human decision is evidence about that decision, not a transferable authorisation. A schema-valid record does not establish its authenticity, authority, empirical truth or independence.

The [synthetic unknown baseline example](examples/decision-foundations/unknown-baseline.json) demonstrates one record; it is not project data. Unknown is not zero. Preserve observed/reported/inferred distinctions, explicit conflicts, frozen criteria, author/reviewer attribution and exact acceptance scope. Pass only the question and authorised definitions to a reviewer before independent derivation; keep author results separate. Do not automatically move between skills, run experiments, edit files or accept results.

The concepts of durable principles, project goals and empirical research were inspired by [Lauren Tan's public description](https://x.com/poteto/status/2137630422595231887). The implementation here is original and reuses this pack's existing research and review workflows rather than adding a duplicate empirical-research skill.

## State

The discovery and teaching skills include the same seed research profile and state schema (version 1.0.0). They remain functional if installed separately. Update the profile only when you choose to revise the research context; keep the copies identical when updating both skills. The profile is dated, not live repository status. Do not commit private learner records to a public repository.

Copy `examples/empty-state.json` to a private location of your choice for persistence (or paste it directly into a conversation). Tell the agent to use that file when you want continuity; it has no prefilled assessment or history. Its timestamp is an illustrative placeholder; update it on first use. A state file is not automatically discovered, loaded, saved or synchronised. The agent can produce an updated JSON object when you ask. Pass the latest learning state to either discovery or teaching skill. Catch-up uses a separate proposed-handoff schema, not the learner state; it never writes checkpoints. In a text-only host, copy/paste works.

`examples/sample-state.json` is synthetic; never import as your real assessment.
`examples/sample-discovery.json` demonstrates a report only and is not a fresh research scan.

## Attribution and versioning

The teaching skill adapts Jane Street's MIT-licensed `socratic-tutor`. Its original licence is in `teach-me/LICENSE.md`; provenance and changes are in that skill's references. Catch-up draws on Lauren Tan (poteto)'s MIT-licensed pstack recall and why skills; see [catch-up attribution](catch-up/references/upstream-notice.md) and [licence](catch-up/LICENSE.md). No claim of upstream endorsement. The repository's existing [Apache-2.0 licence](LICENSE) applies to original contributions; the upstream material in teach-me retains its MIT terms and copyright notice.

This repository distributes skill source for review and optional installation. It does not install or activate skills in any host, and contains no real learner assessments.

## Optional validation

With Python 3 and installed `PyYAML` and `jsonschema`, run `python tests/validate_pack.py` in this directory. The validator checks frontmatter, internal reference paths, schema syntax, shared-file identity, examples and selected semantic invariants. It does not call any external services. The skills also describe manual checks for hosts without Python.

For catch-up, run `python -B tests/validate_catch_up.py`. It checks structured normalised evidence fixtures, schema and handoff invariants. Live model behavioural testing is a separate step; see `tests/catch-up/forward-test-cases.md`.

For workflow-discovery, run `python -B tests/validate_workflow_discovery.py`. This checks the optional advisory report schema, references and selected evidence invariants with synthetic cases. See [forward tests](tests/workflow-discovery/forward-test-cases.md) for separate model behaviour tests. It requires no private records.

For the new advisory skills, see [touch-base forward tests](tests/touch-base/forward-test-cases.md), [research-to-experiment forward tests](tests/research-to-experiment/forward-test-cases.md) and [independent-research-review forward tests](tests/independent-research-review/forward-test-cases.md). The pack validator checks their structure and references; behavioural tests require separate fresh model runs.

For decision foundations, run `python -B tests/validate_decision_foundations.py`. It checks schema validity, portable shared-file identity, synthetic positive and negative records, and selected reference/status/revision/scope consistency. It does not establish evidence truth or validate natural-language reasoning. See [adversarial forward tests](tests/decision-foundations/forward-test-cases.md) for separately authorised behavioural evaluation; these have not been run.
