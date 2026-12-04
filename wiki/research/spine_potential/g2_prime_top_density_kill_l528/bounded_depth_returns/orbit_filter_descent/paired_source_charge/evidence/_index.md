---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/evidence
title: "Exact paid-source checks"
desc: "Deterministic replay of ordinary source digits, forced finite pairs, restricted coefficient cores, formal lag separation and literal predecessor guards."
tags: []
sources: []
created: 2026-10-27T20:40:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact paid-source checks

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/evidence/main.py|main.py]]: ...

***

The entry point `main.py` checks the finite clauses described in its
docstring. Run it from the repository with `uv run --no-sync python`
and this entry point's repository-relative path. It uses exact arithmetic,
the repository Checker, and checks that survive Python optimization.
Expected runtime is under two minutes and memory under 1 GiB.

The two assets retain only the consumed binary tape and forced-burst
positions/depths from finite prescribed-word constructions. They are
inputs, not cached success records. The checker reconstructs each least
ordinary lift, verifies every parity and burst, and follows that same
source into a checked periodic tail before computing complete envelopes.
Neither asset asserts an infinite prescribed tape, a global minimum,
or a divergent ordinary orbit.

The finite coefficient boxes have slopes g*Q^k, g in {1,13,17},
-4<=k<=2, and offsets b/Q^j, |b|<=100, 0<=j<=4. The theorem on
nonvertical algebraic covers does not follow from this box. The
nontrivial D23 core is a restricted positive control, not a paid source.

The predecessor test is bounded to inverse length 18; the all-length
odd-surplus result rests on its written proof. The formal two-tape test
does not claim the literal half-source coupling. The exact positive
guard and native-control failures are verified on fixed integers.

`assets/README.md` and `util/README.md` describe the files in those
folders.
