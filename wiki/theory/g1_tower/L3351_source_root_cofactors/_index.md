---
name: theory/g1_tower/L3351_source_root_cofactors
desc: Exact current-value cofactors, paid root transport and neighboring Hankel pencils for the full odd-index source, with signed-energy counterexamples.
tags: []
sources: []
id: L3351
statement: |
  Let a be odd, q0=2/a, f an integral source, h_n its shifted
  n-by-n Hankel determinant, and W(q)=(Y+f(q))/(1-aq/2).
  At h_n!=0, set M=(W_(k-l))_(n<=k<2n,0<=l<=n),
  K_l=(-1)^l det(M with column l deleted), and
  epsilon=(-1)^(n(n+1)/2). Then
  a^n sum_l K_l q0^l=epsilon 2^n h_n, and
  p(q)=sum_l K_l q^l/(epsilon 2^n h_n) is the unique source
  Pade lift of the image (1,-Y). At an actual integer bank W_m
  and K_l are integral. With t=gcd_l K_l and e=epsilon 2^n h_n/t,
  the exact common denominator of p is |e| and the root multiplier
  in the complete odd image saturation is 2^v2(e).
  For omega_l=2^l a^(n-l) and N=M diag(omega_l^-1),
  E_n(p)^2=(2a)^(n(n+1)) det(N N^t)/(4^n h_n^2).
  The pencil H_n(Y)=det(W_(i+j))=A_n Y+B_n obeys
  A_(n+1)B_n-A_n B_(n+1)=h_n^2. Its first-column cofactor
  polynomial is exactly the higher-contact full-source approximant
  at cut n-1 whenever h_(n-1)!=0. These identities supply no
  cofinal primitive-size estimate. Signed transport has neither a
  fixed cross-term sign nor monotone primitive-root energy; seed 27
  supplies exact counterexamples, including cuts 2 to 5 and 8 to 9.
status: proved
tier: 0
depends_on: [L3163, L3348, L3350]
created: 2026-10-27T08:10:00Z
updated: 2026-10-27T08:27:20Z
---

# theory/g1_tower/L3351_source_root_cofactors

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3351_source_root_cofactors/_proof|_proof]]: Cofactor normalization and signed transport retain the original bank; neighboring current-value pencils return to a source approximant.

[[theory/g1_tower/L3351_source_root_cofactors/evidence/_index|evidence/]]: Recomputed root cofactors, Gram determinants, source pencils, normal-cut transport and exact signed-energy witnesses on the two control maps.

***

Author-recorded, tier 0. The formulas are exact for the full odd-index
source. They do not identify the original nonlinear three-phase moments
with the normalized affine-tail family, and they prove no H1 upper supplier.

**Area frame.** [[theory/g1_tower/_index|The g1 chapter frames the bank-sensitive arithmetic needed beyond source rank and determinant identities]].

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/root_pinning|The root-pinning sketch retains the signed-size gap and the proposed fixed-bank repair]].

## Roadmap

The [proof](_proof.md) derives the root cofactors, complete denominator,
positive Gram formula, signed normal-cut update and neighboring pencil
identity. Its small actual-bank witnesses rule out the stated unsigned
and positivity shortcuts. The [evidence driver](evidence/main.py)
recomputes all determinants and witnesses over the rationals.

[[theory/g1_tower/L3348_primitive_character_quotient/_index|L3348 supplies normal-cut rank and the unique lift]].
[[theory/g1_tower/L3350_root_pinned_quotient/_index|L3350 fixes the source precision, root multiplier and metric conventions]].
[[theory/g1_tower/L3163_three_phase_cofactor_content/_index|L3163 supplies the general affine-Hankel neighbor identity]],
used on a new sequence with its scaling shown explicitly.
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 remains the whole-target arithmetic application]].
