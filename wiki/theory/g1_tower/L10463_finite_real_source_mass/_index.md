---
name: theory/g1_tower/L10463_finite_real_source_mass
title: Finite real mass of a divergent ordinary source series
desc: The finite-prefix reciprocal bound makes the complete literal source series absolutely convergent and bounds every suffix by its actual minimum state.
id: L10463
statement: |
  Let x_t be a divergent positive integer orbit of the shortcut 3x+1 map,
  C=x_0+1, rho=2/3, and F_t(z)=sum over even inputs before t of
  2^(E_j) z^(O_j), with E_j and O_j the preceding even and odd counts.
  Put K=8/(1-2^(-1/40)). Then V_t=C+F_t(rho) increases to a finite
  V_infinity<=C exp(K). For H_t=min_(u>=t) x_u,
  1<=V_infinity/V_t<=exp(K H_t^(-1/40)). Thus the full literal series
  F=sum c_l z^l has S_infinity=F_R(rho)<infinity, and every fixed power
  F^j has summable rho-weighted coefficients. An even block ending at
  odd input x' with depth d=v2(x'+1) contributes at most V_infinity 2^(-d).
status: proved
tier: 0
depends_on: [L6000, L10454]
created: 2026-10-29T07:20:00Z
updated: 2026-10-29T07:46:42Z
---

# Finite real mass of a divergent ordinary source series

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10463_finite_real_source_mass/_proof|_proof]]: A uniform reciprocal bound controls the increasing exact source product, including every even letter and every suffix.

***

The [proof](_proof.md) is author-recorded. No independent review or Lean
construction is asserted. This is a corollary of retained reciprocal
summability, not a new reciprocal-summability theorem.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the uniform bound on each distinct finite suffix]];
[[theory/g1_tower/L10454_distinct_source_polynomial_bound/_index|L10454 supplies the exact complete source product]].
The infinite limit uses positivity and one unchanged ordinary trajectory.

**Application.**
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_source_lifts|The signed affine construction]]
uses the finite real mass to replace its growing source-error envelope by
a fixed constant. It still owes an integral selected-price bound at the
same cofinal normal orders. This theorem does not supply that bound or
settle L527.

**Verification.** Read the proof for the universal conclusion. L6000's
own evidence checks its compression ingredients; the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/signed/_index|signed-source evidence]]
checks finite identities and controls, not convergence of an infinite orbit.

## Roadmap

The finite real-mass consequence is proved at tier 0. The cofinal
arithmetic selection problem remains open in the consuming construction.
