# Assignment: refutation review of claim L13503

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
- Convention: `[map: odd-point Syracuse map]`, the map
  `O(z) = (3z + 1) / 2^(v2(3z + 1))` on the odd positive integers, where
  `v2` is the exponent of 2. `log2` and `log3` are the logarithms to base 2
  and 3, and `ln` the natural logarithm.
- Ledger rows consumed by the frozen statement and proof: **none**. This list
  was derived from the frozen text. The proof page says that it uses no claim
  of the corpus and proves the identities it needs.
- Published results consumed: **one**, the finite-place rational Subspace
  theorem, as published. The library's page for it is copied whole into
  `subject/premises/subspace_theorem.md`. The library holds the theorem at
  read status "claims checked": its statement was compared with the page
  image of the paper it is taken from, and its proof was not verified. The
  theorem's own proof is outside your subject, and the claim is a theorem
  conditional on it as published. What is in your subject is whether the
  proof applies it exactly as that page states it.
- The Statement section and the proof page name no other claim. If you find
  that the proof rests on anything else outside itself, that is a defect of
  this assignment: disclose it in your report.

## 3. The exact subject

Frozen on 2026-11-30 at 00:25:33Z. By the repository's convention a subject
is named by its paths and the UTC time of the freeze, not by a revision
identifier; the checkout that the hand-off message names stands at the
frozen text. Repository-relative paths:

- `wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index.md`:
  its `statement:` field and its Statement section only;
- `wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/_proof.md`;
- `wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/_index.md`;
- `wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/main.py`.

Read the frozen extraction of these, built for you, in the folder `subject/`
beside this file:

- `subject/statement.md`
- `subject/_proof.md`
- `subject/evidence/_index.md`
- `subject/evidence/main.py`
- `subject/premises/subspace_theorem.md`, the library's page
  `library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem.md`,
  whole. The lines at its end that name the claims consuming the theorem,
  this claim among them, are not evidence for anything.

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
`wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/`.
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

The proof consumes no claim. Part (e) of the report is the check that the
one published theorem is the only thing outside itself that the frozen proof
rests on, and that it is used as stated. If you find another consumed
premise, name it and say that its standing was not supplied.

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

Attack, among whatever else you find: each of clauses (a), (b) and (c) on
its own, and whether the `statement:` field and the Statement section say
the same thing, including the definitions of path, band system, clean and
exceptional step, the clock k and the set E, and the quantifiers (one
`eps_0` and one `X_0` for every X and every band system); the labels, the
identity of Lemma 2.1 across exceptional edges, the least residue of
Lemma 2.2 and the inequality `2X < q`; Lemma 3.1 at its edges (a value
equal to 1, a value at the edge of a band, the case `alpha + delta = 2`);
the count `(m + 1)^2` of Lemma 3.2 and its lower bound on the advances equal
to 1; the definition of a record, the pairs of Lemma 4.1 at the boundaries
of blocks and pieces, the direction of its bound (iii), and the count of
Lemma 4.2, with its budget of advances, for a suffix as well as for the
whole path; the product form (5.1); the small endpoints of section 6; the
application of the published theorem in Lemma 7.1, hypothesis by hypothesis
against `subject/premises/subspace_theorem.md`: the set of places, the
independence of each pair of forms, the absolute values, the norm, vectors
that are not primitive, what a proper subspace is in the plane, and whether
the threshold is uniform in P, D, M and w as the lemma says; the pieces and
display (8.1); the rise bound of Lemma 8.1; Lemma 8.2, each numerical
exponent on its own, and whether its bounds hold for strings that no path
realizes; the passage from equal bin sums to (8.3), and from (8.3) to
equality at each position; the counts 6 and 15; Lemma 8.4; the number of
target bins and the count of Lemma 8.5, including whether every endpoint is
counted at least once; the two exponents of section 9, the definition of an
admissible pair, the existence of one, the order of the choices, and whether
any threshold depends on the band system or on a path; clause (b): the rank
argument, the count of exceptional edges, the count of windows and the final
inequality; clause (c): that a cycle supplies the paths, and the margin
bound with its constant; every remark of section 12 on its own, including
the remark on rational seeds and the remarks given only in outline; whether
the evidence checks what it says it checks and could fail; and whether the
finite checks are anywhere presented as more than they are. Try to break
clause (a) in a model you can compute: count endpoints exhaustively at small
X, look for a family of paths that the records do not cover, and test the
step from equal bin sums to equal numerators at finite sizes. Say exactly
which step of the proof fails if the claim fails there, and say what a
finite failure does and does not show for a statement that holds only for
large X.
