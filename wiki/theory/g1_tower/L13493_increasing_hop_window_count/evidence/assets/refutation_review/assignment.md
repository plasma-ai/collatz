# Assignment: refutation review of claim L13493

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
  logarithm to base 2, and `ln` and `exp` are the natural logarithm and
  exponential.
- Ledger rows consumed by the frozen statement and proof: **none**. This list
  was derived from the frozen text. The proof page says that it uses no claim
  of the corpus and proves the identities it needs about runs and hops.
- Published results consumed: **one**, Theorem 3.1 of Evertse and Ferretti
  (2013), as published. The statement says so. The library's pages that state
  the theorem and the definitions it uses are copied whole into
  `subject/premises/`. The library holds the theorem at read status "claims
  checked; proof not verified": its statement was compared with the print,
  and its proof was not. The theorem's own proof is outside your subject, and
  the claim is a theorem conditional on it as published. What is in your
  subject is whether the proof applies it exactly as those pages state it.
- If you find that the proof rests on anything else outside itself, that is a
  defect of this assignment: disclose it in your report.

## 3. The exact subject

Frozen on 2026-11-29 at 10:26:36Z. By the repository's convention a subject
is named by its paths and the UTC time of the freeze, not by a revision
identifier; the checkout that the hand-off message names stands at the
frozen text. Repository-relative paths:

- `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_index.md`:
  its `statement:` field and its Statement section only;
- `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_proof.md`;
- `wiki/theory/g1_tower/L13493_increasing_hop_window_count/evidence/_index.md`;
- `wiki/theory/g1_tower/L13493_increasing_hop_window_count/evidence/main.py`.

Read the frozen extraction of these, built for you, in the folder `subject/`
beside this file:

- `subject/statement.md`
- `subject/_proof.md`
- `subject/evidence/_index.md`
- `subject/evidence/main.py`
- `subject/premises/theorem_3_1.md` and `subject/premises/definitions.md`,
  the library's pages
  `library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1.md` and
  `library/evertse_ferretti_2013_quantitative_subspace/definitions.md`,
  whole. The lines at the end of the first that name the claims consuming
  the theorem are not evidence for anything.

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
`wiki/theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/`.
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

The proof consumes no claim of the corpus, so part (e) of the report is the
check that this is true of the frozen text, and that the one published
theorem is the only outside result the proof rests on. If you find another
consumed premise, name it and say that its standing was not supplied.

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

Attack, among whatever else you find: the statement on its own, and whether
the `statement:` field and the Statement section say the same thing,
including the definitions of anchor, depth, `G_i`, hop and admissibility,
and the quantifiers over orbits and over the sequence of windows; the hop
identity, the bound on the toll and the height bound, with the role of
`2 G_i < 3 d_(i+1)`; the window vector, its prefix sums and their 2-adic
valuations; the height of the window vector against N, with the greatest
common divisor; the three places, the choice of forms at each, and the
product inequality with its margin, every inequality and its direction,
strict or not; the bounded variation of the exponents and the count of the
grid of fixed systems, with the rounding of the exponents, and whether every
admissible window really satisfies one of the fixed systems; the application
of the published theorem in section 8, hypothesis by hypothesis against
`subject/premises/`: the field, the places, the normalization of the
absolute values and of the height, the forms and their determinants, the
exponents and their sum, the height cutoff, the count, and what kind of
object the conclusion covers; the independence of windows whose hops
increase: the determinant, the permutation of least valuation, and
strictness; the final count `exp(1000 k)` from the number of systems, the
number of subspaces and the independence, with its arithmetic at small k as
well as large; the clause for `k = 1`; whether the evidence checks what it
says it checks and could fail; and whether the finite checks are anywhere
presented as more than they are. Try to build a counterexample or a
contradiction: windows that satisfy the page's local inequalities but for
which a step of the count fails, or a parameter at which a stated numerical
inequality is false.
