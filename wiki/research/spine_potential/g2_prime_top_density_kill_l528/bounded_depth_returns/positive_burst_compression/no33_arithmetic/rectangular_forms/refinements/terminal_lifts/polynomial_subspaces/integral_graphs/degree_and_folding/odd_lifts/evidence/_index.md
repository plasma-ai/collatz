---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/evidence
title: "Exact odd-lift evidence"
desc: "Literal integer polynomial inputs, original-row checks and full periodic-pair reconstruction."
tags: []
sources: []
created: 2026-10-29T00:30:00Z
updated: 2026-10-29T00:34:22Z
---

# Exact odd-lift evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/evidence/main.py
```

The default checks all sixteen retained literal inputs and recomputes the
periodic products at $n=6,12,18,30$. Expected runtime is below five minutes
with at most 2 GiB, using single-threaded `python-flint`, Python integers
and `tools.Checker`. `--quick` retains every stored input and omits only
the three larger periodic products. All failed obligations exit nonzero,
including under `python -O`. The program writes no output files.

The gzip JSON inputs in `assets/` are exact integer coefficient lists in
increasing degree and terminal-column order. Their mathematical provenance
is integral coefficient elimination, rational solving, lattice saturation
and integral reconstruction; no search checkpoint is part of the evidence.
The checker independently regenerates the original matrix and verifies the
resulting polynomial identities. This is author checking, not an independent
mathematical examination.

- `thue_morse_n18_0.json.gz` through `thue_morse_n18_4.json.gz` contain
  the five constant directions; index zero is the selected odd input.
- `period_ten_n18_0.json.gz` through `period_ten_n18_6.json.gz` contain
  the seven constant directions; index zero is the selected odd input.
- `pole_at_one.json.gz` contains the fixed defective alternating word,
  its original relation, integral free quotient and cleared numerator.
- `period_ten_n6.json.gz` contains both a paid original relation and the
  residual input refuting the shortcut reconstructed-degree estimate.
- `thue_morse_n6.json.gz` and `thue_morse_n12.json.gz` retain additional
  paid original relations. The former also tests common-scalar invariance
  of the tail excess.

The checks are every original polynomial row, exact degree,
terminal free coefficient height, the entire $9^L$ specialization, exact
comparison with the allowance, specified oddness for the selected vectors,
first-tail valuation, and binary independence of the displayed constants.
The pole checker uses exact numerator identities and valuations at one.
The periodic checker reconstructs the entire original rational pair before
any gcd division. Controls repeat native $3x-1$ and $5x+1$ cycles, the
clearing multiplier and the multiplier-sensitive full source margin.

These checks establish only the finite assertions and counterexamples
listed by [[theory/models_computation/burst_compression/L4667_balanced_pair_cyclotomic_clearing/_index|the clearing theorem]], [[theory/models_computation/burst_compression/L4668_automatic_balanced_pair_divisibility/_index|the full-divisibility refutation]] and [[theory/models_computation/burst_compression/L4669_balanced_pair_paid_degree400/_index|the degree-400 input claim]]. The general
clearing theorem uses its written proof. No cofinal odd selector, ordinary
positive source, arbitrary-H2 extraction or proof of L528 is checked.
