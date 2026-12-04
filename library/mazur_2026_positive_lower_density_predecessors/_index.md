---
name: mazur_2026_positive_lower_density_predecessors
title: 'Mazur (2026): positive lower density of Collatz predecessors'
desc: |
  Manuscript version 1.0 claims that for every positive target a not divisible
  by 3 the ordinary-map predecessors of a have positive lower natural density,
  with constants depending on a and not effective, and a Lean development.
  The frontier map calls its Corollary 1.2 dichotomy a criterion; the
  bad-set and size-floor pages cite the dichotomy for the density of the bad
  set. PDF read; statements and Appendix A checked against the print; proof
  not verified here.
tags: []
sources:
- Lech Mazur, Positive Lower Density of Collatz Predecessors, manuscript
  version 1.0, September 6, 2026, ProofAtlas, 8 pages.
license: reserved
created: 2026-10-13T12:01:07Z
updated: 2026-12-04T02:04:50Z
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

## Source and access

Lech Mazur, *Positive Lower Density of Collatz Predecessors*, manuscript
version 1.0, September 6, 2026, 8 pages, an unrefereed manuscript hosted by
ProofAtlas. The file read is the publisher's version 1.0 PDF, the edition
this card and its result pages cite, fetched from
https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf;
its first page prints "Date: September 6, 2026; version 1.0", and no
download stamp appears on its pages. The file prints no copyright or license
notice. The publisher's
[formalization page](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/),
which links that PDF, states "Hosting authorized by the rightsholder" and
that the paper has "exact hosting permission, not a general open-content
license" (read 2026-10-18), so every other right is reserved; the Apache-2.0
term there covers the new Lean code and its build and verification tools
only, which this card does not hold. The paper is a companion to the same
author's
[[mazur_2026_positive_density_log_time/_index|positive-density
logarithmic-time paper]]: it reuses that paper's weighted inverse-path
estimates before the seed is specialized to one reaching 1, and adds the
arguments that carry them to an arbitrary target. It is a different paper
from the [[mazur_2026_natural_density_log_time/_index|natural-density
almost-bounded paper]].

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

File pages 1–8 carry printed pages 1–8; every page number on this card and
its result pages is both.

**Appendix A (pages 6–8).** The appendix derives Proposition 3.1 from the
preceding paper, citing its version 2.0, and stops before any count of
distinct sources. A.1 takes the reference weights ρ_k = (2/3)3^k μ_k, where
μ_k is the law of the residue recursion Y_0 = 0,
Y_{k+1} = 2^{−E_{k+1}}(3Y_k + 1) mod 3^{k+1} with independent geometric E_i,
and reads (3.4) off them and off that paper's mixing bound (2.3) at
exponent 2 after enlarging the coefficient to a positive integer C_*, which
is at least (2/3)C_2 by the form (2.3) takes in version 2.1 of that paper.
A.2 fixes that paper's enlarged allowances (b = 2^80, seeds at least
B_0 = 16^b, b_{n+1} = b_n + ⌊b_n/100⌋, overshoot caps K_n = 16 + ⌊n/100⌋,
residue levels k_n = ⌊b_n/4⌋), chooses a unit residue y whose pulled-back
weight is at least 255/256 by its (8.7), and charges the later losses 1/16,
1/8 and 1/8, so that the residue-weighted sum is at least
255/256 − 1/16 − 1/8 − 1/8 = 175/256 > 2/3 at every late stage (A.1), as
in its (8.8) but before the seed is required to reach 1. A.3 trims each final
word's overshoot to 0 or 1 by lowering its last inverse valuation by 2j,
which sends a trimmed source x back to Ψ_j(x) with weight 4^{−j} times the
trimmed weight, j <= J = ⌊K_n/2⌋; the endpoint bounds of its Lemma 6.1 and
(5.1) put the trimmed sources in [X, 32X), and this gives (3.6). A.4 takes
H(R, m) from its Lemma 6.2, so that every real X > H is admissible at some
late stage, and gets 3^k <= X from X > 16^{b_n}/(4·3^{b_n}) >= 3^{b_n}
>= 3^{k_n}.

