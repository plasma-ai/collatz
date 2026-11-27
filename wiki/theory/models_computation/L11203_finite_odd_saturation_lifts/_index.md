---
name: theory/models_computation/L11203_finite_odd_saturation_lifts
title: "Finite complete odd-saturation lifts and their contact"
desc: "Twelve corrected images yield thirty-six fully reconstructed primitive pairs; right-pivot indices overstate source contact."
tags: []
sources: []
id: L11203
statement: |
  For n=2,4,6,8, d=ceil(5n/3), J=floor(12n/5), take the actual complete
  paired source with both left and right pivot corrections, and the
  fixed-1895 profile control with the left correction. The twelve compact
  inputs in the shared assets/odd_saturation.json replay complete
  odd-saturation bases and explicit integral corrected-kernel lifts of
  both Gauss rows and one ternary-guarded combination. For the actual
  left image the (kappa, first valuation/height, second valuation/height)
  are (2227,2229/1113,2227/1115), (8215,8213/4106,8215/4108),
  (17867,17868/8934,17866/8933), (32488,32488/16244,32490/16244).
  The guarded margins are respectively 1112,4107,8934,16243.
  All these actual Gauss pairs have |a|>1 and gcd(a,b)=1.
  For the actual right image (index precision, source contact) is
  (2459,2343),(8780,8557),(18921,18602),(34535,34132).
  Each fixed-1895 left image gives one primitive zero pair proportional
  to (1,-1895); its second and guarded pairs have margin 10.
  Height is bit_length(max(|a|,|b|)), after all individual content.
status: proved
tier: 0
depends_on: [L11184, L11198, L11201, L11202]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:07:08Z
---

# Finite complete odd-saturation lifts and their contact

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11203_finite_odd_saturation_lifts/_proof|_proof]]: Twelve corrected images yield thirty-six fully reconstructed primitive pairs; right-pivot indices overstate source contact.

***

**Standing.** Author-recorded, tier 0; no independent whole-statement review.

This is a finite exact computational claim. Its [replay argument](_proof.md)
uses [[theory/models_computation/L11184_positive_integer_profile_control/_index|the fixed-original profile]],
[[theory/models_computation/L11198_paired_quadratic_conductor/_index|complete grouped heads and conductor]],
[[theory/models_computation/L11201_left_image_odd_saturation/_index|explicit odd saturation]], and
[[theory/models_computation/L11202_binary_image_useful_consumer/_index|the reduced-basis consumer]].
The large finite margins do not imply growth at unbounded precision.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part odd_saturation
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part image_controls
```

## Roadmap

The finite lifts are complete. The right-pivot inequality
sigma<kappa is an exact counterexample to treating image index as
source precision without a source congruence check. The
[[research/models_computation/source_arithmetic_tools/mahler/refunded_images|uniform useful-height supplier]]
remains open.
