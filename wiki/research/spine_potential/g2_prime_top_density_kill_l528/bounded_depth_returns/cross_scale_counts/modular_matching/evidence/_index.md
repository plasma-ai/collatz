---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/evidence
title: "Exact evidence for modular P5 matchings"
desc: |
  Complete cylinder counts, signed phase counterexamples and a literal
  triple certificate check the finite scope of the modular matching argument.
tags: []
sources: []
created: 2026-10-27T12:10:00Z
updated: 2026-10-27T12:24:51Z
---

# Exact evidence for modular P5 matchings

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/evidence/main.py|main.py]]: ...

***

The [entry point](main.py) reconstructs the finite data used by the
[matching account](../_index.md), L4957--L4959, and the
[history-guard account](../history_guards.md). Run it from the repository
root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/evidence/main.py
```

The full run takes approximately one minute, with one thread and a
4 GiB memory ceiling. Runtime varies with the host; no large orbit
census or floating-point statistical model is used. Counts use Python
integers, tolls use exact fractions, and all input cylinders retain
their affine and terminal guards. No files are written. Every failed
obligation exits nonzero, including under `python -O`.

The sole additional mathematical implementation is the retained complete
CRT generator at
`bounded_depth_returns/affine_translation_energy/evidence/util/arithmetic.py`,
loaded by a relative path from `util/cylinders.py`. Its accepted sets are
deduplicated ordinary integers. No private paths, saved runtime output,
network requests or additional packages are required beyond the
repository evidence environment.

The exact fixture [assets/models.json](assets/models.json) retains
complete modular profiles, path costs, witness vectors and expected
finite outcomes. All seven groups regenerate their data before comparing
with the fixture; a saved table alone warrants nothing. These groups are:

- Repetition and deletion counterexamples, the original versus extended
  band-18 terminal guard, and the rational entropy inequalities.
- The signed selected-zero example, small explicit rectangle matchings,
  exact subtraction borrows, the original band-40 nonzero pair and
  band-46 collision, raw-factorial and residue-wise failures, and native
  signed and quinary controls.
- All 84,532 unordered matchings of the 89 band-25 edges. Direct gcd
  counting checks the modular formula, ternary pair and cubic terms,
  the full below-threshold reachable set, and a path attaining the
  exact minimum toll 906/4375.
- Six quadratic-form checks, including the actual phase vectors, two
  failed sign relaxations, and a realized altered past family that
  violates a complete literal past guard.
- All 946 binary inequalities through B=46, including the failure of
  the proposed constant one and the passing constant two.
- All 2,229 nonempty mixed-modulus cells through B=46, local tolls,
  optimal path costs, and zero-toll reachability. Cells with zero
  matching count have zero descendants by monotonicity.
- Complete binary profiles at B=50 and B=54, including all levels
  required by their terminal translation range.

The `--quick` option omits only the last group; it still checks the full
mixed-modulus grid. The mathematical proof of the conditional consumer
is on L4958, not inferred from these data. No uniform estimate, P5
exclusion, unrestricted H2 bridge or L528 proof is established by this
finite evidence. All checks are author checks, not independent review.
