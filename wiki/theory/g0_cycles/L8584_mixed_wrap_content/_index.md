---
name: theory/g0_cycles/L8584_mixed_wrap_content
desc: "Simultaneous full-affine wrap content control on the mixed law."
tags: []
sources: []
id: "L8584"
statement: "On the mixed law of L8581, with probability 1-o(1) as K grows, every three-active original canonical wrap arc of length L<=K/2 has joint ternary content at most C(L+1)+C log(K+2) in its leading coefficient and complete affine constant, after polynomial coefficient-content removal and actual primitive division. Individual zero polynomials have valuation infinity; identically zero forms are excluded. An absolute C suffices. Pair-reduced and equal-weight fallback forms use their separate bounds. This is not a bounded-enlargement carrier theorem."
status: "proved"
tier: 0
depends_on: ["L8581", "L8583", "L8576"]
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8584_mixed_wrap_content

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8584_mixed_wrap_content/_proof|_proof]]: Simultaneous full-affine wrap content control on the mixed law.

***

On the mixed law of L8581, with probability 1-o(1) as K grows, every three-active original canonical wrap arc of length L<=K/2 has joint ternary content at most C(L+1)+C log(K+2) in its leading coefficient and complete affine constant, after polynomial coefficient-content removal and actual primitive division. Individual zero polynomials have valuation infinity; identically zero forms are excluded. An absolute C suffices. Pair-reduced and equal-weight fallback forms use their separate bounds. This is not a bounded-enlargement carrier theorem.

[[theory/g0_cycles/L8584_mixed_wrap_content/_proof|The full author argument]] retains its hypotheses and exceptions. Standing: author-recorded, tier 0; no independent verification, full-supplier conclusion or integer-cycle exclusion is asserted.

## Roadmap

The stated argument is complete at author scope. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/_index|The mixed-source sketch]] states the remaining full bounded-family, nonshared-gap and integral-return inputs.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/_index|The exact finite replay]] tests algebra, literal sources and the retained witnesses; it does not certify asymptotic probability bounds. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the mixed law and fixed-type block multipliers]]; [[theory/g0_cycles/L8583_polynomial_closing_entropy/_index|L8583 supplies closing-exponent anti-concentration]]; [[theory/g0_cycles/L8576_wrap_linear_common_factor/_index|L8576 supplies the full-affine linear common-factor bound]].
