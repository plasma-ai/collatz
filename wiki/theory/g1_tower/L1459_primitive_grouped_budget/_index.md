---
name: theory/g1_tower/L1459_primitive_grouped_budget
desc: |
  Exact raw and primitive budgets for grouped reset sums. Common odd factors
  reverse a proposed merging cost on actual integer chains at every depth.
tags: []
sources: []
id: L1459
statement: |
  For k>=1 actual positive odd-bank g=1 resets
  2^(d_(j+1)+1)m_(j+1)=3^d_j m_j+1 with M=m_0, put
  D=sum_(a<k)d_a, K=sum_(a<k)(d_(a+1)+1),
  alpha_l=sum_(l<a<k)d_a, beta_l=sum_(a<l)(d_(a+1)+1).
  Partition the terms 3^D M and t_l=3^alpha_l*2^beta_l, 0<=l<k,
  into r positive sums y_G. Let out(n)=n/(2^v2(n)*3^v3(n)),
  C=gcd_G y_G, B_raw=min_G v2(y_G)+sum_G log2 out(y_G), and
  B_prim=v2(C)+sum_G log2 out(y_G/C).
  If the bank group has largest carry index b (b=-1 if none), and U
  consists of the least indices of carry-only groups whose least index is
  greater than b, then |U|<=r-1 and
  B_raw>=log2 out(M)+(log2 3)(D-sum_(a in U)d_a).
  Exactly B_prim=B_raw-r log2 out(C). If the bank is a singleton,
  out(C) divides out(M). The extension to arbitrary bank groups is false:
  the actual chain M=1,d=(17,1,1,5,2), grouped as bank plus carry 0
  against carries 1,2,3, has C=412 and out(C)=103.
  For every theta>=1 there is an actual two-reset constant-depth chain
  such that merging its two carries decreases B_prim by log2(3^theta+
  2^(theta+1)), although it increases B_raw by that amount.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T23:09:42Z
updated: 2026-10-24T23:09:39Z
---

# theory/g1_tower/L1459_primitive_grouped_budget

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1459_primitive_grouped_budget/_proof|_proof]]: Factoring grouped carries proves the raw covering bound and its exact
common-factor correction; finite integer witnesses delimit two repairs.

[[theory/g1_tower/L1459_primitive_grouped_budget/evidence/_index|evidence/]]: Exact author evidence for L1458-L1461: weighted slopes, primitive budgets,
actual interleaved chains, congruence lattices and fixed-integer CRT controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the raw covering inequality, primitive normalization, restricted repairs
and explicit actual-integer counterexamples. No independent verification
or Lean warrant is claimed. The finite counterexamples refute method
assertions, not L527 or actual-chain linear-loss uniformity.

The [exact evidence](evidence/_index.md) checks all four claims L1458–L1461,
including their direct orbit realizations and the cyclic controls.
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies the
fixed-term source inequality]] to which the primitive budget is applied;
the identities proved here do not depend on that imported theorem.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_grouping|global
grouping argument]] retains both the common factor and the normalized
height. A raw cost alone does not control that argument.

## Roadmap

The stated identities and counterexamples are closed at author standing.
Useful partitions on every residual H1 tape remain an open supplier.
