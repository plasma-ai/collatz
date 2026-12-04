---
name: theory/models_computation/L8430_paired_word_winding_obstruction
desc: "An exact bit-period obstruction excludes even windings, and every winding of odd primitive periods, from consecutive paired-word surgery."
tags: []
sources: []
id: L8430
statement: "Fix an integer j>=1. Generate equal-length binary words Q,R by concatenating (0,0), (1,1), and (10^(2j),0^(2j)1), with at least one move token of the third kind. For every nonempty binary word w and every positive even integer h, no cyclic phase of w^h equals QR0^(2j). Consequently, if w has odd primitive period, no positive number of traversals at any phase has this form. The statement concerns consecutive cores Q,R, not overlapping phase tracks."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:12:00Z
updated: 2026-10-28T06:22:03Z
---

# theory/models_computation/L8430_paired_word_winding_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8430_paired_word_winding_obstruction/_proof|_proof]]: A move would place opposite bits a whole number of source periods apart.

[[theory/models_computation/L8430_paired_word_winding_obstruction/evidence/_index|evidence/]]: Complete short binary-word winding checks and literal native, rational and scaled-offset controls for the serial grammar.

***

## Roadmap

The [proof](_proof.md) compares two required opposite bits whose
positions would differ by an integral number of source periods.
It is purely combinatorial and uses no conjecture about cycles.

This blocks repeated windings as a universal supplier for
[[theory/models_computation/L8429_paired_word_cycle_surgery/_index|paired-word cyclic surgery]].
It does not rule out overlapping source phases or different splice
languages. Odd primitive period has not been excluded for a hypothetical
nonterminal ordinary unit cycle.

## Evidence and standing

Author-recorded, tier 0. The [evidence](evidence/_index.md) checks binary
words and native, rational and scaled-offset cycles. The infinite
statement follows from the written bit argument.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L8430_paired_word_winding_obstruction/evidence/main.py
```
