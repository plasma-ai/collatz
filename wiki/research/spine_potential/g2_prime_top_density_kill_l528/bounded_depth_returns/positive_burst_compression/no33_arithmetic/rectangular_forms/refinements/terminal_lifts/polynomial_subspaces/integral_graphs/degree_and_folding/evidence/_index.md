---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/evidence
title: "Exact degree and folding evidence"
desc: "Re-runnable integral inputs, folded products, torsion and residual certificates."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:16:09Z
---

# Exact degree and folding evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/evidence/produce.py|produce.py]]: ...

***

Run this directory's main.py with uv run --no-sync python. The default checks every retained certificate, reconstructs the uniform folded products at n=6,18,30, and checks the constant-word refutation. It also replays the two small saturated coefficient lattices used to compute torsion annihilators. Python integers and single-threaded python-flint provide exact arithmetic. Runtime and memory are bounded by the documented orders; no network access is used.

Inputs in assets/ are complete polynomial coefficients and exact local bits, copied from explicit constructions and integral elimination. JSON gzip is storage compression only. Stored success flags and reported ranks are never treated as proofs: all equations, divisibilities, ranks, prices and claimed obstructions are recomputed. Checks remain active under python -O. Optional produce.py repeats the specified frame-conversion diagnostics and writes only under ignored output/; intermediate coefficient growth is an algorithm diagnostic, not a lower bound for all odd inputs.

The finite checks do not prove the cofinal selector or L528. Uniform conclusions rely on the accompanying written proofs. The cyclotomic support question remains open; no exhaustive infinite claim is inferred from finite diagnostics.
