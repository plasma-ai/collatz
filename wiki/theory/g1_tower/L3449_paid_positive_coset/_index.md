---
name: theory/g1_tower/L3449_paid_positive_coset
desc: A finite positive coefficient cone and paid dilation of an actual integral Padé coset give an original-bank norm bound.
tags: []
sources: []
id: L3449
statement: |
  Let Phi=sum c_n X^n have nonnegative integer coefficients with c_0>0,
  x=2/3, L>D, and let integral P,Q of degree at most D satisfy
  Q Phi-P=O(X^L). Write h=q_0>0, tau=sum_(j=1..D)|q_j|x^j and
  F_D=sum_(n=0..D)c_n x^n. If tau<h, then
  (h-tau)F_D<=P(x)<=(h+tau)F_D and h-tau<=Q(x)<=h+tau.
  For the exact reset source and original prefix (S,T,E,d) defined in
  the proof, a compatible positive integer M satisfies
  log2 M>=e-D log2 3-log2(h+tau)-log2 U, where
  U=F_D+3^d(E+3^S)/2^T and e is a proved dyadic error precision.
  In an actual integral Q coset with q_0=h_0>0, let a be the l1 norm
  of the nonconstant weighted perpendicular representative and let
  R=(1/2)sum_i ||b_i^*||_1 for a Gram-Schmidt basis of the homogeneous
  weighted lattice. If a<h_0, then k=floor(R/(h_0-a))+1 gives an
  integral representative with q_0=k h_0 and tau<=ka+R<k h_0.
  With a proved precision e for the resulting pair,
  log2 M>=e-D log2 3-log2(2h_0)
  -log2(1+R/(h_0-a))-log2 U. No cofinal bound for a or R is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L3444]
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3449_paid_positive_coset

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3449_paid_positive_coset/_proof|_proof]]: Finite convolution proves positivity, and nearest-plane rounding pays the constant dilation and every original-prefix cost.

[[theory/g1_tower/L3449_paid_positive_coset/evidence/_index|evidence/]]: Exact positive-cone, compatibility, sign and Gaussian counterexample replays.

***

**Standing.** Author-recorded proof, tier 0. Exact finite witnesses test the
construction; no independent review or asymptotic covering estimate is claimed.

**Dependency role.** [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444
supplies the exact parameter series at one original reset bank]]. The finite
convolution inequality and dilation argument are proved in
[_proof.md](_proof.md). Neither requires real convergence of the infinite series.

The constant coefficient is allowed to grow, and its entire cost appears in the
norm inequality. A useful covering radius need not tend to zero. The bound is
conditional on an actual integral coset and its actual Gram-Schmidt lengths,
not on their product or on a rational spanning family.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3449_paid_positive_coset/evidence/main.py`.
The evidence page states the nine finite windows and the failed generic
shortcuts it also checks.

## Roadmap

The finite-cone consumer and the conditional dilation theorem are closed at
author standing. The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/positive_cosets|positive-coset argument]] needs a cofinal paid radius bound and a selector for arbitrary
actual H1 tapes. The rational-bank control prevents replacing the exact toll
coefficients by their support and valuations.
