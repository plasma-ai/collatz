---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/evidence
title: "Integral graph and frame evidence"
desc: "Exact witnesses check polynomial regularity, integral prices, parity obstructions, paid repairs and controls."
tags: []
sources: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:52:15Z
---

# Integral graph and frame evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/evidence/main.py|main.py]]: ...

***

This is author evidence for L4498-L4499, L4660-L4661, and the finite
instances and failed shortcuts in the enclosing research pages. It grants
no independent or formal verification and no cofinal selector.

Run the complete entry point from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/evidence/main.py
```

Dependencies are the repository Python environment, single-threaded
`python-flint`, exact Python integers and fractions, and `tools.Checker`.
Inputs resolve relative to the entry point. Expected full runtime is below
five minutes and memory below 4 GiB. `--quick` checks every stored witness
and counterexample, but omits the exhaustive $n=5$ sweep, larger corner
orders and dual $n=12$ tests. Checks remain active under `python -O`;
every missing input or failed obligation returns a nonzero exit.

The 37 assets contain exact mathematical inputs, with deterministic gzip
used for larger coefficient vectors. They contain no cached success verdict.
Three exact minimal bases certify the rational indices by polynomial
identities, distinct leading positions and complete prime-field kernel
modules. Two spread-counterexample bases retain both the convex and
nonconvex examples. Four redundant spanning families and four residual
cores retain all bits, variables, substitutions and integer coefficients.
Thirteen constant-frame fixtures include the rank-deficient original
degrees and their degree-padded repairs. Three characteristic-two records
retain the worst binary windows; default verification also re-enumerates
all 256, 2048 and 16384 windows. Eight primitive consecutive-support
cofactor relations retain the exact degree counterexamples and prices.

The checker also reads the nine terminal odd-input fixtures from the
existing `polynomial_subspaces/evidence/assets/filtered/` directory.
It rechecks their actual supports, every original equation, specified
odd constant, complete $9^L$ clearing and the improved specialization
price. No copied terminal fixture is needed. Explicit corner frames are
reconstructed from their closed formula. The dual certificates reconstruct
ordinary integral kernels and use exact rational Gram-Schmidt calculations.
Native signed and multiplier-five cycles are checked directly.

For minimal-index certificates, reduction modulo a good prime bounds
every rational coefficient dimension from above; exact row-reduced
lifts give the matching lower bound. Two-prime agreement alone is never
used as a characteristic-zero proof. For cofactor certificates, a full
row-rank minor and one primitive polynomial relation identify the unique
kernel module, avoiding replay of the determinantal search.

The expected result is complete input coverage and successful exact
obligations. Infinite statements rely on the accompanying written proofs.
The retained bit lists are finite windows; they do not supply a fixed
ordinary infinite source or establish L528.
