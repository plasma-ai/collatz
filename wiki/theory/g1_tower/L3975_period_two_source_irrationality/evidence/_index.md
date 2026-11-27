---
name: theory/g1_tower/L3975_period_two_source_irrationality/evidence
desc: Exact grouped sources, shifted operator boundaries, clean-window valuations, full primitive original polynomials and cyclic controls for L3975 and L3976.
tags: []
sources: []
created: 2026-10-28T20:19:31Z
updated: 2026-10-28T20:19:31Z
---

# theory/g1_tower/L3975_period_two_source_irrationality/evidence

[[theory/g1_tower/L3975_period_two_source_irrationality/_index|..]]

[[theory/g1_tower/L3975_period_two_source_irrationality/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3975_period_two_source_irrationality/evidence/main.py
```

The default reconstructs alternating-defect determinants of orders
2, 4, 6, 8 and 10; clean-window determinants at $(N,c,m)=(4,5,16)$,
$(8,17,64)$ and $(16,17,64)$; and finite-forcing operators with
two or four components at origins 0, 5 and 17, through level four
and relative index forty. The last clean-window case pays the complete
prefix before block seventeen. Expected runtime is under a few minutes,
depending on exact-arithmetic performance.

Every original polynomial is interpolated and checked at an extra point,
cleared by its least denominator, and divided by its full coefficient
gcd. Its exact source valuation is compared with the formula using
ordinary complete blocks at two precisions. Full coefficients, denominators
and gcds are emitted to ignored `output/certificates.json`. No cached
output is an input. The seed-seven zero and the signed and multiplier-five
cycles are checked using the retained L3968 helpers.
An identical complete polynomial at order four has valuation 1199 on the
zero-defect source and 1191 after the first defect at index eight; the
driver retains this source-stability counterexample in both modes.

`--quick` uses alternating orders 2 and 4 and the first two clean-window
cases, retaining all operator and cycle checks. Guards survive `python -O`.
Dependencies are the repository environment, python-flint, and the retained
complete-source helpers under L3969 and `source_arithmetic/evidence/util/`.

The checks are finite. The written proofs of
[[theory/g1_tower/L3975_period_two_source_irrationality/_index|L3975's alternating source]]
and [[theory/g1_tower/L3976_lacunary_defect_source_irrationality/_index|L3976's lacunary source]]
establish the infinite conclusions. This evidence neither proves L527 nor
estimates every direction of a source contact kernel.
