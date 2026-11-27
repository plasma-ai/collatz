---
name: theory/g1_tower/L12379_two_pulse_contact_lattice
desc: Full two-pulse contact lattices and their weighted nonroot minima.
tags: []
sources: []
id: L12379
statement: |
  Let d>=2, A,B positive integers, C1 an integer, and suppose the complete
  source begins F=1+A z^d+B z^(2d)+C1 z^(2d+1) modulo z^(2d+2).
  At grade n=d+1 define U0=(1,1+A z^d), Ud=(z^d,z^d),
  V=(z-Az^(d+1),z), h=gcd(A,B), T=(A/h)U0-(B/h)Ud.
  The full integral contacts through 2d have basis U0,Ud,V; through 2d+1
  have basis T,V; and through 2d+2 are precisely tT+sV with
  C1(A/h)t+(B-A^2)s=0. At w=2/3, the determinant of the grade-n
  cleared images of T,V is 6A(A^2-B)2^(2d)/h.
  For arbitrary positive weights on the Q coefficients, the least weighted
  l1 norm among contacts on which a fixed linear functional is nonzero
  is the least such norm of a basis row, using the displayed bases when
  rank is at least two and the primitive generator when the final rank
  is one. If the functional
  vanishes identically, there is no nonroot minimum to assert.
status: proved
tier: 0
depends_on: [L12378]
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:25:42Z
---

# theory/g1_tower/L12379_two_pulse_contact_lattice

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12379_two_pulse_contact_lattice/_proof|_proof]]: Full two-pulse contact lattices and their weighted nonroot minima.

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

The complete two-pulse lattices and weighted minima are proved. The best primitive image price and cofinal acquisition are not determined.
