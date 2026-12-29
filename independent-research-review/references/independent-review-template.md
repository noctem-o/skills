# Independent review template

Delete no field. The order of the parts is the order of the work.

```text
REVIEW ID AND DATE:
REVIEWER:
WORK REVIEWED (name | version | digest of its manifest):
SCOPE AND CRITERIA (copied from the assignment, not extended):

INDEPENDENCE
  Did the reviewer write or advise on any part?
  Shared with the author (brief, sources, tools, model family, earlier reviews):
  Seen before the derivation:
```

## 1. Derivation before inspection

Write the derivation and its test script here before opening results.

```text
FILES OPENED FIRST (questions and definitions only):
MY RESULTS:
RECORD THAT SUPPORTS THE ORDER, AND ITS LIMITS:
COMPARISON WITH THE AUTHOR (claim | same, different, not derived):
```

## 2. Reproduction

Clean copy, command, exit code, which outputs are identical in bytes, which are not and why.

## 3. Falsification

For each central claim: the attempt, the smallest counterexample or "none found in this range", and a second reading of the specification if there is one.

## 4. Planted defects and missing rules

Fix the number of defects before the first run: ____

| Defect | Rule it breaks | Outcome | Witness |
|---|---|---|---|
| | | wrong answer noticed / crash only / refused for another reason / equivalent / survived | |

- For each "crash only": try a version that does not crash.
- For each "equivalent": give the reason.
- Missing rules: one hostile input for each stated rule of the format.
- Never add these results to the author's own.

## 5. Findings

| ID | Finding | Witness | Effect: false acceptance, wrong value, crash, wording | Blocks acceptance? Which criterion? |
|---|---|---|---|---|

## 6. Verdicts

| Question | Verdict | Basis | Not covered |
|---|---|---|---|
| Is the mathematics or argument right? | | | |
| Does the implementation do what is specified? | | | |
| Could the tests have found it wrong? | | | |
| Does it reproduce from the archive? | | | |
| Close, remediate or reject? | | | |

"Close" with a list of residuals is a complete verdict. The decision belongs to the decision authority.
