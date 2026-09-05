---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence
desc: |
  Four-leg exact battery: band rigidity (the (1/3,1] band
  partitions at 2/3, forcing the mechanical word), the MIN-GAP
  ceiling, the wall-squeeze probe (F-D floors, pad multiplier
  band, Z-exposure), and the exact Theorem-Z/Theorem-A ceiling
  bisections at the two straddling certified rungs. Exit 0 =
  green.
tags: []
sources: []
created: 2026-07-29T21:25:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/band_rigidity_check.py|band_rigidity_check.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/independent_fence_check.py|independent_fence_check.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/main.py|main.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/mingap_ceiling_check.py|mingap_ceiling_check.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/ra_next_rung/_index|ra_next_rung/]]: The (R-a) next-rung battery for the mechanical-pad Z-exposure lead, structurally disjoint from both attack legs: indep_cf.py identifies the rung by running the continued fraction of an exact power-comparison interval, indep_z.py rebuilds the Theorem-Z machinery by rotation coding and Beatty brackets, ceiling_law_derived.py derives the per-rung ceiling law as a lemma, and plateau_zero_row.py proves the defect staircase's zero row for every rung; their outputs sit beside them.

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/wall_squeeze_probe.py|wall_squeeze_probe.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/z_bisections.py|z_bisections.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/z_extension.py|z_extension.py]]: ...

***

Run from this directory:

```sh
python3 main.py
```

Standard library/_index.md only; exact integer arithmetic in every leg; exit 0
with `all mechanical_pad_z_exposure legs passed` = green. The final leg
recomputes the mechanical word to length 53000 and the full phase-defect
curves at the plateau edges — minutes-scale, the heavy leg.

**Legs (invocations pinned in `main.py` — the arguments are
load-bearing; defaults differ):**

1. `band_rigidity_check.py --length 1200 --intercepts 30` — the band
   rigidity behind L320(c)'s citation: 30 intercepts sweeping (1/3, 1]
   × 1200 steps, 0 positions with both letters legal, 0 with neither,
   0 words leaving the band; the a(0) = 1 word is letter-for-letter the
   canonical mechanical prefix; runs bounded by 2; free positions first
   appear when the band widens past 3.
2. `mingap_ceiling_check.py` — the MIN-GAP ceiling
   A(N)/min A(j) <= x_N: 7,200 positions over 12 pseudorandom 80-bit
   orbits (fixed rng seed), no violation, ~a third within a factor 2 of
   the ceiling.
3. `wall_squeeze_probe.py --slow-stages 4` — W1 the graded altitude
   bound; W2a the F-D kill floors on the fast witness (4.8 → 1793.2,
   unbounded); W2b the slow witness passing with orders of margin; W3
   the Z-exposure of the slow pad at the certified b0 = 1000 cell; W3b
   the pad multiplier band. Imports construction helpers from
   `independent_fence_check.py` (self-contained, stdlib only).
4. `z_bisections.py` (imports `z_extension.py`) — the exact ceilings:
   prefix window at rung (1054,665) fires at b0 = 11849 and fails at
   11850; shifted window fires at b0 = 24739 and fails at 24740; rung
   (84,53) plateau end 568 with exact ceiling 208; the slow-witness
   exclusion threshold 2^24699. `z_extension.py` carries the fidelity
   gate: its reimplementation (from L261's `_proof.md` definitions, not
   its evidence code) reproduces L261's committed Theorem-Z kill table
   exactly before any extension row is trusted.
