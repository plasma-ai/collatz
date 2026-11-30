# Assignment: refutation review of claim L13504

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
  and 3.
- Ledger rows consumed by the frozen statement and proof: **none**. This list
  was derived from the frozen text. The proof page says that it uses no claim
  of the corpus and proves every step again. It names one other claim, L13503,
  only as the origin of its method.
- Published results consumed: **one**, the finite-place rational Subspace
  theorem, as published. `subject/premises/subspace_theorem.md` holds the
  library's statement of it, with its conventions and scope, and the
  library's read status: the statement was compared with the page image of
  the paper it is taken from, and the proof was not verified. The theorem's
  own proof is outside your subject, and the claim is a theorem conditional
  on it as published. What is in your subject is whether the proof applies
  it exactly as that file states it.
- A finite computation consumed: **one**, the certificate of section 4 of
  the proof page. It is inside your subject. The frozen program computes it;
  check it by a program of your own that does not copy the frozen one.
- If you find that the proof rests on anything else outside itself, that is
  a defect of this assignment: disclose it in your report.

## 3. The exact subject

Frozen on 2026-11-30 at 02:41:32Z, the time at which the text reached the
repository's main branch. By the repository's convention a subject is named
by its paths and the UTC time of the freeze, and this file carries no
revision identifier; the message that hands you this assignment names the
checkout that stands at the frozen text and gives its revision.
Repository-relative paths:

- `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/_index.md`:
  its `statement:` field and its Statement section only;
- `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/_proof.md`;
- `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/_index.md`;
- `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py`.

Read the frozen extraction of these, built for you, in the folder `subject/`
beside this file:

- `subject/statement.md`
- `subject/_proof.md`
- `subject/evidence/_index.md`
- `subject/evidence/main.py`
- `subject/evidence/harness.py`, the repository's file
  `tools/core/harness.py`, whole. It defines `Checker` and
  `evidence_parser`, which the frozen program imports from the package
  `tools`. It is given so that you can read what a check does when it
  passes or fails; it is not part of the claim.
- `subject/premises/subspace_theorem.md`, cut from the library's page
  `library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem.md`:
  its statement, conventions and scope, word for word, and its read status.
  The rest of that page lists the claims that use the theorem and is left
  out.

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
`wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/`.
You cannot write there. Instead:

- Your final message is the report, complete, in Markdown. Its first line
  is its title, a line that begins with `# `. It is filed unchanged as
  `report.md`.
- If your verdict relies on any computation, put the final code in the
  report, each program in its own fenced block under a line giving its file
  name, with the exact command that reruns it and the output you rely on. It
  is filed unchanged beside the report. Use exact arithmetic where the claim
  needs it.
- Keep temporary work in a scratch folder of your own. Nothing there is
  kept.

## 6. Dependencies at verdict filing

The proof consumes no claim. Part (e) of the report is the check that the
one published theorem and the one finite computation are the only things
outside its own deductions that the frozen proof rests on, and that the
theorem is used as stated. If you find another consumed premise, name it and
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

Attack, among whatever else you find:

- **The statement.** Each of clauses (a), (b) and (c) on its own. Whether
  the `statement:` field and the Statement section say the same thing: the
  definitions of path, band system, bad step and the clock k, the exponents
  `d_5` and `d_8`, and the quantifiers (rho, eps and `Y_0` may depend on R
  and eta and on nothing else; delta and `X_0` on R, sigma and c).
- **Section 2.** The identity of Lemma 2.1 with three labels, on bad edges
  and when an advance is `-1`; inequality (2.1) and the factor 4 in (2.2);
  the least residue of Lemma 2.2 and `8Y < 3^k`; the budget of Lemma 2.3.
- **Section 3.** Lemma 3.1 at its edges. The cuts: that they are distinct,
  how many cells they make, and that a record is constant on a cell taken
  with its left end. Lemma 3.2: the choice of the phase when the arc holds
  a cut, whether the threshold `Z_m` depends on m alone, and the two
  consequences drawn after the lemma.
- **Section 4.** Lemma 4.1: the recurrence, the equivalence between the
  congruence and integer carries, and the bound on the carries. **The
  certificate:** recompute `E_3` yourself, on every cell and for both
  widths, by a method that is not the frozen program's, and compare; say
  whether the quantity computed is the one the proof uses, modulo `3^120`
  and not as an equality of integers. Lemma 4.2. The two-site example.
- **Section 5.** The definition of a record, and the count of Lemma 5.1
  (ii), term by term.
- **Section 6.** The application of the published theorem in Lemma 6.1,
  hypothesis by hypothesis against `subject/premises/subspace_theorem.md`:
  the set of places, the independence of each pair of forms, the absolute
  values, the norm, vectors that are not primitive, what a proper subspace
  is in the plane, and whether the threshold is uniform in P, D, M and w.
- **Section 7.** The pieces, their disjointness and the number of positions
  outside them. Display (7.1). Lemma 7.1: inequality (7.2), the sentence
  that it holds for every string, and each of the three comparisons with
  its exponents.
- **Section 8.** The passage from equal bin sums to (8.1). The cut into
  units, the residue class fixed from the right, the use of Lemma 4.2 and of
  the certificate on each sub-block, and the count of the other positions.
- **Section 9.** Lemma 9.1. Lemma 9.2: the 13 target bins, the factor 39,
  the tolls outside the inner pieces, and whether every endpoint is counted
  at least once. The proof of clause (a): the order of the choices, the
  limits, and each numerical inequality.
- **Clause (b).** The potential and its three cases; the bounds on the
  rises, the variation and the bad edges; the windows, the count of the
  windows that are not good, and why a good window is admissible; the final
  inequality and the choice of delta.
- **Clause (c).** That a cycle supplies admissible paths, the four powers
  of 2, and both numerical conclusions.
- **Section 12.** Every remark on its own.
- **The evidence.** Whether each check tests what it says and could fail,
  and whether a finite check is anywhere presented as more than it is.

Try to break clause (a) in a model you can compute: count endpoints
exhaustively at small Y, look for a family of paths that the records do not
cover, and test the step from equal bin sums to equal numerators at finite
sizes. Say exactly which step of the proof fails if the claim fails there,
and say what a finite failure does and does not show for a statement that
holds only for large Y.
