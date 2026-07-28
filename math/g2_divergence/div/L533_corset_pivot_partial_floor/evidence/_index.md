---
name: g2_divergence/div/L533_corset_pivot_partial_floor/evidence
desc: |
  Fresh exact-arithmetic checks for L533: corrected tail ratios,
  moving-cutoff multiplicities, C(a) caps and certified tails,
  threshold arithmetic, and exhaustive all-entry block censuses.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-27T15:17:28Z
---

# g2_divergence/div/L533_corset_pivot_partial_floor/evidence

[[g2_divergence/div/L533_corset_pivot_partial_floor/_index|..]]

[[g2_divergence/div/L533_corset_pivot_partial_floor/evidence/main.py|main.py]]: Exact
Fraction verifier of the claim's finite certificates: the tail closed forms
with the corrected 5/12 and 3/10 ratios, the 3/4 contraction of delta', the
L_0(j) multiplicity bound, exact partial sums through j = 300 with rigorous
geometric tails for the three C(a) caps, the 51/100 polynomial ratio
certificate for the Q-tail, the exact L*(j) formula and floor inequalities,
an exhaustive all-odd-entry dwell census in every B_j through j = 20 with the
per-block Abel bound, and the complete corset-pivot inequality on four
convergent reference orbits. It is not an independent verification of the
analytic claim.

[[g2_divergence/div/L533_corset_pivot_partial_floor/evidence/verify/_index|verify/]]: Independent second-route attack on the complete L533 corset-pivot row.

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
