---
name: theory/g0_cycles/L8583_polynomial_closing_entropy
desc: "A degree bound on highly resonant closing-exponent counts."
tags: []
sources: []
id: "L8583"
statement: "Let P in Z[Q] be nonzero of degree at most d, v the minimum ternary valuation of its coefficients, A a rational ternary unit and B>=1 an integer. If n>v+d(1+floor(log_3 B)), at most d integers t in [0,B] satisfy v3(P(A*4^t))>=n. For T binomial with B fair trials, that event has probability at most d/sqrt(B+1). The degree-zero event is empty under the stated threshold."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8583_polynomial_closing_entropy

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8583_polynomial_closing_entropy/_proof|_proof]]: A degree bound on highly resonant closing-exponent counts.

***

Let P in Z[Q] be nonzero of degree at most d, v the minimum ternary valuation of its coefficients, A a rational ternary unit and B>=1 an integer. If n>v+d(1+floor(log_3 B)), at most d integers t in [0,B] satisfy v3(P(A*4^t))>=n. For T binomial with B fair trials, that event has probability at most d/sqrt(B+1). The degree-zero event is empty under the stated threshold.

[[theory/g0_cycles/L8583_polynomial_closing_entropy/_proof|The full author argument]] retains its hypotheses and exceptions. Standing: author-recorded, tier 0; no independent verification, full-supplier conclusion or integer-cycle exclusion is asserted.

## Roadmap

The stated argument is complete at author scope. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/_index|The mixed-source sketch]] states the remaining full bounded-family, nonshared-gap and integral-return inputs.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/_index|The exact finite replay]] tests algebra, literal sources and the retained witnesses; it does not certify asymptotic probability bounds. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/main.py
```
