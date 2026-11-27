---
name: theory/models_computation/L5830_reset_cylinder_cover_obstruction/_proof
desc: "Membership in the packet closures and complete exclusion of every prefix of two eventual negative-cycle itineraries."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T12:45:00Z
---

# theory/models_computation/L5830_reset_cylinder_cover_obstruction/_proof

***

The powers of 9 are dense in 1+8 Z_2: modulo 2^d their order is 2^(d-3)
for d>=3, from $v_2(9^k-1)=3+v_2(k)$. Both q have binary valuation 2,
so $X_q=q-3+32\mathbb Z_2$. The two rational points have odd denominators
and the required residues, hence belong to these closures.

Direct rational branch replay gives

```text
x_60=-18919/6561: f=opouooooo sends x_60 to -3;
x_12=-661/243:   f=opoooo sends x_12 to -3.
```

Thereafter their literal 2-adic branch sequence is (ou) forever. The
propagated shadows of -3 after the two stems are respectively

$$-1727/512<-3,\qquad-113/32<-3.$$

Every earlier shadow has empty -1 head spectrum. The evidence recomputes
these finitely many exact dyadics with the complete denominator-descending
recurrence of
[[theory/models_computation/L5823_dyadic_reset_spectrum/_proof|the reset-head theorem]].
There is no chosen inverse-head length cutoff.

Starting below -3, each further ou sends the shadow z to (9z+3)/8<z,
and its intermediate o image is also below -3. No such shadow can have
an inverse head to -1. Indeed reversing such a head would give a formal
forward image of -1, whereas the first non-loop image is -3/4 and all later
formal images lie in [-3/4,infinity). The integer -1 itself is separate.
Thus no prefix of either complete itinerary admits a -1 head.

Each cylinder is clopen in its packet closure. A finite union omitting the
displayed point leaves a relative open neighborhood of it. Density of the
positive exponent orbit then supplies positive exponents outside that union.
This proves the claimed failure of finite reset covers. It does not show
that every actual positive exponent lacks a reset, and it does not extend
to cycle heads, actual reserve crossings or all unbounded recursive words.
