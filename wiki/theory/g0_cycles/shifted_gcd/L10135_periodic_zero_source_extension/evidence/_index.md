---
name: theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/evidence
desc: "Checks words 0,1,01,001,011,00011,0011011 at 1,2,3,5 laps; actual ordinary source congruences and complete prescribed rows; exact extra matching counts and residue updates; the positive 0-to-000 lift; and changed-constant fixed-point and carry-0,1,2 controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:48:47Z
---

# theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/evidence

[[theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/evidence/main.py|main.py]]: ...

***

Checks words 0,1,01,001,011,00011,0011011 at 1,2,3,5 laps; actual ordinary source congruences and complete prescribed rows; exact extra matching counts and residue updates; the positive 0-to-000 lift; and changed-constant fixed-point and carry-0,1,2 controls.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/evidence/main.py
```

Expected runtime: less than one minute. All required inputs and constants
are in the script. The default and `--quick` run the same finite domain.
Exact integers and rational numbers carry every acceptance condition;
floating logarithms are descriptive only. Checks use `tools.Checker` and
remain active under `python -O`; any failed obligation exits nonzero.
No saved output is an input or certificate. The infinite conclusions
depend on the adjacent mathematical proof, not extrapolation from samples.
No independent review or global target exclusion is asserted.
