---
name: theory/g1_tower/L3344_short_carry_weight_image
desc: |
  A bivariate pigeonhole construction gives one short nonzero affine image; its value at the compatible integer bank can still be zero.
tags: []
sources: []
id: L3344
statement: |
  Let f_x(q)=eta sum_(j=0..J) x^j q^(s_j), eta in {1,-1},
  with integers 0<=s_0<=...<=s_J<N. Fix integers n<N, D>=0,
  a>=3 odd, kappa>=1, and B>=1. Put v=(n+1)(D+1) and
  m=(N-n-1)(D+J+1). If v>m and B^(v-m)>=(J+2)^m,
  there are P!=0 and B_0 in Z[q], with deg P,deg B_0<=n,
  Pf_2-B_0=0 mod q^N, and (P(2/a),B_0(2/a))!=(0,0),
  such that ||P||_1+||B_0||_1<=v B 2^(D+J+1).
  B_0 may be zero. Clearing at the actual degrees gives a nonzero
  affine integer polynomial F(M) proportional to
  kappa M P(2/a)+B_0(2/a), with ||F||_1<=W, where
  W=kappa a^n v B 2^(D+J+1).
  If kappa M+f_2(2/a)=0 mod 2^N for a positive integer M,
  then either F(M)=0 or M>=2^N/W. Complete primitivization
  preserves this lower bound. For n>=8, N=floor(7n/4),
  D=8(J+1), B=(J+2)^6 satisfy the dimension hypotheses;
  at a=3 and fixed kappa, J=o(n) makes 2^N/W tend to infinity.
  [one nonzero polynomial image, not a nonzero value at the bank;
  no all-H1 exclusion and no second-short-image assertion]
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:30:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3344_short_carry_weight_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3344_short_carry_weight_image/_proof|_proof]]: Counting integer coefficient arrays, then removing two common specialization factors, bounds one nonzero affine image while retaining the exact-root alternative.

[[theory/g1_tower/L3344_short_carry_weight_image/evidence/_index|evidence/]]: Exact dimension-budget checks and actual cyclic root controls for the short-image construction.

***

**Standing.** Author-recorded proof. The [proof](_proof.md) gives the
count, both integral deflations, the full original-bank clearing, and
the complete-content calculation. The [evidence](evidence/_index.md)
checks the explicit parameter choice and actual cyclic root controls.
No independent review is claimed.

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/carry_weight_lift|carry-weight lifting argument]]
uses this to complete the first-vector construction. On a sparse
positive integer orbit, the theorem would eventually force its short
output to have that integer as an exact root. A second independent
short image, or a proof that the selected root is inadmissible, remains
necessary. Nonrationality of the formal source does not remove a root
at the single point q=2/a.

## Roadmap

The stated first short affine image construction is closed at author standing (tier 0; no independent review or Lean formalization). Supplying a second independent short image or proving root inadmissibility at the compatible integer bank in [[research/spine_potential/g1_tower_kill_l527/normalized_tail/carry_weight_lift|the carry-weight lifting argument]] remains open.