Each estimate the appendix cites was found in version 2.1 of the preceding
paper, the edition its card reads, with the content the appendix gives it:
(2.2)–(2.3), the barrier (3.1), the central restriction of Section 3, the
final-word restriction (5.2), Proposition 3.1 there (stated uniformly in the
odd starting integer), the trimming and the bound X > 16^b/(4·3^b) in the
proof of its Proposition 5.3, its Lemma 6.1 and (5.1), its Lemma 6.2, the
allowances of its Sections 8.2–8.3, and (8.7), (8.8) and the three loss
bounds of its Section 8.3. The arithmetic of (A.1) and of the scale bound
was checked. Version 2.0 was not read, so the appendix's numbering was
compared with version 2.1 only. Not checked: that the proofs behind the
cited estimates nowhere use convergence of the seed, which the appendix says
they do not. Version 2.1 states its construction for any odd seed at least
16^{b_0} (Section 3) and calls the Section 8.3 majorants root-independent,
but the proofs were not re-read for that point.

Prospective consumers:
[[../wiki/research/frontiers|the frontier map, which records the Corollary
1.2 dichotomy as a criterion and no progress on either horn]];
[[../wiki/theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83,
whose record status compares the corollary's linear count with its refereed
x^0.84 import and keeps the import]], and
[[../wiki/research/g2_divergence/b1/asymptotic_size_floor_l83/doors/_index|L83's
doors index]];
[[../wiki/research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|L9's
density-zero door]] and
[[../wiki/research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash/_index|L81's
density-clash door]], for which the corollary makes a zero-density statement
about the bad set as strong as the conjecture;
[[../wiki/research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/literature_transfer/_index|L40's
literature-transfer door]], for which Theorem 1.1's ineffective threshold is
as fatal as the refereed import's;
[[../wiki/research/g2_divergence/c1/odd_children_rotation_l14/leads/wirsching_predecessor_density/_index|L14's
Wirsching predecessor-density lead]], which records that the theorem leaves
Wirsching's uniform c/a bound open;
[[../wiki/research/models_computation/survival_spectral_gap_l492/leads/tao_diagonal_decay_shadow/_index|L492's
Tao diagonal-decay lead]] and
[[../wiki/theory/g2_divergence/_index|the divergence theory index]], which
set the theorem's ineffective linear count beside the certified exponents
they seek;
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]],
which notes that the theorem reuses its construction without the clock;
[[../wiki/research/g2_divergence/growth_ceiling_l984/counting_methods|the page
on counting methods for the growth ceiling, which derives from Theorem 1.1 a conditional zero-one law for the
starts whose orbit has upper odd density one]], and
[[../wiki/theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984, which
restates that law]]; and
[[../wiki/problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|the
claim page on the Collatz conjecture]],
[[../wiki/problems/collatz/collatz_conjecture/_index|the Collatz conjecture
problem]], [[../wiki/problems/collatz/no_divergent_orbit/_index|the
no-divergent-orbit problem]] and
[[../wiki/problems/collatz/no_nontrivial_cycles/_index|the
no-nontrivial-cycles problem]], which record the result as an unrefereed
partial claim. Each page's account of Theorem 1.1 and Corollary 1.2 agrees
with the print; no claim card depends on either.

**Read status: claims checked.** The extracted statements of Theorem 1.1 and
Corollary 1.2, the map comparison (1.3), the statement of Proposition 3.1
(the input inherited from the preceding paper), Lemmas 2.1–2.3 and 4.1–4.2,
Remark 4.3 and the counting and density conventions were read against the
PDF (pages 1–6), and the result and proof digest below was compared
with the same pages. Appendix A (pages 6–8) was read clause by clause and
its citations compared with the preceding paper as recorded above. The proof
discussion below is a digest of the author's argument, not an independent
proof verification, and the derivation in Appendix A is not verified as a
proof. The
[[mazur_2026_positive_lower_density_predecessors/formalization|formalization
record]] describes the public Lean statements and the publisher's reported
checks; the corpus has not built them.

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
