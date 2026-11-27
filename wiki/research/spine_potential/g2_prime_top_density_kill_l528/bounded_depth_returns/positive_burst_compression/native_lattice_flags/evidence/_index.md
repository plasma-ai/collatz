---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/evidence
title: "Native lattice evidence"
desc: "Portable exact matrices, all strict small windows, finite native spans, stopping flags and controls."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:02:54Z
---

# Native lattice evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/evidence/main.py|main.py]]: ...

***

Run the complete finite check from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/evidence/main.py
```

The entry point uses the repository `Checker` and explicit failure checks
that remain active under `python -O`. Its exact inputs are encoded as
short local bit words, named infinite word formulas, integer parameters,
and deterministic random seeds in `main.py` and `util/common.py`.
No private file or cached success result is needed. It writes no files.

The full check covers every strict binary window at $n=2,3,4$ and every
maximal minor there; all displayed coordinate-index, real-factor,
negative/zero-minor and balance counterexamples; constant spans at
$n=2,3,6,12$ for both constant bits and denominators nine and twenty-five;
four literal cycle controls; full Thue--Morse kernels at
$n=6,12,18,24,32$ and period-ten kernels at $n=9,18,24$; six stopping
strata with their full top flags; the eight named structured/random
balance controls; the TM shifted-generator constructions at $n=6,12$;
three deterministic minor samples; and the explicit expensive flag.

`--quick` omits large native orders, reduces stratum and balance cases,
and retains all small-window and constant-span counterexamples and the
three deterministic minor samples. It reports that reduced domain in
its entry-point documentation. A quick pass is not the full domain.

The arithmetic uses Python integers, rational fractions and
`python-flint`, with one thread. Kernel bases are reduced from an
augmented integer matrix, checked in the original equations, and their
saturation is checked by the exact maximal-minor divisor. All price and
balance decisions use integer or rational comparisons. Printed logarithms
are descriptive, not outward-rounded certificates. A few minutes and a
4 GiB ceiling suffice for the declared domain on the tested setup.

The owning [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/finite_prices|finite-price page]] separates computed
instances from universal claims. The checks support L11449's finite
counterexamples and test L11448, L11450 and L11451 on their declared
instances; their universal arguments are on their proof pages. No
independent tier, cofinal supplier or proof of L528 is asserted.
