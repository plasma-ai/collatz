---
name: theory/g0_cycles/L2380_quadratic_half_clock
desc: "The unique even clock for omitted parity totals carries both source states and the full conductor."
tags: []
sources: []
id: L2380
statement: |
  Let w be a nonempty positive exponent word for the rational mx+b cycle,
  m in {3,5}, b in {-1,1}, with totals K,A not both even. Choose the unique
  even clock among the odd-step clock K, division clock A and fine clock K+A.
  For its length L and r=L/2 define a_j,b_j,S_j by the half-window counts in
  the proof. Then S_(j+r)=S_j, its exact affine half-return multiplier is
  Lambda=m^(K/2)/2^(A/2), and its field is Q(sqrt(d)),
  d=2^(A mod 2)*m^(K mod 2). One S_j belongs to Z[sqrt(d)][1/(2m)] if and
  only if the entire source is ordinary. With theta=2^ceil(A/2)-m^floor(K/2)*sqrt(d),
  N(theta)=2^(A mod 2)*(2^A-m^K), and theta*S_j belongs to that localized order.
  For a positive 3x+1 source, |sigma(S_j)| <= ((1-Lambda)/(1+Lambda))*S_j.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:06:20Z
---

# theory/g0_cycles/L2380_quadratic_half_clock

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2380_quadratic_half_clock/_proof|_proof]]: The unique even clock for omitted parity totals carries both source states and the full conductor. Argument and exact scope.

***

A half clock is an exact representation, not an ordinary cycle of smaller
period. Its conjugate supplies the other source state. Unlike a rational
half-factor split, no complementary conductor may be discarded.

The construction retains both affine carries at every cut, including unequal
arc lengths and sums. It applies naturally to the minus-map and multiplier-five
controls, with their own determinant and multiplier.

**Standing.** Author-recorded proof, tier 0. No independent verification or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). Run `uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py` from the repository root. The [[research/g0_cycles/primitive_parity_bridge/evidence/_index|exact evidence]] states its finite domain and limitations.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/primitive_parity_bridge/_index|parity-bridge sketch]] retains the missing uniform ordinary-source implication.
