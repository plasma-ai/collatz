---
name: theory/g0_cycles/L2577_unbounded_source_code_window
desc: "An explicit native descent family has exact minimum forward code width 5n-1 for its specified five-phase target."
tags: []
sources: []
id: L2577
statement: |
  For every integer n>=1 with 4 not dividing n, let the unit-forcing m=3 source exponent word be w_n=(1^(5n-1),3n+1), with binary word z_n=1^(5n)0^(3n), and let v=(1,2,1,2,2). The source is positive and primitive, its reduced conductor is divisible by 13, and the literal target v has conductor 13 and smaller rank (primitive odd period, maximum) than the original source. Among forward sliding-block codes mapping the cyclic word z_n to n repetitions of the parity word of v, allowing an output rotation, the least window width is exactly 5n-1. This is a lower bound for this specified target, not for every possible lower target and not an assertion of ordinary-source nonemptiness.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# theory/g0_cycles/L2577_unbounded_source_code_window

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2577_unbounded_source_code_window/_proof|_proof]]: An explicit native descent family has exact minimum forward code width 5n-1 for its specified five-phase target.

***

**Standing.** Author-recorded, tier 0. No independent verification or promotion is asserted.

The [proof](_proof.md) gives the argument and its exact scope. The
[[research/g0_cycles/higher_support_literal_descent/source_rules/height_codes|construction and controls]] develop its role in the
[[research/g0_cycles/higher_support_literal_descent/source_rules/_index|whole-target sketch]]. The ordinary-source supplier remains open.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_rules/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_rules/evidence/_index|evidence index]] specifies exact inputs and coverage.
Finite replay supplements the written proof and confers no independent tier.

## Roadmap

The stated theorem has no open clause. Universal ordinary-source descent is
a separate open condition in the linked sketch.
