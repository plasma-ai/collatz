---
name: theory/g1_tower/L12381_prefix_ternary_strata
desc: Complete prefix transport and solvable binary and ternary classes.
tags: []
sources: []
id: L12381
statement: |
  Suppose one positive shortcut source is split just after a odd steps and
  E even steps: F_orig=P+2^E z^a F_local, deg P<a,
  H=3^a P(2/3), 3^a C_orig+H=2^(a+E)C_local. A local integral
  contact (Q,R) of grade n and order N transports to
  (Q,QP+2^E z^a R) of grade a+n and order a+N. Its cleared image
  (A,B) transports to (3^a A,HA+2^(a+E)B), and its original value is
  2^(a+E) times its local value. A primitive local image acquires only
  2- and 3-primary content, with ternary valuation at most a.
  For local image generators divided by their common integer gcd, write
  v_i=(a_i,b_i), L=sum Z v_i of rank two, s*=v3([Z^2:L]),
  f_i=Ha_i+2^(a+E)b_i, delta=gcd_i(a_i C_local+b_i)>0,
  nu_i=(a_i C_local+b_i)/delta. For every 0<=r<=a and j>=0,
  the simultaneous conditions f.t=0 modulo 3^(s*+r),
  nu.t=2^j modulo 2^(j+1), a.t=3^(s*) modulo 3^(s*+1) have an
  integer solution with |t_i|<=3^(s*+max(r,1))*2^(j+1)/2.
  Thus the complete original coefficient norm is at most this bound times
  the sum of the original basis norms. No smaller source-conditioned lift
  bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:25:42Z
---

# theory/g1_tower/L12381_prefix_ternary_strata

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12381_prefix_ternary_strata/_proof|_proof]]: Complete prefix transport and solvable binary and ternary classes.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
and the declared finite evidence support only the stated scope. No
independent review, cofinal acquisition, or whole-L527 result is claimed.

**How to verify.** Read the proof and
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|the exact evidence coverage]]. Run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py` from the repository root.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/boundaries|The complete-boundary analysis]]
explains its use and limits in the selected correction problem.

## Roadmap

Full prefix transport and joint-class solvability are proved. A quantitatively useful selected representative remains open.
