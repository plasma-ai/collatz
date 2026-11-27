---
name: theory/g1_tower/L3455_real_tail_lift_bound
desc: A finite real source tail bounds every coefficient lift and supplies a necessary source-aligned metric, with exact finite binary repairs.
tags: []
sources: []
id: L3455
statement: |
  Let Phi=sum c_n X^n have nonnegative integer coefficients, x=2/3,
  N>=L>D>=0, F_N=sum_(n=0)^N c_n X^n, f=F_N(x),
  sigma=sum_(j=0)^D x^j, and
  U=sum_(j=0)^D x^j sum_(n=L-j)^N c_n x^n. For every integral
  contact pair Q Phi-P=O(X^L) of degrees at most D and maximum
  coefficient height H, its image (A,B)=(3^D P(x),3^D Q(x)) obeys
  A-fB=-3^D sum_(j=0)^D q_j x^j sum_(n=L-j)^N c_n x^n.
  If U>0 then H>=|A-fB|/(3^D U). For a,b>0 the uniform height
  certificate C_H=3^D(a+b)sigma H is at least
  (a+b)sigma|A-fB|/U. With kappa=(a+b)sigma/U, the squared norm
  (aA)^2+(bB)^2+kappa^2(A-fB)^2 is at most 2 C_H^2.
  These are necessary constraints and assert no converse lift bound.
  The retained binary cuts (37,74),(80,157),(160,317), at a=1,b=243,
  have ordinary Gauss rows whose every lift fails this uniform height
  certificate, but each has a guarded source-aligned Gauss row with
  an explicit integral lift and positive primitive coefficient gain.
  No infinite real evaluation or cofinal binary estimate is asserted.
status: proved
tier: 0
depends_on: [L3454]
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3455_real_tail_lift_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3455_real_tail_lift_bound/_proof|_proof]]: Exact cancellation in a finite polynomial gives the real-strip lower bound and the necessary metric; retained lifts prove only finite gains.

[[theory/g1_tower/L3455_real_tail_lift_bound/evidence/_index|evidence/]]: Complete finite source kernels, exact real-tail inequalities and actual coefficient lifts for the binary and burst repairs.

***

**Standing.** Author-recorded proof and exact finite certificates, tier 0.

**Dependency role.** [[theory/g1_tower/L3454_positive_integer_root_minimum/_index|L3454 supplies the exact usable-row rule in the source-aligned metric]] when
$0\le af\le b$. The finite-tail inequalities in [_proof.md](_proof.md)
are proved directly. No real value is identified with the dyadic source value.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3455_real_tail_lift_bound/evidence/main.py`.
The retained integer source bases, ordinary lifts and replacement lifts
are inputs; the driver recomputes their contact, completeness, metric and
gain inequalities. It also checks an irregular burst and a rational control.

## Roadmap

The source metric repairs the three finite binary tests but does not control
discrete lift phases. [[theory/g1_tower/L3456_integral_lift_phase_bound/_index|L3456 certifies an expensive burst lift coset despite this metric]] and gives
an affordable guarded source row outside the minimizing cosets. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|cofinal contact sketch]] therefore keeps both constraints.
