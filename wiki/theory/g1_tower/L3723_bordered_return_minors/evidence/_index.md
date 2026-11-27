---
name: theory/g1_tower/L3723_bordered_return_minors/evidence
desc: Exact integer Hankel determinants on 69 actual entry-and-return prefixes check both closed formulas, the intervening zeros and cancellation of the entry valuation.
tags: []
sources: []
created: 2026-10-27T17:58:00Z
updated: 2026-10-27T18:05:42Z
---

# theory/g1_tower/L3723_bordered_return_minors/evidence

[[theory/g1_tower/L3723_bordered_return_minors/_index|..]]

[[theory/g1_tower/L3723_bordered_return_minors/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3723_bordered_return_minors/evidence/main.py
```

Allow ten seconds, one thread and 1 GiB. Default and `--quick` run
the same finite domain. The driver uses actual integer shortcut states,
row-pivoted Bareiss determinants with checked exact divisions, and
L3721's orbit/check helpers. `tools.Checker` is active under `python -O`.
No files are written and no stored output is treated as evidence.

The complete domain consists of maps (a,c)=(3,1),(3,-1),(5,1),
depths d=2,3,4,8,12,16,24, and cores z=1,3,5,7 whenever
(2^d z-c)/(a-2) is integral. This gives 69 positive original sources.
For each, the driver computes every required actual value through
time 2d, the entry determinant, every intervening zero leading minor,
and the first return-charged determinant. It checks both closed
formulas and their valuations exactly. These tests support the
general column-elimination proof but do not replace it, and do not
address arbitrary mixed-window minors.
