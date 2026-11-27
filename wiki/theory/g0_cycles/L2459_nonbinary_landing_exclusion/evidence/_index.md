---
name: theory/g0_cycles/L2459_nonbinary_landing_exclusion/evidence
desc: "Exact count separation and complete finite remainders after the ordinary landing reductions."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:24:51Z
---

# theory/g0_cycles/L2459_nonbinary_landing_exclusion/evidence

[[theory/g0_cycles/L2459_nonbinary_landing_exclusion/_index|..]]

[[theory/g0_cycles/L2459_nonbinary_landing_exclusion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2459_nonbinary_landing_exclusion/evidence/main.py
```

Default and `--quick` have identical complete scope. All21845 count
separations use exact integer comparisons; Decimal only proposes floors
that adjacent inequalities then certify. The one/two-valley remainder
checks 828 positive count cells and 215938 presentations with K<145.
The repeated-interior remainder checks all 973 expanding presentations
with K<102 and 2062 contracting controls. Literal numerators are computed
independently in x and U coordinates. The actual ordinary open-path
counterexample and all four native comparison cycles are also replayed.

Allow about ten seconds and 256 MiB. No cached result, search output or
disposable input is read. The executable checks do not independently
review the infinite reductions or the L2921 premise.
