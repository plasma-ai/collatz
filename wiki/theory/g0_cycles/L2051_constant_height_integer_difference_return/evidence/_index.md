---
name: theory/g0_cycles/L2051_constant_height_integer_difference_return/evidence
desc: "Executable exact author evidence for L2051."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:24:46Z
---

# theory/g0_cycles/L2051_constant_height_integer_difference_return/evidence

[[theory/g0_cycles/L2051_constant_height_integer_difference_return/_index|..]]

[[theory/g0_cycles/L2051_constant_height_integer_difference_return/evidence/main.py|main.py]]: ...

***

The conductor suite checks the full recurrence and exact normalization
on 197 deterministic rational words after clearing their source denominators,
and computes the H=31 witness's factors g=1 and p=2^31-1 by modular powers.
The second suite checks equal source/difference denominators on 398
deterministic words and 29419 conditional phase/height cases. The input seeds
and all ranges are in `util/`. These samples test the general proof; they
do not replace it. Runtime is seconds to a minute; no optimizer is used.

The affine suite verifies normal, reversal, block and complete-period formulas
at every phase of 391 deterministic words. Exact guards check the local H=5
increasing block and the globally closed H=3 rational word. The height-31
guard replays the complete constant-memory witness through L1083's retained
entry point, then proves its reconstructed ordinary phase is below one by
integer growth comparisons. It allocates no long word.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2051_constant_height_integer_difference_return/evidence/main.py
```

The entry point uses the shared `tools.Checker`; every required arithmetic
guard remains active under `python -O`. It has no reduced mode. Exact integers
and `fractions.Fraction` decide all comparisons. Decimal output is explanatory.
The checks are author evidence, not independent verification of the proof.
