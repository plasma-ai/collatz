---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/evidence
desc: Exact finite orbit and convolution checks plus a bounded-error unit-scale residual certificate preserve source, endpoint and arithmetic scope.
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:08:39Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/evidence

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/evidence/main.py
```

Default and `--quick` execute the same finite ranges. Allow two minutes,
4 GiB and one numerical thread. The shared Checker reports failures,
and helper obligations raise exceptions even when Python assertions are
disabled. No cached result is an input; `output/checks.json` is disposable.

The exact checks use Python integers, rational arithmetic and coefficient
convolution. They rebuild actual states, complete residual dipoles,
normalized multipliers and every product coefficient. They include all
seven complete-gradient energies, the tie at source27, the endpoint
counterexample at source43349, source2^100-1's private-prime counts,
the full-scale circuit moments through power ten, the same-word distinct
sources and periodic controls. The alternating-prefix search uses exact
positive roots through k=128 and a separate discriminant search through
k=32, retaining divisibility, parity and the final odd state.

The unit-scale mass certificate uses the analytic strip and quadrature
bound in [[theory/g1_tower/L11126_full_scale_residual_credit/_proof|L11126's proof]],
rational Machin bounds, Decimal root grids, a finite Taylor logarithm,
checked square-root residuals and a charged binary64 evaluation allowance.
Its arithmetic model is IEEE-754 binary64 round-to-nearest with the
stated operation and accumulation bounds. It is author-recorded numerical
evidence with an explicit error budget, not a kernel proof or an
independent verification. The formal schedule comparisons use floating
logarithms only as labelled diagnostics; their assigned words are not
ordinary integer orbit claims.

The proof pages of
[[theory/g1_tower/L11124_residual_geometric_tail/_index|L11124]],
[[theory/g1_tower/L11125_present_dominated_density/_index|L11125]], and
[[theory/g1_tower/L11127_alternating_prefix_circuit/_index|L11127]]
carry their infinite arguments. Finite tests do not prove an all-level
H1 bound, universal circuit classification, source realization, or L527.
