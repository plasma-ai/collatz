---
name: g2_divergence/L548_pointwise_strata_floor_repair/evidence
desc: |
  Fresh exact-arithmetic checks for L548: signed NPT/BTF floors,
  fixed-point exceptions and bounded cycle census, expanding K-TAIL
  transport, DIV bookkeeping, and the f=1 coset identity.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-27T15:17:28Z
---

# g2_divergence/L548_pointwise_strata_floor_repair/evidence

[[g2_divergence/L548_pointwise_strata_floor_repair/_index|..]]

[[g2_divergence/L548_pointwise_strata_floor_repair/evidence/main.py|main.py]]:
Fresh finite checks of every finite-checkable seam: the signed affine fold,
suffix pinning, and NPT congruence/floor; fixed points versus realized
cycles; the exhaustive both-sign cycle-minimum census; BTF pivots with the
actual-follower exception; K-RUN/K-TAIL and the DIV algebra; both
subcritical SI-window bounds; the two wording-regression witnesses; and the
F1 coset-segment identity.

[[g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify/_index|verify/]]: Independent second-route attack on the complete L548 NPT/BTF/K-TAIL/DIV/F1 package.

***

`main.py` is deterministic and uses Python exact integer and `Fraction`
arithmetic through the shared `tools` evidence harness.  Decimal logarithms
occur only in a redundant 80-digit check of
the DIV logarithmic inequality; its integer premises are checked separately.
The quick mode reduces the fixed-point search, cycle-minimum bound, random
sample counts, and F1 conductor range.  The default full mode exhausts every
odd candidate cycle minimum below \(2{,}000{,}000\) for both signs.

```sh
python evidence/main.py --quick
python evidence/main.py
```

The default run is full.  Expected runtime is under ten seconds on a laptop.
Exit 0 means every stated finite check passes; it is not an independent
verification of the quantified proofs.  The executable, not a saved
transcript, is the evidence.
