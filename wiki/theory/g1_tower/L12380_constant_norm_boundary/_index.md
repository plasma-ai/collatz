---
name: theory/g1_tower/L12380_constant_norm_boundary
desc: A one-direction plateau and an independent contact of constant norm.
tags: []
sources: []
id: L12380
statement: |
  Put a=1+6z, B=1+2z^2+12z^3, b=8z^3 B. For d>=13 set
  F_d=1+2a z^d+2b z^(2d)+768z^(3d+10), N=3d+11,
  q=a-bz^d, r=a+(2a^2-b)z^d, and let K_(n,N) be the full integral
  lattice deg Q<=n, deg R<n, QF_d-R=0 modulo z^N. For 0<=n<2d,
  K_(n,N)=z^5(q,r) Z[z]_(<=n-d-12), with negative degree bound meaning
  zero. Put K=quotient(32z^13,B)+1/72, h=-4z^2+18z^4+z^(d-6)K,
  P=(1-16z^(d+5))^2, Q=P+qh, R=P+2z^d q+32z^(2d+3)+rh.
  Then V_d=2^7*3^11(Q,R) is primitive integral, belongs to K_(2d,N),
  and qR-rQ=-128z^(3d+6). It is independent at w=2/3 of the lower-grade
  direction. For every d>=17 its complete coefficient l1 norm is exactly
  167966530432. Nevertheless, after any fixed complete original prefix,
  this particular pair has guaranteed primitive bit-margin
  (3-2log2(3))d+O(1), using the orbit floor N+E'_(N-2d) and the complete
  original-image gcd. This last assertion is about the guaranteed floor,
  not extra actual precision or the optimum over all contacts.
status: proved
tier: 0
depends_on: [L12378]
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:25:42Z
---

# theory/g1_tower/L12380_constant_norm_boundary

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12380_constant_norm_boundary/_proof|_proof]]: A one-direction plateau and an independent contact of constant norm.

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

The full plateau, independent constant-norm output and its guaranteed-price limitation are proved. A paid selected correction and arbitrary-H1 acquisition remain open.
