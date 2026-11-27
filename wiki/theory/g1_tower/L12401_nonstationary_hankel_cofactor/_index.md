---
name: theory/g1_tower/L12401_nonstationary_hankel_cofactor
desc: An odd forcing cofactor fixes the raw binary determinant valuation; a ternary unit fixes coefficient content.
tags: []
sources: []
id: L12401
statement: |
  With the recurrence and formal seed defined in the proof, let
  D_(a,h)(C)=det(v_(a+i+j)(C)) for a>=0 and h>=1. For arbitrary
  binary forcing epsilon, if the leading (h-1)-square minor of
  (epsilon_(a+1+i+j)) is odd, then
  v2(D_(a,h)(C_epsilon))=15h^2+(15a-5)h-2a+3.
  The empty minor for h=1 equals one. For a>=1, coefficient content
  satisfies nu3(D_(a,h))>=-8h(a+h-1), with equality whenever
  det(1-epsilon_(a+i+j)) is nonzero modulo three.
  These statements concern the raw determinant and complete ternary
  coefficient content. They bound neither primitive content at other
  primes nor all polynomial suppliers.
status: proved
tier: 0
depends_on: [L12399]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T05:08:16Z
---

# theory/g1_tower/L12401_nonstationary_hankel_cofactor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12401_nonstationary_hankel_cofactor/_proof|_proof]]: A unique odd cofactor controls the binary quadratic form and a coefficientwise residue controls ternary content.

***

Author-recorded, with no independent or formal verification claim. The
exact argument is in [_proof.md](_proof.md). No whole-L527 conclusion follows.

**Dependency roles.** [[theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_index|L12399 supplies the base moment normalization]]. The proof expands the arbitrary forcing explicitly and proves its own cofactor hypotheses.

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/_index|nonstationary selection sketch]] states the role of this
result and the remaining arbitrary-H1 supplier. Its
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/_index|evidence owner]] gives the complete replay domain.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/main.py`.

## Roadmap

The stated result is closed at author scope. The linked sketch keeps
adaptive original-source selection and its nonvanishing/content prices open.
