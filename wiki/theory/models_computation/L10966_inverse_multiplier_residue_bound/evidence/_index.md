---
name: theory/models_computation/L10966_inverse_multiplier_residue_bound/evidence
title: "L10966 exact finite evidence"
desc: "Replay command, exact finite inputs, coverage and limitations."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-12-04T04:00:12Z
---

# L10966 exact finite evidence

[[theory/models_computation/L10966_inverse_multiplier_residue_bound/_index|..]]

[[theory/models_computation/L10966_inverse_multiplier_residue_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L10966_inverse_multiplier_residue_bound/evidence/main.py
```

`--quick` has the same finite scope. No solver, Lean build or network is used.
Generated reports go only to ignored `output/`. All validation predicates
are explicit exceptions and remain active under `python -O`.

Observed full replay, including `python -O`: `ALL CHECKS PASS (1 check)`.
The complete finite census took less than one second.

The replay enumerates every positive valuation word of length j=2,...,10
and total at most floor(log_2(3^j))-s, for s=1,2,3. The bound is computed by
integer bit length. It verifies the strict integer multiplier predicate,
the unique initial residue, a literal odd positive lift with every edge,
the stars-and-bars word count, and the distinct-class bound.
`assets/multiplier_counts.json` holds the exact comparison table. All rows
are regenerated from the specified integers; the asset is not a success log.

The last ancestor is allowed to be divisible by three. All intermediate
targets necessarily remain units. The asymptotic union bound rests on the
written summation argument, not on this finite table. A multiplier bound is
not a binary-length-shrink test or a deterministic hitting theorem.


The evidence is author work and awards no independent verification tier.

`assets/README.md` and `util/README.md` describe the files in those
folders.
