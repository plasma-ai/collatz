---
name: theory/g0_cycles/L890_dyadic_carry_address_covariance
desc: |
  In a balanced carry product, the remainder modulo the right dilation
  identifies the left word. The quotient's L2 gain is exactly the
  remainder-quotient covariance energy after explicit normalization.
  Retaining marginal supports does not retain the closing phase.
tags: []
sources: []
id: L890
statement: |
  Let A=a+b with a,b>=1, 0<=j<=a, 0<=K-j<=b, and let u,v be
  independent uniform binary words of lengths a,b and weights j,K-j.
  Use S(w)=sum_(i:b_i=1) 2^i*3^(sum_(h>i)b_h), alpha=3^(K-j),
  W=2^a, Nu=binom(a,j), Nv=binom(b,K-j). Define
  R=alpha*S(u) mod W in {0,...,W-1} and
  Z=floor(alpha*S(u)/W)+S(v), so S(uv)=W*Z+R.
  R identifies u. Given R=r, law(Z) is a translate of the uniform
  b-bit, weight-(K-j) carry law. Let J(r,z)=P(R=r,Z=z),
  m(z)=sum_r J(r,z), and J0(r,z)=m(z)/Nu for r in supp(R), zero
  otherwise. In counting L2 norm,
  ||J-J0||_2^2=(1-Nv*||m||_2^2)/(Nu*Nv).
  In particular marginal L2 smoothing does not imply small relative
  remainder-quotient covariance. More generally, for 0<=t<=a, the
  remainder alpha*S(u) mod 2^t identifies the first t bits of u;
  conditional on a valid remainder with prefix weight i, its suffix
  is uniform among length-(a-t), weight-(j-i) words.
status: proved
tier: 0
depends_on: []
created: 2026-10-20T23:19:32Z
updated: 2026-10-20T23:19:32Z
---

# theory/g0_cycles/L890_dyadic_carry_address_covariance

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L890_dyadic_carry_address_covariance/_proof|_proof]]: Prefix reconstruction modulo powers of two and a direct orthogonal
decomposition of the joint remainder-quotient table prove the exact
covariance formula, including all singleton cases.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0, in
[the proof](_proof.md). No independent review or formalization is claimed.
The laws are before closure. A singleton fiber is included by the same
formulas.

**Role.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/phase_interface|literal
address interface]] uses this proposition to distinguish a coarse
marginal estimate from an estimate that preserves the signed closing
phase. For odd global `D`, the closing mask is exactly
`1_(D divides W*z+r)`; it is not a function of `z` alone.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/supplier_tests|deep-strip
witness]] shows that replacing `J` by `J0` can introduce a zero residue
even when the actual cell has none. The identity does not preclude a
useful signed correlation bound for the true `J`; it identifies the
correlation that such a bound must handle.

**Evidence.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/_index|exact
finite driver]] checks prefix reconstruction and the covariance identity
from joint tables, and retains the incompatible-address witness.

## Roadmap

The stated identity and conditioning result are proved at author
standing. Bounding their contraction against the literal closing mask
is a separate open obligation of the research sketch.
