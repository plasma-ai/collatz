---
name: theory/g1_tower/L3447_weighted_parameter_norm
desc: An exact sup-norm criterion retains weighted kernel precision and the full original-bank prefix cost.
tags: []
sources: []
id: L3447
statement: |
  Let Phi=sum c_n X^n be an integral formal power series, 0<=D<L, and let a finite family
  of integral pairs (P,Q), of degree at most D, have evaluation rank two
  at 2/3, coefficient sup norm at most H, and v2(Q(2/3)Phi_2(2/3)-P(2/3))
  at least e. If Phi_2(2/3)=p/q with integers p,q and q nonzero, then
  e<=D log2(3)+log2 H+log2(3(|p|+|q|)). For sigma>=0 rational,
  w_n=floor(sigma n), suppose v2(c_n)>=min(w_n,w_L)-K on the support,
  with K a nonnegative integer, and |c_n|<=2^(w_n+A) for n<L.
  The normalized integer kernel defined in the proof has entries at most
  2^(A+K+1), spans the rational Pade space, maps to an actual integral
  sublattice with common precision at least L+w_L, and sends a normalized
  sup norm H_tilde to a sup norm at most 2^w_D H_tilde.
  For a positive original bank M and tail reset s, the full prefix factor
  is C_s=1+3^d_s(3^S_s+E_s)/2^T_s. Rank two together with
  e_s-D log2(3)-log2 H_s-log2(3C_s) tending to infinity contradicts
  that one fixed M. No cofinal short spanning estimate or window selector
  is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3444]
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:18:18Z
---

# theory/g1_tower/L3447_weighted_parameter_norm

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3447_weighted_parameter_norm/_proof|_proof]]: Dual functionals, an explicit weighted integral sublattice and an exact prefix norm prove the conditional criterion.

[[theory/g1_tower/L3447_weighted_parameter_norm/evidence/_index|evidence/]]: Exact primitive kernels, projected dual certificates, weighted sublattices and complete prefix costs.

***

**Standing.** Author-recorded proof, tier 0. The rank-two implication,
normalization and original-prefix accounting are proved; the needed size
estimate remains open. No independent review has been claimed.

**Dependency role.** [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444 supplies
the exact reset parameter identity at one original bank]].
[[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_index|L3446 supplies cofinal full-space rank for nonrational series]],
as a separate input; it does not align the rank indices with a short family.

The proof also gives the elementary dual-functional inequality
lambda_(r,infinity)>=2^e/||z||_1 for a rank-r integer lattice and an
integer functional z nonzero on its span whose values are divisible by 2^e.
An actual spanning sublattice can be used, with its own precision and height.
Equality with the full primitive kernel is unnecessary and is not presumed.

**Controls and integrality.** The bounded-digit series with dyadic value
-2187 retains a large necessary direction despite a determinant comparable
to the alternating calibration. Every cyclic control retains its bank-one
root. The contradiction uses one fixed positive integer M, not a sequence
of unrelated compatible residues.

**How to verify.** Read [_proof.md](_proof.md) and run from the repository root:
`uv run --no-sync python wiki/theory/g1_tower/L3447_weighted_parameter_norm/evidence/main.py`.
The default evidence reconstructs the finite comparisons in the
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/short_spanning|research argument]]; its quick option identifies
the omitted large-window cases.

## Roadmap

Bound the normalized last minimum or supply a smaller family of independent
short evaluations at appropriate original-bank windows. The positive finite
margins are not an asymptotic bound. A structured sign alternative is proved
in [[theory/g1_tower/L3448_shallow_burst_bank_exclusion/_index|L3448 for one genuine shallow-burst tape]].
