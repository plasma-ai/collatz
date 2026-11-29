# Assignment: refutation review of claim L13499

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
- Ledger rows consumed by the frozen statement and proof: **one**, L328, the
  effective irrationality measure of `log2 3`. This list was derived from the
  frozen text. L328's exact `statement:` field and its row of the standing
  table are in `subject/premises/L328.md`. It stands at tier 1. The proof
  uses it with `p = n`, `q = K`. Its own proof is outside your subject; what
  is in your subject is whether the proof uses it exactly as that field
  states it.
- Published results consumed: **one**, Theorem 2 of Evertse (1984), as
  published. The library's result page for it, with the definitions it uses,
  is copied whole into `subject/premises/evertse_theorem_2.md`. The library
  holds the theorem at read status "claims checked; proof not verified": its
  statement was compared with the print, and its proof was not. The
  theorem's own proof is outside your subject, and the claim is a theorem
  conditional on it as published. What is in your subject is whether the
  proof applies it exactly as that page states it.
- The Statement section names, as context, one other claim, L13501, and the
  published ceiling of Simons and de Weger. Neither is a premise. If you find
  that the proof rests on either, or on anything else outside itself, that is
  a defect of this assignment: disclose it in your report.

## 3. The exact subject

Frozen on 2026-11-29 at 11:40:30Z. By the repository's convention a subject
is named by its paths and the UTC time of the freeze, not by a revision
identifier; the checkout that the hand-off message names stands at the
frozen text. Repository-relative paths:

- `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index.md`:
  its `statement:` field and its Statement section only;
- `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_proof.md`;
- `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/_index.md`;
- `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/main.py`.

Read the frozen extraction of these, built for you, in the folder `subject/`
beside this file:

- `subject/statement.md`
- `subject/_proof.md`
- `subject/evidence/_index.md`
- `subject/evidence/main.py`
- `subject/premises/evertse_theorem_2.md`, the library's page
  `library/evertse_1984_sums_of_s_units/theorem_2.md`, whole. The lines at
  its end that name the claims consuming the theorem are not evidence for
  anything.
- `subject/premises/L328.md`, the `statement:` field of
  `wiki/theory/g1_tower/L328_rhin87_effective_measure/_index.md` and that
  claim's row of `wiki/standing.md`.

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
`wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/`.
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

The proof consumes one claim, L328, whose standing row is supplied: tier 1.
Part (e) of the report is the check that L328 and the one published theorem
are the only things outside itself that the frozen proof rests on, and that
each is used as stated. If you find another consumed premise, name it and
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

Attack, among whatever else you find: each of claims (i) and (ii) on its
own, and whether the `statement:` field and the Statement section say the
same thing, including the definitions of maximal odd run, circuit, K and m,
the quantifiers of (i) (the constant depends on r and lam only), and the two
forms of (ii); the five elementary facts (F1) to (F5) at their edges (depth
1, an orbit that enters the cycle `{1, 2}`, a number of runs larger than the
number of circuits of a cycle); the hop identity, the vector Z, its partial
sums and the size bound (M); the application of the published theorem in
sections 3 and 7, hypothesis by hypothesis against
`subject/premises/evertse_theorem_2.md`: the field, the set of places and
its subset, the normalization of the absolute values and of the norm,
integrality of the coordinates, the nondegeneracy condition for every
nonempty subset, what the constant depends on, and the direction of the
inequality; the passage from it to (E) and to claim (i): the cancellation of
the gap lengths, the choice of eps, the sign of each coefficient, and the
case `r = 1`; in claim (ii): that the least element of a cycle starts a
circuit, the cycle identity, the bound on the least element from L328
exactly as its statement field gives it, the constants 175, 22 and 7/2, the
chaining over blocks of r circuits, with indices read around the cycle and
the last short block, the inequality (R), the choice of r, and the
finiteness step, including an empty set of m and the trivial cycle; the
equivalence of the two forms of (ii); the statement that the result is
ineffective, and exactly what is not computed; the two remarks of section 8,
each on its own; the paragraph "Reading" of the Statement section, each
sentence on its own (what a published ceiling is said to be is outside your
material: say so, and do not take it on trust); whether the evidence checks
what it says it checks and could fail; and whether the finite checks are
anywhere presented as more than they are. Try to build a counterexample to
claim (i) in a model you can compute, such as `r = 2` with lam near 1 on the
family of section 8, or orbits of the maps `x -> (3x + q)/2` for small odd
q, and say exactly which step of the proof fails for that model if the claim
fails there.
