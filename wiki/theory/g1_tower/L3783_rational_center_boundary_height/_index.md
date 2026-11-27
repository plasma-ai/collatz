---
name: theory/g1_tower/L3783_rational_center_boundary_height
desc: |
  Exact homogeneous transport of a nonzero integer source through a dyadic
  clock charges the sum of both rational boundary heights; the bound is sharp.
tags: []
sources: []
id: L3783
statement: |
  For reduced q=u/v with v>0 set H(q)=max(|u|,v), including H(0)=1,
  and h(q)=log_2 H(q). Let M be a positive integer, m an integer,
  D,K nonnegative integers, and q_0,q_1 rational with M+q_0 nonzero.
  If 2^K(m+q_1)=3^D(M+q_0), then
  (M+1)H(q_0)H(q_1)>=2^K. This bound is attained on the positive
  shortcut-T 1-cycle: for every k>=1 take M=m=1, D=k, K=2k,
  q_0=1 and q_1=3^k/2^(2k-1)-1. More generally, if
  2^K(m+q_1)=3^D(M+q_0)+R and
  h(q_0)+h(q_1)+log_2(M+1)<K, then R is nonzero and
  v2(R)=v2(M+q_0), with v2 interpreted on nonzero rationals.
  The excluded source M+q_0=0 permits q_1=-m and R=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:40:20Z
---

# theory/g1_tower/L3783_rational_center_boundary_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3783_rational_center_boundary_height/_proof|_proof]]: Dyadic valuation forces a sharp cost at the two rational boundaries and identifies the surviving defect.

***

The [proof](_proof.md) charges both boundary centers even when they move.
Integer endpoints force the denominator cost; no assumption about the
existence of a real carry limit is needed. Cheap exact transport cannot
replace a nonzero approximation. The admissible zero, including source
bank one for seed seven, is explicitly retained.

**Standing.** Author-recorded elementary proof, tier 0. There is no
independent examination. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/_index|shared
evidence entry point]] checks the exact equality family, finite word centers,
the dyadic defect identity, and the zero-source controls. Run its documented
command from the repository root; finite tests do not prove the general law.

## Roadmap

The boundary law is closed at author standing. The nonzero residual in
[[theory/g1_tower/L3784_rational_center_residual_charge/_index|L3784 has a
separate primitive coefficient charge]]. Neither result supplies the
word-dependent upper estimate needed by the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/rational_centers|rational-center
route to L527]].
