---
name: mazur_2026_positive_lower_density_predecessors
title: 'Mazur (2026): positive lower density of Collatz predecessors'
desc: |
  Manuscript version 1.0 claims that for every positive target a not divisible
  by 3 the ordinary-map predecessors of a have positive lower natural density,
  with constants depending on a and not effective, and a Lean development.
  Statements checked; proof not verified here.
tags: []
sources:
- Lech Mazur, Positive Lower Density of Collatz Predecessors, manuscript
  version 1.0, September 6, 2026, ProofAtlas, 8 pages.
license: reserved
created: 2026-10-13T12:01:07Z
updated: 2026-10-13T12:28:40Z
---

# Mazur (2026): positive lower density of Collatz predecessors

[[_index|..]]

[[mazur_2026_positive_lower_density_predecessors/corollary_1_2|corollary_1_2]]: Either every positive integer reaches 1 under the ordinary map, or the starts
that do not reach 1 have positive lower natural density; so convergence to 1
on a set of upper natural density one would imply the conjecture.

[[mazur_2026_positive_lower_density_predecessors/formalization|formalization]]: The three public Lean statements and their definitions, read from the source
supplement, and the publisher's reported checks; the corpus has not built,
replayed or adapted the development.

[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|theorem_1_1]]: For each positive a with 3 not dividing a there are c_a > 0 and X_a such that
at least c_a X positive starts below every integer X >= X_a reach a under the
ordinary map. The constants depend on a and are not effective.

***

Lech Mazur, *Positive Lower Density of Collatz Predecessors*, manuscript
version 1.0, September 6, 2026, 8 pages. The canonical inspected text is the
[version 1.0 PDF](https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf),
read 2026-10-13; its first page prints "Date: September 6, 2026; version
1.0". No notice is printed; the publisher's
[formalization page](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)
states that the paper has hosting permission from the rightsholder and no
general open-content license (read 2026-10-13), so every other right is
reserved; the Apache-2.0 term there covers the new Lean code and
verification tools only, which this card does not hold. The paper is a
companion to the same author's
[[mazur_2026_positive_density_log_time/_index|positive-density
logarithmic-time paper]]: it reuses that paper's weighted inverse-path
estimates before the seed is specialized to one reaching 1, and adds the
arguments that carry them to an arbitrary target. It is a different paper
from the [[mazur_2026_natural_density_log_time/_index|natural-density
almost-bounded paper]].

**Read status: claims checked.** The extracted statements of Theorem 1.1 and
Corollary 1.2, the map comparison (1.3), the statement of Proposition 3.1
(the input inherited from the preceding paper), Lemmas 2.1–2.3 and 4.1–4.2,
Remark 4.3 and the counting and density conventions were read against the
primary text (pages 1–6). The proof discussion below is a digest of the
author's argument, not an independent proof verification; Appendix A, which
derives Proposition 3.1 from the preceding paper, was not checked. The
[[mazur_2026_positive_lower_density_predecessors/formalization|formalization
record]] describes the public Lean statements and the publisher's reported
checks; the corpus has not built them.

No file of this source is held: no license on record permits its
redistribution, and the card cites the edition it names above.

## Result and limits

[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Theorem 1.1]]
gives, for each positive target a with 3 ∤ a, a linear lower count of the
positive starts whose ordinary orbit reaches a: a positive lower natural
density, with the constant and the cutoff depending on a. The target may be
even, need not be known to reach 1, and may lie on a cycle. The restriction
3 ∤ a is necessary, since the predecessors of a multiple of 3 are its
doublings. The theorem asserts no density limit and no constant uniform in
the target, and Remark 4.3 notes that the argument gives no effective recipe
for the constants. It gives no time bound for a general target.

[[mazur_2026_positive_lower_density_predecessors/corollary_1_2|Corollary 1.2]]
follows because failing to reach 1 is invariant in both directions along an
orbit: either every positive integer reaches 1, or the starts that do not
reach 1 have positive lower natural density; and convergence to 1 on a set of
upper natural density one would imply the conjecture. The second assertion is a
criterion whose premise is not proved, and neither assertion settles the
problem.

The theorem raises the general-target count of
[[krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Krasikov–Lagarias
Theorem 6.1]], x^0.84 for the shortcut map T, from a sublinear power to a
linear count, with a threshold that is also ineffective. By the paper's display
(1.3), P(2a) ⊆ P_T(a) ⊆ P(a), it also gives positive lower density for
T-predecessors, applied to 2a. It does not contradict the preceding paper's
card, whose theorem gives no positive-density conclusion for another target:
this paper says that theorem alone does not imply its own (page 2). It also
says that it does not establish Wirsching's stronger uniform bound of the
form c/a for noncyclic targets.

## Proof architecture

1. Lemma 2.3 writes down, for a target a with 3 ∤ a, odd predecessors
   R_k = (2^(2k+e) a - 1)/3, with e = 2 when a ≡ 1 and e = 1 when a ≡ 2
   (mod 3). They meet every residue class modulo 3^q, and by Lemma 2.1 all
   large ones have no positive return under the Syracuse map. One of them, in
   the class that Proposition 3.1 prescribes, is the seed R.
2. Proposition 3.1 is the preceding paper's weighted inverse-path estimate,
   stopped before convergence to 1 or a count of distinct sources is used: a
   residue-weighted mass at least 2/3 of exact valuation words ending at R,
   with sources in [X, 32X), for every X above a height H(R, m).
3. Lemma 4.1 turns the no-return property into distinct sources, since two
   words with one source would give two hitting times of R. Lemma 4.2 counts
   residue classes, and the mixing bound with m = 132 R C* + 1 removes the
   auxiliary residue weight, leaving selected path weights of total at least
   3/(8 3^m).
4. Counting the distinct sources below Y = 32X gives the constant
   3/(256 R 3^m) and the cutoff 32(H + 1). Section 5 deduces Corollary 1.2
   from the invariance and from the orbit value 3u + 1, not divisible by 3,
   that every positive orbit reaches.

Remark 4.3 traces the ineffectivity to the seed: the bound on R comes from
Lemma 2.1, which depends on whether a fixed endpoint is periodic, so
displays (4.3) and (4.6) give no effective recipe from the target to the
constants.
