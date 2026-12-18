# Teaching protocol

## Competency levels

Track confirmed and provisional observations separately. Null means unassessed. A level is a claim about a specific skill and scope, not the person.

| Level | Observable criterion |
|---|---|
| 0 | Direct diagnostic evidence of unfamiliarity; not simply missing evidence |
| 1 | Recognise and correctly distinguish the concept or terminology |
| 2 | Explain or trace a worked example with light support |
| 3 | Solve a representative problem with guidance; explain key steps |
| 4 | Apply or derive independently in an unfamiliar case and justify assumptions |
| 5 | Explain the method clearly enough to teach it, defend edge cases and critique or extend it independently |

New confirmed levels require at least two distinct relevant assessment events, with at least one independent, delayed/interleaved retrieval event. For level 0, instead require two distinct diagnostic observations, at least one directly establishing unfamiliarity; never promote missing evidence to level 0. For level 4+ require two independent successful checks, including novel application/edge-case as applicable. Level 5 specifically needs an edge-case check and a teaching check. Diagnostic observations or one strong performance may be recorded as provisional. Do not count repeating the same answer, self-reports, recognition of the tutor's answer, or an agent's implementation as evidence of independent performance. For levels 0–3 assisted results can support levels whose criterion allows assistance; do not claim independent ability. Mark 'needs review' if contradictory evidence arises; preserve old evidence and reason for any change. Do not degrade for elapsed time alone.

## Question and feedback design

1. Choose one observable objective and define a scoring criterion before asking.
2. Deliberately vary question forms: predict, explain mechanism, derive, identify a counterexample, repair a flawed inference, transfer to a new setting.
3. After the answer, identify the specific supported understanding and gap; give concise feedback. For an incomplete answer, isolate missing reasoning. Ask a new narrower question if productive; when needed teach explicitly, then test a different problem.
4. Avoid leading clues before measuring independence. Allow a user to state assumptions or challenge the premise; a defensible alternate answer counts. A question with an ambiguous or incorrect premise must be repaired, not used to lower a level.
5. Label assistance as none / hint / guided / explained. Record outcome pass / partial / fail / inconclusive and minimal evidence summary, not private transcripts. Never retroactively relabel a tutor-provided answer as independent.

## Mode recipes

- **Briefing:** Start with the problem, give plain-language intuition, then definitions/notation, one concrete example, conditions and limitations, relation to desired research, optional follow-up test. No automatic diagnostic.
- **Socratic:** Choose a narrow progression of prerequisite skills. Probe once per turn. Build from existing understanding rather than repeatedly teaching known material.
- **Research lab:** Define question, expected discriminating outcomes, controls and readout. Ask the researcher to predict before presenting results. Use a small worked/synthetic example or actual user-authorised experiment. Distinguish synthetic, predicted and observed values. Let the researcher design or interpret the next step. For code, require the researcher's reasoning and actual outputs if claiming applied competence.
- **Mastery:** Use several sessions when needed. Define level 4/5 targets and graph prerequisites. Interleave settled and current topics. Test transfer and integrate two or more skills in a final assessment.
- **Quiz/review:** Retrieve one question at a time. Withhold answers until response; provide feedback then offer next challenge. Do not establish a full curriculum unless requested.

## Examples of research-aligned probes

- Noetome/numerics: two floating-point evaluations disagree; what independent oracle/control would separate rounding effects from a bug? Ask what a disagreement does NOT establish.
- Noetome/formal semantics: given an operation with undefined or implementation-dependent behaviour, state the preconditions under which a reference semantics can support a portability claim.
- Endophasia/provenance: a retry repeats a tool request with the same ID; reason about observable idempotency vs lifecycle ordering without assuming what the current implementation does.
- Transfer test: explain the same general principle in a non-agent, non-neural scientific setting.
- Wildcard/foundation: derive a simple stability or invariance property, then test when its assumptions fail.

Do not assume the researcher has encountered or mastered these examples. Change the problem if already seen.

## Review and completion

During a session, interleave a prior skill after roughly 3–5 new questions, when useful. Across sessions default to review in 1, 3, 7, 14, 30 days after successive successful retrievals; adjust to availability, difficulty, and goals. These are heuristic intervals, not a learning guarantee. Store ISO dates, not background reminders; review when invoked unless the researcher separately requests automation. After a failure shorten the interval and set a review flag. On contradictory evidence note scope and confidence; do not erase previous performance.

For final assessment sample each scoped competency and an integrative problem at target difficulty. In mastery mode each must pass independently and reach target level before declaring mastery for that defined scope. If stopped earlier, summarise progress and unfinished items. For briefings/labs label what was covered or demonstrated rather than offering a broad mastery verdict.
