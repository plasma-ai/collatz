---
name: research/wall/foundations/no_affine_linearization_l66/leads/mori_reducing_subspaces
desc: |
  Open lead: Mori's two partial isometries retain the +1 as the
  range shift e_n -> e_{3n+1}, and irreducibility is equivalent to
  Collatz for the two-operator and Cuntz formulations. This supplies
  a concrete noncommutative home but no independent rigidity
  theorem; range-sensitive pointwise leverage is the bridge.
tags: []
sources:
  - https://arxiv.org/abs/2411.08084
  - https://doi.org/10.1007/s43036-025-00425-1
research_state: candidate
review_status: unreviewed
created: 2026-07-26T09:23:52Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/foundations/no_affine_linearization_l66/leads/mori_reducing_subspaces

[[research/wall/foundations/no_affine_linearization_l66/leads/_index|..]]

***

**Status: open.**

Mori (sources above) works on l^2(N) with two partial isometries
separating the odd map from the even map: T1 e_n = e_{3n+1} for odd
n (zero on evens), T2 e_n = e_{n/2} for even n (zero on odds).
Absence of a nontrivial reducing subspace is equivalent to the
Collatz conjecture for the two-operator formulation (Thm 4.2.7) and
for the Cuntz-algebra formulation (Thm 4.3.10), and sufficient for
the single-operator one (Cor 4.1.3). The paper is carded at
[[../library/mori_2025_collatz_operators/_index|Mori (2025)]], read in
arXiv v2 (journal numbering unverified), with
[[../library/mori_2025_collatz_operators/corollary_4_1_3|Corollary 4.1.3]],
[[../library/mori_2025_collatz_operators/lemma_4_2_2|Lemma 4.2.2]],
[[../library/mori_2025_collatz_operators/theorem_4_2_7|Theorem 4.2.7]] and
[[../library/mori_2025_collatz_operators/theorem_4_3_10|Theorem 4.3.10]]
transcribed; the Cuntz formulation acts on the basis indexed by
N_1 ∪ N_2 through the first-return map, not on the T1, T2 above. The
explicit range shift e_n -> e_{3n+1} is the sign-site: the +1 survives
as literal range position, so this is a concrete object outside
[[theory/wall/foundations/L66_no_affine_linearization/_index|L66's
abelian-annihilation theorem]] -- and a "sign no-go" for this home
does not stand as a theorem: what is on record is the weaker risk
that generic Cuntz/K-theoretic invariants forget range position.
The sibling
[[research/wall/foundations/no_affine_linearization_l66/leads/covariance_flip_no_go/_index|covariance-flip
lead]] records a functorial-layer sweep which, if its own
Kirchberg-Phillips hypotheses are verified at corpus grade, would
strengthen this risk to a categorical fence. That sweep remains
author-recorded under the verification condition on its card; until
it lands, the weaker range-position risk and this card's refusal of
a sign no-go theorem both remain in force.

**Reformulation grade: equivalent, with an open leverage bridge.**
The irreducibility condition is the conjecture in operator language;
the equivalence is published and supplies no mechanism by itself. To
wake
[[research/wall/foundations/no_affine_linearization_l66/doors/nonabelian_home/_index|the
nonabelian-home door]], one must prove irreducibility from an
independent rigidity mechanism whose conclusion is pointwise on the
integer basis or a countable trace -- the door's own wake condition.
Naive Cuntz K-theory pairings are already risked by K_*(O_2) = 0,
the risk recorded on
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_cycles/_index|L526's
unexplored-leads door]] beside its index-theorem proposal; any first
probe must retain range position and distinguish the cycling 3n - 1
control.

**Upgrade condition.** Exhibit a stable range-sensitive defect or
rigidity quantity on finite truncations (sparse, N = 2^10 .. 2^16,
exact kernel/cokernel ranks where integral), verify its sign
separation on the known 3n - 1 cycles, and prove a non-tautological
implication to reducing-subspace irreducibility. A quantity
factoring only through K_*(O_2) is rejected before compute.
