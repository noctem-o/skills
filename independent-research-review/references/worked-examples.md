# Worked examples

Two real projects, described without names. Both had an AI author, a reviewer on a different model, and a person who decided.

## A. A bounded counting model with a certificate checker

The question was what can be guaranteed about the origins of reports when some citations are missing. The author returned proofs, a small program, a checker and 17 controls.

| What happened | Lesson |
|---|---|
| All 29 defects planted by the author were caught. The reviewer planted 14 others, and 12 survived | A detection rate describes the chosen defects |
| The checker had never been given a forged path, because nobody had listed the case | Ask which rule has no test, not only whether the tests pass |
| "A recorded citation may be wrong" had two readings: remove it, or redirect it. The text used one and argued with the other | Try a second reading of every definition |
| The reviewer corrected a statement that a problem was hard for three items. It is hard only if the number of items grows | Check what a complexity claim holds fixed |
| The author found an overbroad comment in the reviewer's script, and the reviewer confirmed it | Findings go both ways. Check the reviewer too |
| The author had seen the 14 defects before fixing. All were then caught | This showed that the fixes worked, not that the tests were good. The closure review brought a new set |
| 23 defects were noticed only because the program crashed. For 17 of them the control had stopped at its first failing case. Versions that did not crash exposed 3 more gaps | Run every case, and report the most telling failure |
| One control passed because the count was wrong, not because the forged item was refused | Pair each refusal with a twin that must pass |
| A budget was tested only for moving in the right direction. A version that added two instead of one survived | Test the exact value |
| Defects in existing checks did not show that one operation turned invalid input into valid input. A direct probe did | Look for missing rules separately |
| The closure review found two small defects, five test gaps and one wording error. None allowed a false acceptance, and the reviewer recommended closing | Residuals can be recorded and closed |
| The author then fixed them in a derivative marked "author-verified" | Acceptance stays with the reviewed bytes |

**The "blind" derivation.** The session log showed it written and run before the first author file of that version was opened. The reviewer already knew the topics from the first review. So the record says "derived before inspection, according to the tool's log", and not "blind, as proved by the hash".

## B. A feature that shows the state of live sessions

The question was whether a user interface shows what each connected agent program really reported, over several protocols. There were no proofs. The first review asked for three fixes before merging. The closure review checked these and one more.

| What happened | Lesson |
|---|---|
| Each verdict named one exact commit, and the reviewer checked against pinned versions of the protocol schemas | Pin the specification as well as the code |
| The author sent adapted versions of the reviewer's first scripts. The closure reviewer read them, did not count them as independent evidence, and wrote new ones | Shared scripts share mistakes |
| The same new scripts ran unchanged on three revisions. The faults showed on the earlier ones and were gone on the last | Show that a check can fail before trusting its pass |
| Some cases passed on every revision, and the report said so | A pass that never failed says little about the fix |
| The original commits and the first review were kept as they were | Correct by adding, not by rewriting |
| One possible hardening was recorded as an observation that does not block | Not every observation is a gate |
| Acceptance covered recorded test data. Use with live providers stayed open and was named as such | State what the evidence never touched |
