---
name: theory/models_computation/L9620_unit_return_interpolation/_refutation
title: "Argument for L9620"
desc: "ordinary unit return rows need not interpolate monotonically."
tags: []
sources: []
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:05:08Z
---

# Argument for L9620

***

For a type(p,k) word with numerator S, its parity seed is
r=-S*(3^k)^(-1) modulo 2^p. The following are positive native unit
prefixes; the evidence checks every parity, not only the endpoints.

For(p,k)=(8,5), the consecutive seeds248 and 249 give

    248 --00011111--> 242,
    249 --10110110--> 238.

The phases before the final endpoint are, respectively,

    248,124,62,31,47,71,107,161;
    249,374,187,281,422,211,317,476.

The endpoint order reverses. For(p,k)=(5,3),

    25 --10110--> 22,
    28 --00111--> 26.

Their before-endpoint phases are25,38,19,29,44 and 28,14,7,11,17.
The endpoint difference4 exceeds the seed difference3. Thus monotonicity
and nonexpansion both fail in the stated generality.

These are ordinary unit prefixes, not closed cycles. They refute a
forcing proof that imports either generic return-row property. A special
interpolation theorem using all phases of a single closed unit source
would be a different, still unproved input.
