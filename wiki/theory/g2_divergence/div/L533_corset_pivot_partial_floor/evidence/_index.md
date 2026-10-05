---
name: theory/g2_divergence/div/L533_corset_pivot_partial_floor/evidence
desc: |
  Fresh exact-arithmetic checks for L533: corrected tail ratios,
  moving-cutoff multiplicities, C(a) caps and certified tails,
  threshold arithmetic, and exhaustive all-entry block censuses.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L533_corset_pivot_partial_floor/evidence

[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/_index|..]]

[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/evidence/verify/_index|verify/]]: Independent second-route attack on the complete L533 corset-pivot row.

***

`main.py` is deterministic and uses Python exact integer and `Fraction`
arithmetic through the shared `tools` evidence harness.  `--quick` exhausts
every odd entry in each block through \(j=16\); the default run extends this
through \(j=20\).  Both modes check all analytic finite certificates and the
exact \(j\le300\) partial sums, then evaluate the complete pivot inequality on
four convergent reference orbits.

```sh
python evidence/main.py --quick
python evidence/main.py
```

The default run is full. Expected runtime is seconds in quick mode and under a
minute in full mode. Exit 0 means all stated finite checks pass.  The
executable, not any saved output, is the evidence.
