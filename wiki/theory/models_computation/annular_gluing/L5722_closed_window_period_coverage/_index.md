---
name: theory/models_computation/annular_gluing/L5722_closed_window_period_coverage
title: "Period-height coverage after an actual closed original window"
desc: "Refuted coverage even when a coherent rational failure shares an integer's whole original window and first exit, and both adjacent integers pass all formal real constraints."
tags: []
sources: []
id: L5722
statement: "Suppose m>=33 is odd, k=floor(log2 m), and q in (m,m+1) has odd numerator and denominator and lies in annulus k. Suppose a complete literal c=16 closure word of q shares m's actual valuations through the first exit from m's original horizon, with the same original endpoint and record maximum. Suppose all its states are at least 33, E_T<1/10, X(q)=mu_1(q)-mu_0(q)>0, and every allowed rank comparison strictly fails. If the fixed word's complete formal real horizon and rank constraints also hold at both m and m+2, then one of its primitive original-address local-period forms, defined below, excludes annulus k by its divisibility-height test."
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# Period-height coverage after an actual closed original window

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/_refutation|_refutation]]: Compact 778-letter rational counterexample with 332 actual source letters, all complete windows and a first false residue digit at letter 333.

[[theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/evidence/_index|evidence/]]: Deterministic exact evidence for L5722, with explicit finite coverage and no private inputs.

***

The [refutation](_refutation.md) gives a 778-letter exact rational word
within \(2^{-3400}\) of \(m=10383226991\).
It shares 332 actual letters, including the original horizon's first
exit, and defeats all 303031 primitive period forms. Its first wrong
valuation instead fails the exact source residue immediately.

**Standing.** Author-recorded computational refutation, tier 0. This is
a refutation of the stated relaxed coverage policy, not a counterexample
to integer P16 or Collatz. The two adjacent integers both have actual
rank descent at time 1.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/evidence/main.py
```

The [evidence index](evidence/_index.md) specifies the compact input,
exact arithmetic, full period enumeration, native controls, and replay
dependencies. The discovery search is not needed.

## Roadmap

The proposed coverage is false. Unlike
[[theory/models_computation/annular_gluing/L5013_periodic_height_coverage/_index|L5013]],
this witness keeps the original window of a nearby integer closed and
unchanged. Exact compatibility at later source addresses remains essential
to the open
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/_index|integer exclusion]].
