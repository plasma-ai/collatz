---
name: theory/g0_cycles/L8590_mixed_short_bounded_wrap
desc: "Logarithmically short bounded wrap arcs have controlled joint content."
tags: []
sources: []
id: "L8590"
statement: "For each fixed A0>0, on the mixed law of L8581, with probability 1-o(1), every nonzero original bounded member whose circular active support crosses the closing row and has length L<=A0 log(K+2) has full-affine joint ternary content O(L+log K), after retaining the original triangle primitive divisor and the actual combined primitive divisor. Pair reductions and inactive anchors are included. The implied constants may depend on A0. This bounds joint content, not all individual bounded-member carriers."
status: "proved"
tier: 0
depends_on: ["L8581", "L8583"]
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8590_mixed_short_bounded_wrap

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8590_mixed_short_bounded_wrap/_proof|_proof]]: Logarithmically short bounded wrap arcs have controlled joint content.

***

For each fixed A0>0, on the mixed law of L8581, with probability 1-o(1), every nonzero original bounded member whose circular active support crosses the closing row and has length L<=A0 log(K+2) has full-affine joint ternary content O(L+log K), after retaining the original triangle primitive divisor and the actual combined primitive divisor. Pair reductions and inactive anchors are included. The implied constants may depend on A0. This bounds joint content, not all individual bounded-member carriers.

[[theory/g0_cycles/L8590_mixed_short_bounded_wrap/_proof|The full author argument]] retains its hypotheses and exceptions. Standing: author-recorded, tier 0; no independent verification, full-supplier conclusion or integer-cycle exclusion is asserted.

## Roadmap

The stated argument is complete at author scope. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/_index|The mixed-source sketch]] states the remaining full bounded-family, nonshared-gap and integral-return inputs.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/_index|The exact finite replay]] tests algebra, literal sources and the retained witnesses; it does not certify asymptotic probability bounds. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the source and exterior random type bits]]; [[theory/g0_cycles/L8583_polynomial_closing_entropy/_index|L8583 supplies the polynomial resonance-count bound]].
