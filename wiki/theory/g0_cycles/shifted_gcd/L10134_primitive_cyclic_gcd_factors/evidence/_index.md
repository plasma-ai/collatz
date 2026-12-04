---
name: theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/evidence
desc: "Checks two-run parameters 1,2,5,11,31; schedule pairs (3,5),(5,7),(11,13),(31,33), with four single toggles each; denominator-5,13,47 controls; and actual common-coast transport for (3,5),(5,7). Complete physical rows, rational closure, minimum, primitivity and shifted gcd are checked on the unperturbed literal words; the toggle tests check exact numerator differences and gcd removal."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:48:47Z
---

# theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/evidence

[[theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/evidence/main.py|main.py]]: ...

***

Checks two-run parameters 1,2,5,11,31; schedule pairs (3,5),(5,7),(11,13),(31,33), with four single toggles each; denominator-5,13,47 controls; and actual common-coast transport for (3,5),(5,7). Complete physical rows, rational closure, minimum, primitivity and shifted gcd are checked on the unperturbed literal words; the toggle tests check exact numerator differences and gcd removal.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/evidence/main.py
```

Expected runtime: less than one minute. All required inputs and constants
are in the script. The default and `--quick` run the same finite domain.
Exact integers and rational numbers carry every acceptance condition;
floating logarithms are descriptive only. Checks use `tools.Checker` and
remain active under `python -O`; any failed obligation exits nonzero.
No saved output is an input or certificate. The infinite conclusions
depend on the adjacent mathematical proof, not extrapolation from samples.
No independent review or global target exclusion is asserted.
