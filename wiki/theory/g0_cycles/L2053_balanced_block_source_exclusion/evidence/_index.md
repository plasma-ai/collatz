---
name: theory/g0_cycles/L2053_balanced_block_source_exclusion/evidence
desc: "Executable exact author evidence for L2053."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:24:46Z
---

# theory/g0_cycles/L2053_balanced_block_source_exclusion/evidence

[[theory/g0_cycles/L2053_balanced_block_source_exclusion/_index|..]]

[[theory/g0_cycles/L2053_balanced_block_source_exclusion/evidence/main.py|main.py]]: ...

***

The elementary rotation checks cover 1196 exact cases: primitive odd
counts 3 through 51 at N=3, together with counts 3,5,7,9,11 at
N=5,9,27,3^36. They check that phases 1 and 2 are rotations and that the
numerator difference is a unit of the required form. The evidence also
checks the exact n=22,k=7 tail base, rational logarithm brackets and
the monotonicity constants. The infinite theorem uses the written proof,
not extrapolation from these samples. Runtime is seconds. The module's
symbolic witness helper is separately exercised by L2054.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2053_balanced_block_source_exclusion/evidence/main.py
```

The entry point uses the shared `tools.Checker`; every required arithmetic
guard remains active under `python -O`. It has no reduced mode. Exact integers
and `fractions.Fraction` decide all comparisons. Decimal output is explanatory.
The checks are author evidence, not independent verification of the proof.
