---
name: theory/g2_divergence/L13007_actual_history_support_separation
title: "Actual support is not determined by the current clocks and future"
desc: "Two positive histories meet at the same value with the same homogeneous multiplier and identical future, but admit different source support for one completely paid comparison."
tags: []
sources: []
id: L13007
statement: |
  The positive sources132 and133 have prefixes132,66,33,50 and
  133,200,100,50. At cut3 their source value50, homogeneous multiplier3/8,
  and entire subsequent orbit agree. On either source the same incoming
  original q=108 is initially body-paid at0 and the comparison to q'=320/3
  pays at3 and4 with C_a=1,C_v=2,c=1/2,C_J=1,eta=15/16 and4Jstar<X.
  Allow initial numerator support and primes in actual pair differences
  through3. The output introduces prime5, supported only on the133 history;
  the adaptive coefficient2(1-q'/q)=2/81 is native on both.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:26:40Z
---

# Actual support is not determined by the current clocks and future

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13007_actual_history_support_separation/_proof|_proof]]: Complete author-recorded proof of L13007, with the finite and source-conditioned scopes separated.

[[theory/g2_divergence/L13007_actual_history_support_separation/evidence/_index|evidence/]]: Regenerating exact checks for the declared scope of L13007.

***

**Standing.** Author-recorded, tier0. This is an exact finite interface
counterexample; it makes no statement about a divergent source.

## How to verify

Read the [proof](_proof.md), or from the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L13007_actual_history_support_separation/evidence/main.py`.
Default and `--quick` are identical and take about a second. The checks use
exact Python integers and fractions, with the shared arithmetic helper
retained under L13005.

## Roadmap

The counterexample is complete. Any source-sensitive acquisition state must
retain its actual support history or information that determines the same
admissible set; the current scale, multiplier and future alone do not do so.
