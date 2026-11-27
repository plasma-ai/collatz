---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/evidence
title: "Exact parity-coset evidence"
desc: "Original equations, saturation, rational dual certificates, residue dilation, and integer Bezout witnesses."
tags: []
sources: []
created: "2026-10-29T03:00:00Z"
updated: 2026-10-29T03:01:43Z
---

# Exact parity-coset evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/evidence/main.py
```

The default regenerates the twelve Thue--Morse coefficient lattices at
n=6, L=45,...,52 and n=12, L=155,...,158; the period-ten n=9 lattices
at L=92,93; the literal bounded representative; the polynomial content;
the residue-dilated lattice; and every minor and literal Bezout identity
in the local binary curvature example. Additional retained dual and
constant-image bounds are checked as well. Exact integer/rational
arithmetic uses single-threaded python-flint and tools.Checker. Expected
runtime is under ten minutes and peak memory under 4 GiB. --quick omits
the n=9 and n=12 sweeps and the larger auxiliary dual checks, explicitly
reporting reduced coverage. It retains both literal input files.

The inputs in assets/ contain the 368 integer coefficients of the bounded
representative and the exact integer Bezout polynomials, respectively.
Their provenance is saturated integer kernels and exact polynomial
Euclidean elimination. The checker regenerates the original binary
matrices and verifies every identity. Cached successful output is not an
input. Helpers enforce obligations with explicit exceptions, and the
entry point returns Checker.finish(), including under python -O.
The program writes no evidence output files.

The checks are finite author evidence. They neither certify a closest
coset vector except in the stated rank-one case nor prove a cofinal
selector, ordinary positive source, or L528. The written proofs on the
owning pages supply the general monotonicity and dilation statements.
Controls repeat native reflected and multiplier-five cycles and retain
the multiplier-sensitive specialization cost.
