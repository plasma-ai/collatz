# Assignment: refutation review of claim L13496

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
  logarithm to base 2 and `ln` the natural logarithm.
- Ledger rows consumed by the frozen statement and proof: **none**. This list
  was derived from the frozen text. The proof page says that it uses no other
  claim of the corpus and proves the cycle facts it needs.
- The statement names one hypothesis, (H68): the T-orbit of every positive
  integer below `2^68` contains 1. Two sentences of the statement are
  conditional on it, and the statement says that every other sentence holds
  without it. (H68) is a hypothesis of those two sentences, not a premise you
  are asked to verify: the published computation behind it is outside your
  subject, and section 6 of the proof page says how the proof reads it. What
  is in your subject is whether the proof uses (H68) only where the statement
  says, and only in the form stated.
- The proof page's section 9 names two theorems of a book on continued
  fractions in a remark that it says the proof does not use. If you find that
  the proof does rest on these, or on anything else outside itself, that is a
  defect of this assignment: disclose it in your report.

## 3. The exact subject

Frozen on 2026-11-29 at 10:23:34Z. By the repository's convention a subject
is named by its paths and the UTC time of the freeze, not by a revision
identifier; the checkout that the hand-off message names stands at the
frozen text. Repository-relative paths:

- `wiki/theory/g0_cycles/L13496_collective_cycle_margin/_index.md`:
  its `statement:` field and its Statement section only;
- `wiki/theory/g0_cycles/L13496_collective_cycle_margin/_proof.md`;
- `wiki/theory/g0_cycles/L13496_collective_cycle_margin/evidence/_index.md`;
- `wiki/theory/g0_cycles/L13496_collective_cycle_margin/evidence/main.py`.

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
`wiki/theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/`.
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
this is true of the frozen text, and that (H68) enters only as the stated
hypothesis of the two conditional sentences. If you find a consumed premise,
name it and say that its standing was not supplied.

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

Attack, among whatever else you find: each sentence of clauses (a), (b) and
(c) on its own, and whether the `statement:` field and the Statement section
say the same thing; the facts about cycles of section 1 (injectivity on the
points of cycles, no point divisible by 3, the bound on a run of odd points);
the bijection between residue classes modulo `2^j` and parity words, and the
affine form of j steps with its two consequences; in the one-step lemma, the
split of the points up to V by the size of their j-th iterate, the
injectivity used for the first part, the count of at most two integers of
`[1, V]` in a class for the second, and the ends of the ranges; the binomial
tail with its exact integer comparisons; the induction that closes the
recursion with the constant 10 and the exponent 19/20, at small V and at its
base; the
margin identity of one cycle and the comparison of the even and the odd
points; the passage from the counting function to the sum of the margins,
including the order of summation, convergence, and "each cycle once"; the
certificate of section 7: the recursion, its initial values under (H68), the
exact sum, the tail, every rounding and its direction, and whether two
constructions that agree could both be wrong in the same way; the step from
a total margin below 1/4 to `n = ceil(K theta)` and to
`ceil(K theta) - K theta < 1/4` for every cycle; in clause (c), each of the
steps of section 8, the definition of flatness and of R and m, the monotonic
decrease of B(K) from `K = 2`, the limit, and the density-zero argument with
what it assumes; whether the sentences said to hold without (H68) use it
anywhere; the remarks of section 9, each on its own, with the numbers they
print (the table they mention is on the claim's card, outside your
subject); whether the evidence checks what it says it
checks and could fail; and whether the finite checks are anywhere presented
as more than they are. Try to build a counterexample to clause (a) in a
model you can compute, such as the cycles of the maps `x -> (3x + q)/2` for
small odd q, and say exactly which step of the proof fails for that model if
the clause fails there.
