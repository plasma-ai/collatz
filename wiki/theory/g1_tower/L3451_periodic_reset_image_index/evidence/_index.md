---
name: theory/g1_tower/L3451_periodic_reset_image_index/evidence
desc: Exact finite specializations of the full periodic-prefix kernel, image, content and lift formulas.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3451_periodic_reset_image_index/evidence

[[theory/g1_tower/L3451_periodic_reset_image_index/_index|..]]

[[theory/g1_tower/L3451_periodic_reset_image_index/evidence/main.py|main.py]]: ...

***

The entry point checks r=3,4,5,7,12,20 using exact integer/rational
arithmetic and python-flint. It independently constructs the first two
source blocks, checks both denominator/numerator formulas and every
contact equation, verifies full kernel rank and primitivity, and evaluates
the exact determinant. It checks the even-period empty raw residue class,
the complete original-bank gcd nine, the primitive root guard and height,
the coefficient lift height, and the full endpoint clocks and offset.
The conservative bound charging both the lift and odd index is an exact
integer inequality in every specialization.

No data file or external mathematical theorem is required. The all-order
argument is in the proof page; six finite checks do not prove its universal
quantifier. Exact common precision follows there from the cross-difference
and the arbitrary-continuation error floor. This is author evidence only.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3451_periodic_reset_image_index/evidence/main.py
```

This small replay normally finishes within a few seconds. Every failed
obligation exits nonzero even under `python -O`; no output file is needed.
