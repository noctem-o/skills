# Remediation and closure template

## A. Remediation, by the author

```text
REVIEWED VERSION (digest; stays unchanged):
NEW VERSION:
FINDINGS TO ADDRESS (closed list):
NOT PART OF THIS (new features, new theory, further gates):
```

For each finding, in this order:

1. Reproduce it with the reviewer's own witness.
2. Write down the expected result and freeze it, before changing the code.
3. Add a twin: a case that differs only in the fault and must be accepted.
4. Show that the control objects to the defect and accepts the clean version.
5. Fix. Look for the same mistake elsewhere.
6. Check that answers for valid input are unchanged, or list each change.

| Finding | Answer: accepted, partly, disputed | Change | Expected result frozen before the fix? | Evidence |
|---|---|---|---|---|

A control must run all its cases. If it stops at the first failure, a crash can hide a wrong answer.

If a finding changes the meaning of a result, stop and ask the decision authority.

## B. Does it need another cycle?

| Trigger | Yes or no, with evidence |
|---|---|
| A central claim is false | |
| A wrong claim is accepted as proven | |
| The result cannot be reproduced | |
| A criterion from the assignment is not met | |

All "no": close. Any "yes": the decision authority chooses between one more bounded cycle, a narrower claim and withdrawal.

## C. Closure record

```text
DECISION, DATE, BY WHOM (a person):
ACCEPTED ARTIFACT (name | version | digest):
ACCEPTED FOR (scope):
NOT ACCEPTED FOR (for example: operational use, later versions):
REVIEWER'S VERDICTS (each one, not a summary score):
DERIVATIVE, IF ANY: author-verified, derived from ____, not independently accepted
```

| Residual | Witness | Effect | Fixed in the derivative? | Owner |
|---|---|---|---|---|

| Contribution | Originator | Status: reviewed, new, computed, open | Evidence |
|---|---|---|---|

If the evidence for a reported result is missing, say so. A new proof is a new contribution by whoever wrote it.

## D. Archive check

- [ ] Assignments, all versions, reviews, scripts, logs, receipts and results are inside.
- [ ] Copies are compared with their sources byte for byte.
- [ ] Missing items are listed.
- [ ] One manifest covers everything and passes in a clean copy.
- [ ] Private paths, links and personal data are listed for redaction before sharing.
