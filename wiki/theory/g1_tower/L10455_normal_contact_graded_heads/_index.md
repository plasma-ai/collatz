---
name: theory/g1_tower/L10455_normal_contact_graded_heads
title: Cofinal integral heads at the normal contact
desc: A full square normal matrix supplies scalar and polynomial-cofactor heads at contact twice the degree minus two; their price remains open.
id: L10455
statement: |
  Let F=sum c_l z^l be an integral formal power series with nonrational reduction modulo 3. At unbounded integers n>=2, put N=2n-2. There is Q in Z[z], degree at most n-2, with [QF]_l=0 for n<=l<N and [QF]_(n-1) a ternary unit. If c_l=c_l(2) for polynomials c_l(u) in Z[u], an exact Q(z,u) in Z[z,u] with the same z-degree and cancellations exists, and its head at u=2 is a ternary unit. Thus with Q_0=-[QF]_<n, the integer 3^(n-1)(Q_0(2/3)-C Q(2/3)) is nonzero for every integer C. More generally, without the preceding reduction hypothesis on F, for a fixed integer sigma>=0 such that every coefficient of F is divisible by 3^sigma and f=F/3^sigma has nonrational reduction, the scalar conclusion holds instead with h=sigma+1, degree at most n-h-1 and N=2n-h-1, with head valuation sigma. No selected-height bound is asserted.
status: proved
tier: 0
depends_on: ["L10451"]
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# Cofinal integral heads at the normal contact

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10455_normal_contact_graded_heads/_proof|_proof]]: A full square normal matrix supplies scalar and polynomial-cofactor heads at contact twice the degree minus two; their price remains open.

***

The [_proof.md](_proof.md) gives the argument at author standing.
No independent review or Lean construction is claimed.

**Application and limits.** [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_contact_forms|The complete source-price sketch]]
states the paid selection and actual-H1 coverage still required for L527.

**Dependency roles.** [[theory/g1_tower/L10451_cofinal_integral_ternary_head/_index|L10451]] supplies the normal-order algebra used in the proof.

**How to verify.** Read the written proof for the universal statement.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/_index|exact evidence and its finite scopes]]
are replayed from the repository root with
`uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/main.py`.
The tests do not prove a cofinal height bound or an infinite integer realizer.

## Roadmap

The stated result is proved at tier 0. Its limitations in the application
remain explicit in the linked research sketch; it does not settle L527.
