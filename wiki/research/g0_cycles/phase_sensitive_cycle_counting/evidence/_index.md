---
name: research/g0_cycles/phase_sensitive_cycle_counting/evidence
desc: "Exact sectioned evidence for phase transfers, canonical windows, decorated forcing, controls, calibration and literal counterexamples."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T22:04:04Z
---

# research/g0_cycles/phase_sensitive_cycle_counting/evidence

[[research/g0_cycles/phase_sensitive_cycle_counting/_index|..]]

[[research/g0_cycles/phase_sensitive_cycle_counting/evidence/main.py|main.py]]: ...

***

The driver `main.py` is shared by the owning claim entry points.
Its mathematical scope and arithmetic are declared in its docstring. The
default run checks the source-qualified one/two-block remainder and the
literal counterexamples to uniform injectivity, negative reflection drift,
and a joint dyadic prefactor of two. It imports the retained integer-root
calibration implementation by its corpus path and recomputes the grid.

The sections `carries`, `family`, `splits`, `windows`, `collisions`, `adic`,
`compact` and `bounded_collision` implement the owning claims' evidence.
The last section reads the 1198-start witness beside L1149; `splits` reads
and regenerates L1144's short polynomial support. Required mathematical
inputs are retained with those claims, not inferred from a success log.

From the repository root, run every section with:

```sh
uv run --no-sync python wiki/research/g0_cycles/phase_sensitive_cycle_counting/evidence/main.py --section all
```

This normally takes under a few minutes and uses under 1 GiB. All work is
single threaded. `--quick` omits the 2^25-start correlation calculation,
reports that omission, and retains all other sections. No approximation is
used: scalar calculations use integers and Fraction, and correlation
arrays use signed 64-bit integers. Starting below 2^25, the 33 shortcut
iterations used there remain below 2^45 even under all-odd growth.

Every check uses the shared Checker and fails under optimized Python too.
The driver writes no files. Finite checks certify their stated domains;
the general deductions rest on the proofs and carry author standing only.


The default run also checks `transport`, `suppliers`, `auxiliary`,
`height_obstruction` and `run_factors`. These sections own the complete
named windows, joint-survival counterexample, long-chain components,
106 retained coefficient vectors, symbolic forcing-row and Bezout
constructions, the decorated global-height obstruction and five
proper-factor tests. All guards use the shared Checker, including
under Python optimization. The coefficient input lives with L1113;
all other witnesses in these sections are reconstructed from explicit parameters.

The default also runs `swaps`, `overlaps` and `pairs`. These check the
cyclic adjacent-swap isolation theorem, the symbolic repeated-prefix
overflow factors, and pair-specific phase certificates. The last section
reuses the 106 retained small-cell words and checks every phase pair,
including the two counterexamples to unrestricted pair separation and
their fixed-modulus auxiliary certificates. Each section preserves the
six literal sign and multiplier controls. Their complete finite domains
are checked even with `--quick`; they require no additional data asset.
