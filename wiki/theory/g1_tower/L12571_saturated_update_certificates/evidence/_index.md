---
name: theory/g1_tower/L12571_saturated_update_certificates/evidence
title: Executable evidence
desc: "Exact replay of full integral quadratic witnesses and restricted-family certificates."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T22:42:40Z
---

# Executable evidence

[[theory/g1_tower/L12571_saturated_update_certificates/_index|..]]

[[theory/g1_tower/L12571_saturated_update_certificates/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L12571_saturated_update_certificates/evidence/main.py`.
Python integers and Fraction plus python-flint exact HNF/rank are required.
The default and --quick both check the complete finite domain stated in the
proof. Expected runtime is under two minutes and memory below 4 GiB.
`basis.json` keeps final determinant rows; their exploratory trace is not
needed because complete polynomial determinants are recomputed.
`saturation.json`, `indices.json`, `products.json`, `updates.json`,
`pools.json` and `head_control.json` hold all claimed exact vectors.
The fixed source input and positive weights reproduce the numerical inputs
of L12557 and L12563; all are rechecked here. Integer-kernel reconstruction
certifies the entire factor fibers and the four index comparisons. Explicit
unit-head lifts certify the full image Z^2. Native caps, all contact rows,
complete content, point images and original-source factors are retained.
Rational residual ranks and primitive content certify the fixed-pool
obstructions. Decimal displays and searches are not premises. All obligations
use Checker and remain active under Python -O. Passing these checks is not
independent mathematical review and provides no cofinal H1 estimate.
