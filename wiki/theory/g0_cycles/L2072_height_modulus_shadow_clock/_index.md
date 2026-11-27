---
name: theory/g0_cycles/L2072_height_modulus_shadow_clock
desc: "An independent minus shadow loses its common itinerary exactly when the accumulated binary clock reaches the height."
tags: []
sources: []
id: L2072
statement: |
  Let o>=1, B=2^o and let positive odd z evolve by
  z'=(3z+B-1)/2^alpha with alpha=nu_2(3z+B-1).
  Start the independent 3x-1 odd map at x0=z0. Their first differing
  exponent is exactly the first actual letter whose cumulative exponent
  reaches or exceeds o. On a common nonempty prefix with total A,
  z-x=BR/2^A for the odd word numerator R, and A<o.
  If z0<(B-1)/2 and o>=6, every event with alpha>=o+1 and
  z'>(B-1)/3 occurs after that compulsory disagreement.
  Writing z=Bq+u, 0<u<B, and 3u-1=B kappa+s, 0<=s<B,
  gives the exact coupled high/low laws in the proof. The high part q,
  even together with its current exponent, is not autonomous.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# theory/g0_cycles/L2072_height_modulus_shadow_clock

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2072_height_modulus_shadow_clock/_proof|_proof]]: Proof of L2072: an odd affine numerator fixes the separation clock; Euclidean division gives the surviving two-coordinate recurrence.

***

The [proof](_proof.md) identifies the exact end of a proposed common
$3x-1$ itinerary and retains the coupled carry law beyond it.

**Verification.** Author-recorded, tier 0; no independent review or formal
verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/winding_order/evidence/_index|exact evidence]]
checks the two specified long-excursion prefixes, a parameterized family,
the carry identities and the nonautonomy witness.

## Roadmap

The clock obstruction and coupled formulas are proved. They leave open a
joint invariant of reachable high and low parts which could exclude a
large output at a sufficiently high valuation. The
[[research/g0_cycles/global_large_reversal_returns/winding_order/seed_shadow|seed-shadow analysis]]
states that gap and the tested size substitutes.
