---
name: theory/g1_tower/L10559_proportional_gap_projected_polynomial_lift/_proof
desc: "Degree-five joint interpolation retains the projected source and has a paid original-metric lift at one order."
tags: []
sources: []
created: 2026-10-29T02:00:00Z
updated: 2026-10-29T02:00:00Z
---

# theory/g1_tower/L10559_proportional_gap_projected_polynomial_lift/_proof

[[theory/g1_tower/L10559_proportional_gap_projected_polynomial_lift/_index|Claim and standing]]

***

The module and original source conventions are those of L10554 and L10557. All assertions below are finite.

## Joint polynomial repair in the projected source

The full integral coefficient module is reused, retaining every prime and
the A term. Its evaluation is now composed with

    (A,B0,B1) -> (A, a^-10 B0+2^-10 A-2^-10 B1).

At a3,h6, `evidence/util/scalar_joint.py` gives:

| degree | coefficient rank | evaluated rank | index of N_AC intersect J_AC in N_AC |
| --- | ---: | ---: | --- |
| 4 | 100 | 40 | 2^75 |
| 5 | 160 | 40 | 1 |

These are full integral images, not separate line saturations. Degree4's
full-source index had an additional 3^40 factor; it vanishes under the
output projection. The remaining two-index is real. Degree5 retains the
entire original source pair image. At degree5 the exact evaluation kernel
has rank120 and is primitive, as the zero rows of a verified unimodular
LLL transformation of the complete evaluation matrix. In coefficient space
the reduced kernel basis gives

    kappa_projected^2=(120^2/4) max_i ||kernel_row_i||_2^2,
    log2 kappa_projected approximately96.89097.

Rounding an integral preimage around the minimum real one with this kernel
basis retains precisely the same source pair. An explicit evaluated basis
lift was a poor norm supplier: its original-Q35 operator logarithm is
2919.57, or2147.57 after dividing coefficients by2^Xmin. This is a failure
of that chosen section, not of the complete module or the minimum real lift.

Repair: L10554's finite full-source real inverse has norm<=2^12 at
a3,h6,D5. The elementary section

    (A,C) -> (A, a^10 C-beta^10 A, 0)

has squared operator norm at most1+beta^20+a^20<2^32. The exact check
the `joint` evidence selection pays the original-Q35-to-physical-pair squared
operator trace and verifies it is less than2^1558. Therefore the projected
minimum real coefficient lift has norm at most2^807||v||_Q35. Rounding gives

    ||f_integer||_coeff <=2^807||v||_Q35+kappa_projected,

with the SAME original source pair. The normalized coefficient loss is
807-Xmin=35 bits at h6, distinct from the rank55 2^789 factor. This statement
consumes the held finite inverse bound explicitly; the composition check verifies
the two composition factors and does not purport to replay that inverse.

The finite image and kernel tests do not prove cofinal containment,
cofinal covering or SHAPE2. The general real inverse of L10556 has degree2r
and an unpaid arithmetic denominator. Nothing here discards that denominator.
