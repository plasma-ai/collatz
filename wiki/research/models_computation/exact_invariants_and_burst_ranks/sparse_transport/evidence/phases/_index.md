---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases
title: "Evidence for source transfer and phase budgets"
desc: "Exact progression lifts, full-source counterexamples, tail payment certificates and fixed-dimensional form products."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T10:39:05Z
---

# Evidence for source transfer and phase budgets

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/main.py|main.py]]: ...

***

This is author evidence for
[[theory/models_computation/sparse_transport/L5193_progression_source_transfer/_index|L5193's source transfer]],
[[theory/models_computation/sparse_transport/L5194_exact_tail_payment/_index|L5194's exact tail payments]],
[[theory/models_computation/sparse_transport/L5195_adaptive_block_obstructions/_index|L5195's actual counterfamilies]],
[[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196's form-product identities]], and
[[theory/models_computation/sparse_transport/L5197_adjacent_return_count_budget/_index|L5197's adjacent-count identities]].
Their application and open links are in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/phase_transport|the phase transport sketch]].
No finite check verifies the imported Subspace Theorem, an ineffective
asymptotic threshold, or the global positive occupation estimate.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/main.py
```

Full and `--quick` have the same domain and normally run in under five
seconds. Decisions use Python integers and `Fraction`; the repository
`Checker` remains active under `python -O`. The main entry point returns
`Checker.finish()`, and any failed obligation raises a nonzero exit.
No cached output, private path, network source or Lean build is needed.

The local implementation shares the original-source constructors in the
sibling `exits/util/` folder. The new helpers there are:

- `source_transfer.py`: 1550 explicit progression lifts for the main map
  and controls, three multiplicity panels, 384 source-tail reconstructions,
  prescribed binary and resonant ternary valuations, seven exact payment
  progressions, 29-source signed occupation checks at 24 horizons, and the
  fixed first-descent counterexample.
- `bitlength_blocks.py`: eighteen coupled source constructions, all eight
  adaptive blocks, exact affine word identities and the complete prefix
  and three-block no-payment witness. The fourth block's first literal
  and quotient payment clocks are checked.
- `phase_budgets.py`: seven symbolic nested sources with the full original
  ternary guards, five expanded models, 8046 exact products on actual
  two-block windows, all groupings in dimensions 2,3,5,8, four large unpaid
  even-tail cases, the native cycle controls, and six adjacent D/P returns
  replayed on both original paths.

`assets/counterexamples.json` retains exact input integers and exponents:
the 4096-parameter original and cofactor, its literal and quotient witness
clocks, the seven nested exponents, and payment seeds and steps. These are
specified witnesses from exact constructors, not success receipts. The
entry point reconstructs them, checks their equality to the retained inputs,
and separately checks their mathematical properties. The enormous nested
sources are exact integer expressions in these exponents; their modular
construction is verified without allocating their full binary expansions.

The only disposable product is `output/checks.json`, regenerated from the
checks. It is never read as evidence. The fixed-run proofs require the
actual partial-sum valuation and exceptional-subspace arguments; the
universal progression payments require the seed/slope reduction in L5194.
The finite panel and algebra checks have no all-source conclusion by themselves.
