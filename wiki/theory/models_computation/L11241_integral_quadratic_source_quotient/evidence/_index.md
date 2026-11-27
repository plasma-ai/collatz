---
name: theory/models_computation/L11241_integral_quadratic_source_quotient/evidence
title: "Exact integral quadratic quotient evidence"
desc: "Symbolic lowering and compression, full primitive product refunds, exact image-index failures and finite mixed-kernel rows through J=64."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:31:27Z
---

# Exact integral quadratic quotient evidence

[[theory/models_computation/L11241_integral_quadratic_source_quotient/_index|..]]

[[theory/models_computation/L11241_integral_quadratic_source_quotient/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L11241_integral_quadratic_source_quotient/evidence/main.py`.
Expected runtime is under two minutes, single-threaded. There is no quick
mode. Every check remains active with Python assertions disabled.

The checker expands z^(2D)Q(phi) as A(z)F^2+B(z)F+C(z) in two
formal indeterminates. It compares the complete polynomial triple
before and after compression, then checks source lowering, norm costs
and the toric/Hankel determinant identity. This covers all 119 nonzero
binary prefixes of lengths two through six and 357 deterministic
integer combinations of the full leading-cancellation basis. Later
letters for the determinant tests use the stated seed in the helper.

`assets/product_words.json` gives seven full words. Their 14 affine
product rows factor integrally and have exactly the primitive original
pair of the remaining linear factor. Each constant factor's conductor
and every original denominator is checked.

The affine-image lattice computation covers every guarded binary word
at J=1,2,3 (708 cases) and 80 further guarded words at each of
J=4,5,6,8,12, generated from the fixed seed in `main.py`. It finds
42 extra-index cases among all 1108. The entire lattice for 0110110
is recomputed, including its index four beyond the necessary native
congruence. The checks use Hermite normal form with unimodular
transformation to obtain the saturated integer kernel.

`assets/reduced_rows.json` retains every coefficient of the displayed
nonzero affine-image rows on 15 cases: random binary words and the
fixed ceiling-3/2 source7 at J=2,4,8,16,32,64, plus period-defect
words at J=16,32,64. Every supplied original and endpoint, formal
contact, linearization, coefficient norm, primitive pair, full content
and precision is recomputed. At J<=8 the reduced integral image is
also compared with the full quadratic lattice. The J=4 ceiling-3/2
case has singular H_J and is explicitly outside that rank hypothesis;
its direct identities are still tested.

The original-zero rows at source7 are retained alongside the useful
row. The test distinguishes a nonzero polynomial from nonzero actual
evaluation. The native examples have different finite originals and
do not prove a cofinal useful-height bound. The retained norms are
attained witness norms, not shortest-vector values.

`util/quadratic.py` uses the exact general helpers retained with
[[theory/models_computation/L11240_homogeneous_source_images/_index|L11240's finite contact construction]].
All inputs are durable corpus files. No cached success report or
scratch file is read, and no independent verification tier is claimed.
