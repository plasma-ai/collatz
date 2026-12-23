---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit
desc: |
  Source interface for the conditional coset argument: Corvaja–Zannier
  Theorem 1 at the place above 2, its four height hypotheses, the
  inspected proof chain, the common-scale counterexample to its
  general near-unit formulation, and the exact-unit repair obligation.
tags: []
sources: []
created: 2026-10-20T01:15:00Z
updated: 2026-12-22T21:21:26Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit

This audit concerns the [submitted coset argument](../../../../../theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/assets/verification_2026_10_20/reviewed/assets/proof.md)
in the [[theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/verify/_index|adverse
review of L765]]. The [[theory/g1_tower/L765_perron_schedule_seed_transcendence/_proof|direct
proof in Section 7]] uses the finite-place Subspace Theorem and
avoids the coset conclusion.

The submitted argument invokes Theorem 1 of Corvaja and Zannier, *S-unit points on analytic
hypersurfaces*, Ann. Sci. ENS (4) 38 (2005), 76–92,
DOI [10.1016/j.ansens.2004.09.003](https://doi.org/10.1016/j.ansens.2004.09.003).
The [[../library/corvaja_zannier_2005_ens/_index|library card identifies
the exact journal version and its claims-checked standing]]. The theorem
is on printed page 78, with notation on page 77. The page-78 mention of
2-adic values elsewhere in the text is not the theorem's justification:
the theorem itself allows the arbitrary fixed place of the notation.

## Input and output of the coset argument

Let K be a number field, nu a fixed place, and S a finite set of places
containing the archimedean places. Let f be an algebraic-coefficient power
series convergent near zero in C_nu^n, and beta_k in (K^*)^n tend to
zero there, with f(beta_k) in K. The table gives the four source
conditions and the checks in the submitted Section 7.

| Source condition | Check on beta_k=T^k alpha |
| --- | --- |
| For each coordinate, h_S(beta)+h_S(beta^{-1})=o(h(beta)) | The coordinates are exact S-units and their heights tend to infinity. |
| Sum of coordinate heights is O(-log max local coordinate norm) | Both scales have order rho^k, by positive Perron projections of the exponent columns. |
| h_S(f(beta_k))=o(h(beta_k)) | The additive functional equations give S-integer values; the projective point height tends to infinity. |
| h(f(beta_k))=O(h(beta_k)) | The finite additive sum has height O(rho^k); the ratio of coordinates 2 and 1 gives projective height bounded below by a positive multiple of rho^k. |

Here h(beta_k) in the last two rows is the projective height of the n
coordinates, not the sum of their heights and not automatically the
height obtained by adjoining 1. This distinction is resolved explicitly
in the proof. The normalized absolute value above 2 differs from the
usual 2-adic absolute value by a fixed positive power; all comparisons
survive that normalization.

The proposed output is a finite cover by cosets of connected algebraic subgroups
of G_m^n, with f polynomial on each coset, in the formal as well as the
local analytic sense. L765 proves directly that every proper coset meets
its orbit only finitely. The remaining coset is the whole torus, where
polynomiality contradicts the support proof.

## Proof reading and dependency limits

**Failed general inference.** The
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_refutation|common-scale
family]] contradicts the printed general near-unit formulations of
Lemma 3, Theorem 1 and the first conclusion of Proposition 3.
The construction is not an exact-unit family for fixed S and does not
refute the specialization used in the submitted argument.
The source reading below describes the proposed chain; it does not
validate its failed general inference or supply an exact-unit repair.

For further composition, the exact-unit, integer-value coset conclusion
is retained as the explicit premise (CZ-unit) in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_matrix_transcendence|the
conditional primitive-matrix argument]]. This premise remains open.
[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_proof|L821's
finite-unit proof]] instead uses the exact-unit specialization of
Corvaja–Zannier (2002), Theorem 4. It does not consume (CZ-unit),
Theorem 1 of the 2005 paper, or its Lemma 3. The
recurrence, literal-seed and word-membership arguments are separate
from that arithmetic input. Source reconciliation must determine
whether the needed exact-unit argument survives, rather than infer
either failure or success from a challenge to the broader lemma.

Theorem 1 and its notation were checked against the journal page image.
The proof in Section 3, printed pages 86–91, was read together with its
restriction conventions in Section 2, pages 80–83. This is author source
inspection, not independent verification of either the paper or L765.
The additional reading does not silently promote the library card.

The relevant proof chain is concrete:

- Proposition 1 and Lemma 1 describe torus parametrizations and the finite
  classes of monomials with equal restrictions; they make power-series
  restriction meaningful. Their real convex-cone argument concerns the
  exponent lattice, not the choice of completion for analytic values.
- Lemma 2 on page 86 is an imported consequence of the Subspace Theorem,
  identified there as Theorem 4 of Corvaja–Zannier (2002), *Some new
  applications of the Subspace Theorem*, Compositio Math. 131, 319–340.
  It is explicitly stated for the chosen place nu in S. This external
  arithmetic theorem is used as a published input, not re-proved here.
- Lemma 3, pages 86–87, is the S-unit-equation input. Its proof reduces
  to Evertse's theorem as stated in Nishioka, *Algebraic independence by
  Mahler's method and S-unit equations*, Compositio Math. 92 (1994),
  87–110, page 91. That underlying theorem
  has not been independently re-derived in this argument.
- The proof of Theorem 1 truncates f, bounds the tail in equation (3.1),
  and uses Lemma 2 to obtain one of finitely many polynomial agreements
  along subsequences. At a nonarchimedean place the ultrametric bound
  implies the displayed ordinary sum bound, so this step is already
  valid in the source's stated arbitrary-place setting.
- Proposition 3, pages 88–91, supplies the finite coset cover for the
  resulting zero series. Its proof uses the same truncation argument,
  Lemmas 2 and 3, and restriction to proper cosets until dimension
  decreases. Its final uniformity assertion invokes Theorem 2, but
  uniformity of the possible tori is not part of the conclusion used here.

There is no substitution of a generic p-adic maximum principle for a
source lemma. The theorem already has the required local field, and the
arithmetic height conditions are checked rather than inferred from
geometric contraction alone.

The page-88 proof includes a reciprocal mismatch in the exponent of one
height comparison following its constant C_6. The needed comparison uses
1/C_6 instead of C_6, which still gives a positive constant. In this
application the near-S-unit check for every nonconstant monomial is
stronger: its outside-S height is identically zero, and its ordinary
height grows. No numerical value of that printed constant is used.

## Relation to the Mahler source chain

Theorem 3 of this paper is the algebraic-coefficient zero-set theorem
used by AF 2018. It also depends on Proposition 3, as its proof on page
91 says. An analytic gauge avoids AF's separate ramified-gauge use of
Proposition 3; it does not remove Proposition 3 from the dependency chain
of Corvaja–Zannier Theorem 3.

L765's tier-0 proof uses the growing gaps between valuations in its
two series to rule out exceptional subspaces directly. Linear
independence of their values with 1 suffices for seed transcendence.
It leaves algebraic independence, unrestricted nonvanishing for
C_2-coefficient series and the full AF lifting theorem outside its scope.
