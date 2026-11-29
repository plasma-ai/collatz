# Assignment: refutation review of claim L13486

You are the independent reviewer of one mathematical claim. You are not its
author and you had no part in constructing it. This assignment, the contract
beside it and the frozen subject are everything you are given.

## 1. The charge

Refute the claim. Find a real error, a counterexample, an unproved step that
the proof's validity rests on, or a failure from the audit checklist.
Agreement is not the goal. If the claim survives, your report must exhibit
serious attacks and say why each failed.

## 2. The claim, its convention, and the ledger rows it consumes

- The exact claim statement is the `statement:` field, copied whole at the
  head of `subject/statement.md`.
- Convention: `[map: T]`, the shortcut map `T(x) = x/2` for even x and
  `T(x) = (3x+1)/2` for odd x, on the positive integers. `log2` is the
  logarithm to base 2.
- Ledger rows consumed by the frozen statement and proof: **none**. This list
  was derived from the frozen text. The proof page says that it uses no other
  claim and no published result, and that it proves the standard facts it
  needs. It names one other claim, L13487, once, as a later user of one of
  its bounds; that is a mention, not a premise. If you find that the proof
  does rest on something outside itself, that is a defect of this
  assignment: disclose it in your report.

## 3. The exact subject

Frozen on 2026-11-29 at 10:02:13Z. By the repository's convention a subject
is named by its paths and the UTC time of the freeze, not by a revision
identifier; the checkout that the hand-off message names stands at the
frozen text. Repository-relative paths:

- `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_index.md`:
  its `statement:` field and its Statement section only;
- `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_proof.md`;
- `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/_index.md`;
- `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/main.py`.

Read the frozen extraction of these, built for you, in the folder `subject/`
beside this file:

- `subject/statement.md`
- `subject/_proof.md`
- `subject/evidence/_index.md`
- `subject/evidence/main.py`

The card's standing, significance and roadmap text and its tier are outside
your subject and are not in the extraction.

## 4. The contract

`contract.md`, beside this file, holds the report contract, the rules for
independent routes, the grading rules with the verdict words, and the
complete audit checklist with this repository's addition, copied whole from
the repository's verification page. Your report must meet the report
contract in every part, or it is void. Give a verdict for every checklist
item and named pattern, marking the inapplicable ones explicitly.

## 5. Where your work is kept

The claim's durable verification home is
`wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/`.
You cannot write there. Instead:

- Your final message is the report, complete, in Markdown. It is filed
  unchanged as `report.md`.
- If your verdict relies on any computation, put the final code in the
  report, each program in its own fenced block under a line giving its file
  name, with the exact command that reruns it and the output you rely on. It
  is filed unchanged beside the report. Use exact arithmetic where the claim
  needs it.
- Keep temporary work in a scratch folder of your own. Nothing there is
  kept.

## 6. Dependencies at verdict filing

The proof consumes no claim, so part (e) of the report is the check that
this is true of the frozen text. If you find a consumed premise, name it and
say that its standing was not supplied.

## 7. Batch and cycle

This is a single claim, and the first review cycle of it.

## What you may read and run

- Read only this folder: this file, `contract.md` and `subject/`.
- Open no other file on this machine: not the repository, not any other
  folder beside or above this one, not any other claim. Do not search the
  web. If you believe you need something else, stop and say so in the
  report.
- You may rerun the frozen evidence. The message that hands you this
  assignment names a checkout that stands at the frozen revision. In it,
  run the command line of `subject/evidence/_index.md`, with and without
  `--quick`, without opening the checkout's files.
- You may write and run programs of your own, in your scratch folder, with
  that checkout's interpreter, as the same message says. Run them at low
  priority, one at a time.
- Change nothing outside your scratch folder.

## The report

Open with the subject block and the independence section that the contract
requires. In them, state your role as: a fresh-context reviewer, not the
author, given only this assignment; model Claude Opus 5.5. Record what you
read, what you ran, and whether anything outside the allowed material
reached you.

Then give parts (a) to (e) of the contract under identifiable headings,
your findings numbered F1, F2, ... with their exact witnesses or arguments,
and your verdict in full words, one of: **refutation-failed**,
**refuted-as-stated**, or **proof defective; statement unresolved**.

Attack, among whatever else you find: each clause of the statement on its
own, and whether the `statement:` field and the Statement section say the
same thing; the facts on diagonal convergents at their edges (degree 0,
`2m = n`, `2m + 1 = n`, contact `n + 1`, a window of one block, a
denominator that vanishes at 0); the uniqueness, rank and minor-vector step;
the exact contact and the monomial cross determinant of consecutive
convergents, and the bound for the last convergent; Hadamard's inequality
and the term-by-term 2-adic bound, with the roles of the slope and of the
spread; the integrality, the valuation and the size of the cleared integer
in clause (iii), every inequality and its direction, strict or not, and the
constant 1/100; whether clause (iv) needs anything that clause (i) does not
supply; the sentence after the clauses and the paragraph "Size of the
condition" with its table, each on its own; whether the evidence checks what
it says it checks and could fail; and whether the finite checks are anywhere
presented as more than they are. Try to build a counterexample: a window,
two consecutive convergents that both satisfy (A), and a positive integer
that follows the window.
