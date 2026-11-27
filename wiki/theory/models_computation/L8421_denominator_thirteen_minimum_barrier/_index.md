---
name: theory/models_computation/L8421_denominator_thirteen_minimum_barrier
title: "L8421: denominator-thirteen positive-excess minimum barrier"
desc: "A finite certificate rules out every smaller positive-excess rational unit cycle at reduced denominator thirteen."
tags: []
sources: []
id: L8421
statement: "Extend shortcut 3x+1 to rationals of odd denominator by the parity of the reduced numerator. The cycle of 131/13 has primitive length 24 and odd count 15. Every positive rational cycle of reduced denominator exactly 13 and positive excess 2k-p has minimum at least 131/13, without a period bound. Every integral-numerator chart F(x)=v+(a/b)(x-v), where v is an integer, a,b are coprime positive products of powers of two and three, and b divides a*n+(b-a)*v*q at x=n/q in lowest terms with gcd(q,6)=1, preserves reduced denominator q. Consequently no closed, physically guarded chain of these charts that preserves the source odd-count/time ratio can strictly lower the minimum of the 131/13 cycle, regardless of its number of source traversals."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:00:00Z
updated: 2026-10-27T23:01:52Z
---

# L8421: denominator-thirteen positive-excess minimum barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8421_denominator_thirteen_minimum_barrier/_proof|_proof]]: Finite minimum enumeration and exact denominator preservation give the rational return obstruction.

[[theory/models_computation/L8421_denominator_thirteen_minimum_barrier/evidence/_index|evidence/]]: Exact native-offset enumeration of all possible smaller denominator-thirteen minima.

***

**Standing.** Author-recorded tier 0, with an exact finite computation
covering all possible smaller minimum numerators. The
[[theory/models_computation/L8421_denominator_thirteen_minimum_barrier/_proof|proof]]
explains why the finite input range gives a conclusion without a period
bound. No independent review is recorded.

This obstructs a minimum-descent supplier for all positive rational unit
cycles. It does not obstruct the supplier restricted to ordinary integers,
or one restricted to minima above 131/13. The
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/_index|negative-template sketch]]
uses this distinction to require the arithmetic of the original unit source.

## Verification

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/L8421_denominator_thirteen_minimum_barrier/evidence/main.py
```

The entry point uses exact integers, enumerates the 120 possible smaller
minimum numerators, and fails if any orbit has not repeated within the
declared bound. It also checks every row and the primitive period of the
displayed 131/13 cycle. It normally completes in a few seconds. The same
full check is used with `--quick`.

## Roadmap

No mathematical obligation remains for this author-recorded obstruction.
The separate ordinary-unit selection question remains open; denominator
clearing cannot transfer this counterexample to it.
