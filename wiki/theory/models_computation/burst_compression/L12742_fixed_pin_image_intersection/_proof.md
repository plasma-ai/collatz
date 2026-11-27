---
name: theory/models_computation/burst_compression/L12742_fixed_pin_image_intersection/_proof
title: "Exact intersection of the original image with a fixed rational pin \u2014 argument"
desc: "Exact argument, qualifications and finite evidence for the stated proposition."
tags: []
sources: []
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T01:34:00Z
---

# Exact intersection of the original image with a fixed rational pin — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|the complete profile conventions]].

Write the row HNF basis as (a,d),(0,c). For s(u,v) to lie in the
image, first a must divide s u. With g=gcd(a,u), write s=(a/g)j.
The second coordinate then requires

    c divides j(a v-u d)/g.

This proves the exact generator formula. Every nonzero image on the
pin is an integer multiple of s_pin(u,v), so its largest absolute
coordinate is at least s_pin max(|u|,|v|). The direct evaluated real
price of L12738 proves the lower bound on F. A lower bound needs no
assumption that the image generator has an affordable integral preimage.

The right-edge order-four test constructs both the full pin kernel and
the full original image HNF. Their image generators agree exactly.
The rational lower bound exceeds 2^1384 and exceeds the first-supplier
bound of L12741 by an exact integer-power comparison. A retained nonzero
pin row has Q(z)!=0, so the common-root contraction cannot divide it.
The test is not a minimum inferred from a reduction search.

No uniform bound on this generator for one actual fixed positive source
is proved. The hard case must retain that source's prefix congruences;
regarding the pin as a generic independent rational would be circular.
