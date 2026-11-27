---
name: theory/g1_tower/L3355_geometric_source_windows
desc: "The full source has exact geometric contact windows, actual-bank precision, and matched-future pair identities with a finite exhaustive audit."
tags: []
sources: []
id: L3355
statement: |
  Let a be odd, eta=+1 or -1, q0=2/a, W=(Y+f)/(1-aq/2),
  and n<N. For deg P<=n and C=[Pf]_(<=n), Pf-C=O(q^N)
  if and only if [PW]_k=(a/2)^(k-n)[PW]_n for n<=k<N.
  For w=a^n(P(q0),C(q0)), Yw_1+w_2=2^n[PW]_n.
  The zero-value subspace is exactly the kernel of all current rows
  sum_(m=0..n)c_m W_(m+j)=0, 0<=j<N-n, P_l=c_(n-l).
  On the full source of one integer shortcut orbit, including f_0,
  contact polynomials over Z_(2) give at least N+J_(N-n-1) dyadic
  bits at their original chart bank; odd division preserves these bits.
  Integer states sharing p future parity symbols are congruent modulo 2^p;
  if their next symbols differ, their difference has exact valuation p.
  Distinct integer states therefore have absolute difference at least
  2^p. For an occurring word u of length l, o odd symbols and carry C_u,
  (2^l-a^o)x_t-eta C_u=2^l(x_t-x_(t+l)). A periodic match of finite
  maximal length p>=l has pair common-future length p-l.
  This comparison does not classify all bounded-support auxiliaries.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:15:33Z
---

# theory/g1_tower/L3355_geometric_source_windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3355_geometric_source_windows/_proof|_proof]]: The coefficient recurrence proves the geometric window, and actual source divisibility supplies its full precision.

[[theory/g1_tower/L3355_geometric_source_windows/evidence/_index|evidence/]]: Exact window and periodic identities plus all resolved nonzero pairs in five finite formal words.

***

Author-recorded, tier 0. No independent verification or whole-pillar proof is asserted.

The [proof](_proof.md) supplies the missing source valuation in the window argument and states the exact scope of the periodic comparison.
The [evidence](evidence/_index.md) retains the complete finite pair audit and actual-orbit controls.

## Roadmap

[[theory/g1_tower/L3353_rectangular_odd_filters/_index|Rectangular contact provides the coefficient-space setting and complete odd normalization]].
The present identities are proved directly for the full source. They are not identities for the nonlinear three-phase moment family or the normalized affine-tail family.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/_index|The current-row sketch identifies the cofinal arithmetic estimate still needed for L527]].
