---
name: theory/g0_cycles/nonlinear_supported_generation/L9110_half_block_maximum_descent
desc: "Five exact half-state block identities construct an ordinary cycle of smaller maximum from a closed covered source cycle."
tags: []
sources: []
id: L9110
statement: |
  Let an actual nontrivial positive ordinary accelerated Collatz cycle
  have a cyclic exponent word decomposed into a closed walk on signs
  {-1,+1} using the five source/target/sign tiles
  (1)->(1), -1 to -1; (2)->(2), +1 to +1;
  (1,2,4)->(4,1,2), -1 to +1;
  (2,1,4)->(3,2,2), +1 to +1; and
  (2,6,1,1)->(2,1,2,5), +1 to -1.
  At each source tile boundary x with sign s put z=(x+s)/2 and
  follow its target word. The resulting closed walk is an actual
  positive ordinary integer cycle, has a nontrivial primitive cycle,
  and its maximum is strictly below the source maximum. Its full
  length and total exponent before primitive reduction equal the source
  totals, so the original full conductor divides its target carry.
  Consequently a nontrivial ordinary cycle of least maximum cannot
  admit such a cover. No universal cover or support-preservation
  assertion is included; the target need not itself admit a cover.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:32:45Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9110_half_block_maximum_descent

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9110_half_block_maximum_descent/_proof|_proof]]: Half-block carry equations, a two-localization integrality proof and exact affine bounds for smaller maximum.

***

**Standing.** Author-recorded conditional theorem, tier 0. The
[proof](_proof.md) supplies the identities, exact intermediate
integrality and five rational affine maximum bounds. No proof of L526
or independent verification is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/_index|source-cover sketch]]
records the unresolved antecedent and the separate support obligation.
The rank is the original primitive cycle maximum, not its minimum or
a formal character rank. L2930 is contextual prior finite-language work;
no priority over all such constructions is claimed here.

## How to verify

Read the proof and run the
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/evidence/_index|literal block witnesses and exact affine certificates]]
from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/evidence/main.py

No computation assumes a hypothetical ordinary countercycle exists.

## Roadmap

The stated implication is closed at author standing. A source-forced
closed tile cover remains open. Support of every target row requires
an additional theorem if the target must use the frozen source primes.
