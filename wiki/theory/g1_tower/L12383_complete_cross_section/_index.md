---
name: theory/g1_tower/L12383_complete_cross_section
desc: All contact directions admit a unique polynomial cross coordinate and an exact integral congruence section.
tags: []
sources: []
id: L12383
statement: |
  Let F in Q[z], q,r in Z[z] be coprime over Q[z], q(0)!=0, and
  qF-r=z^m J with J(0)!=0 and integers 0<=m<=N. Suppose the polynomial
  pair V=(V_Q,V_R) over Q has contact V_Q F-V_R=0 modulo z^N and
  q V_R-r V_Q=-z^m. Put ell=N-m, B0=z^ell(q,r), and
  delta(Q,R)=max(deg Q,deg R+1), with deg 0=-infinity.
  Every rational polynomial contact U through order N has unique coordinates
  U=-P V+K B0, P,K in Q[z], and P=(q U_R-r U_Q)/z^m.
  For an integer n>=0 with n<delta(B0), put
  pmax=max(deg(q)+n-1,deg(r)+n)-m. Choose the component of B0
  attaining delta(B0), with the R component winning a tie. Let T(P) be
  -P V minus the polynomial quotient of its chosen component by the
  corresponding component of B0, multiplied by B0. Then the entire integral
  contact lattice of grade at most n is exactly the set of T(P) for integral
  P of degree at most pmax satisfying delta(T(P))<=n and coefficientwise
  integrality. If pmax<0, only P=0 is allowed. The conditions are rational
  linear grade equations and finitely many integer linear congruences.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T17:26:18Z'
updated: 2026-10-29T17:37:48Z
---

# theory/g1_tower/L12383_complete_cross_section

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12383_complete_cross_section/_proof|_proof]]: All contact directions admit a unique polynomial cross coordinate and an exact integral congruence section.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
and the declared exact evidence support the stated scope. No independent
review, cofinal H1 acquisition or whole-target conclusion is asserted.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|owner's exact evidence contract]]. Run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py` from the repository root.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/geometry|The complete-selection argument]]
uses this result to price one fully reduced contact and its original image.

## Roadmap

The stated construction is proved at author scope. Source-conditioned
cofinal pricing remains open in the linked research argument.
