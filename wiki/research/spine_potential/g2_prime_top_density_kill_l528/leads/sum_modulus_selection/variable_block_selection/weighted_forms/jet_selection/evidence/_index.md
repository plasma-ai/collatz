---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/jet_selection/evidence
title: Exact frame, jet, and interpolation-cost evidence
desc: |
  Checks additional numerator rows, short-frame budgets, Hasse-jet
  normalization, banded multiplication and division, and a primitive
  single-pivot cost family with its cheap shifted-generator repair.
tags: []
sources: []
created: 2026-10-21T07:59:01Z
updated: 2026-10-21T07:59:01Z
---

# Exact frame, jet, and interpolation-cost evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/jet_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/jet_selection/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/jet_selection/evidence/main.py
```

The default checks use integer and rational arithmetic and exact FLINT
polynomials with one thread. Runtime is below a minute. No files are
written. Helpers are imported by path from the neighboring public
`module_saturation/evidence/main.py` and its declared
`root_division/evidence/main.py` dependency. There is no private input,
cached success, or external theorem premise.

Coverage is the frame count and budget inequalities for 9<=r<=1024,
1<=h<r/8; exact extra numerator rows at r=15,31,63 on constant-zero,
constant-one, and `eta_k=(k*k+floor(k/3)) mod2` prefixes; and
one-event controls for every 1<=e<r/8 at those three r values. The
last controls check frame jet rank, every joint division, the exact
Hasse-jet scaling and banded multiplication, and reject omission of
the power of 729, omission of the factorial, and extension of root
agreement to an extra jet.

The interpolation family uses h=8,16,32,64,128, r=2h+5, s=3h+8,
and the explicit two polynomials and pivot formulas in the owning
page. It checks actual denominator clearing, polynomial coprimality,
the C-squared determinant defect, centered integral coordinates,
scalar content, admissible degrees and order, the named r=69 failure,
and the cheap repair using the other shifted generators. A small
literal positive cylinder and direct rational convolution check the
source origin and anchor conventions. All required inputs are these
literal formulas, retained in the driver and mathematical page.

`--quick` reduces the frame range to r<=128, omits the r=63 jet
and row controls, and keeps h=8,32. It retains the r=69 cost witness
and every type of wrong-relation check.

These controls do not verify a universal height bound. The deliberately
defective modules are not the actual all-bounded spans; the latter have
a centered norm-one full basis on the one-event prefixes. The source
family is not one infinite positive realizer. The unbounded frame,
first-useful-jet and cost-growth arguments are in the owning page.
