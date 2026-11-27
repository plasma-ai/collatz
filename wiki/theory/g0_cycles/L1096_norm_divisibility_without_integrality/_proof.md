---
name: theory/g0_cycles/L1096_norm_divisibility_without_integrality/_proof
title: "Norm divisibility does not recover integer closure: proof"
desc: "Proof of the stated claim, with its exact scope and inputs."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Norm divisibility does not recover integer closure: proof

***

Composition at the stated word gives rho=7553 and Delta=1631,
so the point is 1079/233 and is positive and nonintegral. Its itinerary
is actual by the rational-word argument in
[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090's proof]].

Dividing xi by 256=alpha^64 gives a word polynomial with
power-basis coefficients (2,4,2,8,2,2,4,1). This multiplication changes
the field norm only by a power of two. Its resultant with X^8-2,
after removing two and three, is 380023. The exact checker recomputes
this integer resultant and the complete rational itinerary.

The selected conductor root modulo 233 is G=122, satisfying G^8=2
and G^13=3. At this root the word polynomial is nonzero. At the
different root 111 of X^8-2 it vanishes. The norm aggregates these
different prime factors, whereas original closure uses the selected
root. No converse from norm divisibility to integrality follows.
