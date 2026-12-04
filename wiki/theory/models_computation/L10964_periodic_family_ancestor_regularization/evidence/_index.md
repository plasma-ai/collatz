---
name: theory/models_computation/L10964_periodic_family_ancestor_regularization/evidence
title: "L10964 exact finite evidence"
desc: "Replay command, exact finite inputs, coverage and limitations."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-12-04T04:00:12Z
---

# L10964 exact finite evidence

[[theory/models_computation/L10964_periodic_family_ancestor_regularization/_index|..]]

[[theory/models_computation/L10964_periodic_family_ancestor_regularization/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L10964_periodic_family_ancestor_regularization/evidence/main.py
```

`--quick` has the same finite scope. No solver, Lean build or network is used.
Generated reports go only to ignored `output/`. All validation predicates
are explicit exceptions and remain active under `python -O`.

Observed full replay, including `python -O`: `ALL CHECKS PASS (1 check)`.
The optimized replay took about three seconds. The check runs every finite
group below; it is not a single sampled predicate.

The replay checks all 14 repeated blocks of lengths one through three with
fixed collars x=y=1, for repetition counts 24 through 80. Exactly ten templates
supply ordinary units, giving 300 literal sources. Each inverse edge,
denominator valuation, exact multiplicative period and length overhead is
checked. It also enumerates cycle/reset transformation products for state
counts 2,3,4 and widths 1 through 8, and samples powers 3^t for 1<=t<=2000
whenever at least 16 disjoint interior blocks fit. The four finite forward
fragments, the parity-gate counterexample and all four complete native control
cycles are replayed. The script fixes every input; no external data is needed.

These tests do not enumerate arbitrary monoids or prove asymptotic density.
The rigid-language and fixed-family theorems rest on the written argument;
the conditional payer consequence additionally uses L10963 at author standing.


The evidence is author work and awards no independent verification tier.

`util/README.md` describes the files in `util/`.
