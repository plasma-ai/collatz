---
name: theory/g0_cycles/L1112_bounded_survival_counterexamples
desc: "Product-of-marginals and prefactor-two survival bounds fail on actual bounded integer paths."
tags: []
sources: []
id: L1112
statement: |
  For the bounded 3x+1 windows S and full-survival counts C_m of L1111,
  the inequality C_(u+v) C_0 <= C_u C_v is false: at (N,K)=(46,29),
  (C_0,C_1,C_5,C_6)=(28037,14079,878,444), and
  12448428=C_6 C_0>12361362=C_1 C_5. The inequality
  C_(j+l)<=2*2^(-l) C_j is also false: at (N,K)=(35,20), B=3700,
  C_0=192 and C_11=1>3/16. Its unique depth-11 survivor is
  a=2290, with T^35(a)=242, displacement -2048, exactly 20 odd steps,
  and every state between 1 and 3266. At (16,10), the subset of S whose
  last window parity is odd has residue counts (8,6,9) modulo 3,
  so it admits no permutation cyclically advancing the residue.
status: proved
tier: 0
depends_on: ['L1111']
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T21:43:31Z
---

# theory/g0_cycles/L1112_bounded_survival_counterexamples

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1112_bounded_survival_counterexamples/_proof|_proof]]: Product-of-marginals and prefactor-two survival bounds fail on actual bounded integer paths.

[[theory/g0_cycles/L1112_bounded_survival_counterexamples/evidence/_index|evidence/]]: Recomputes the product-bound witness, all joint depth pairs in (46,29), the bounded (35,20) path and its components, the (16,10) residue counts, and three control graphs.

***

**Standing.** Author-recorded counterexamples, tier 0. The proposition
asserts these counterexamples, not either false upper bound.
The proof and exact witnesses are in [_proof.md](_proof.md).

**Dependency role.**
[[theory/g0_cycles/L1111_displacement_transport/_index|L1111 identifies
survival with displacement valuation and supplies the joint-survival law]].
All counted paths obey every intermediate height constraint. Consequently
the witnesses also defeat the proposed repair that imposes those constraints
on the endpoint-only family.

## Evidence

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1112_bounded_survival_counterexamples/evidence/main.py
```

The checker regenerates complete windows, intersection counts, component
lengths, the literal path and the control cycles. It takes under one minute
and uses exact integer arithmetic with checked NumPy integer bounds.

## Roadmap

The counterexamples are complete at author standing. They do not rule out
every decay rate, every larger prefactor or an arithmetic exception bound.
[[research/g0_cycles/phase_sensitive_cycle_counting/branching|The branching
argument explains the missing charge for long paths and cycle vertices]].
