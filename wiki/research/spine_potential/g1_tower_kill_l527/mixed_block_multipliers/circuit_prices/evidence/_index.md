---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence
desc: Exact replay of quartic full-lattice certificates, complete covariance corrections, finite toll classifications and periodic controls.
tags: []
sources: []
created: 2026-10-29T01:30:58Z
updated: 2026-10-29T01:36:20Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence/main.py
```

The prepared Python environment supplies SymPy and the shared Checker.
Default and `--quick` perform the same full check. Allow several minutes
and up to 4 GiB; no network, external file or numerical quadrature is used.
Every acceptance calculation uses Python integers or exact rational
arithmetic. A failed obligation raises or returns nonzero under `python -O`.
Disposable JSON is written only under ignored `output/`.

The [entry point](main.py) checks the finite clauses supporting
[[theory/g1_tower/L11118_quartic_complete_prices/_index|L11118's full-lattice price theorem]],
[[theory/g1_tower/L11119_short_ratio_chains/_index|L11119's short integer chain theorem]], and
[[theory/g1_tower/L11120_correction_rank_cost/_index|L11120's complete growing correction]].
Their infinite-space and analytic reductions are the written proofs,
not an inference from a larger finite search.

The sole required retained input is
[the two-cut dyadic trial](assets/full_lattice_witness.json), originally
proposed by a finite Gram solve and rounded to denominator 2^40. Each
coefficient is retained, with time width 64 and spatial l1 degree three.
The proposal method and cached prices have no acceptance role. The checker
validates the input domain, re-expands h Z_N against the original source in
separate prime coordinates, charges both complete norms, and computes the
entire projected positive-time gradient, including support outside the
trial dictionary. The coercive inequality in L11118 then certifies the
unrestricted lower bound. No floating-point result is trusted.

All other inputs are fixed integers and explicit finite ranges in the
code. Each invocation regenerates the actual orbits, pd and full-return
certificates, marked moments, every conditional-weight coefficient and
the singleton-prime factorization. It enumerates every word admitted by
the proved short-lag bound and every geometric progression, then tests
both orientations and ordinary integrality. The three positive rational
lag-four windows are followed for all twelve compressed transitions.

The growing covariance and nonlinear directions are constructed anew.
Exact Gram solves, literal full convolutions, Euler equations, both norms
and terminal coefficients are checked at cuts 76,84,91. The final scope
checker reads only outputs generated earlier in that same invocation;
cached success alone is never accepted. Native, signed and quinary cycles
retain their complete periodic multipliers. No finite execution proves a
cofinal H1 bound or exhibits a divergent positive integer source.
