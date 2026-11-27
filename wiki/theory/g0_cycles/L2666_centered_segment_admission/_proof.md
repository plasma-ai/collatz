---
name: theory/g0_cycles/L2666_centered_segment_admission/_proof
desc: "Centered segment substitutions transfer integer admission with exact center denominators; scalar transport alone does not preserve source support."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2666_centered_segment_admission/_proof

***

For concatenation PQ, direct expansion gives

```text
sigma_c(PQ)=m^len(Q)*sigma_c(P)+2^sum(P)*sigma_c(Q).
```

Apply the common ratio to the concatenation starting at each segment
boundary. The cycle formula is x=b*rho_m(e)/D, which gives the asserted
affine boundary relation. For an integer center, the reduced denominator
of y divides q because x and cb are integers. Independently, its literal
cycle formula shows that its denominator divides E. Coprimality proves
integrality. The affine relation gives the exact divisibility criterion.
For c=a/t the same argument uses

```text
qt*y=pt*x+(q-p)*a*b.
```

An integral starting state propagates to rationals whose denominators are
powers of two. The literal cycle formula gives odd denominators dividing
E, so every phase is integral. Modulo two, each row then makes its current
state odd. Positivity follows from the positive numerators when b,D>0.

For injectivity, peel off the first letter using
rho_m(P)-m^(l-1)=2^e_0*rho_m(tail). The tail numerator is odd, so its
2-adic valuation recovers e_0. Repeat for the first l-1 letters; the
prescribed sum recovers the last. Length alone is insufficient: both
(1,2) and (1,3) have rho_3=5.

The [[research/g0_cycles/trace_integrality/segment_filters/centered_substitution|denominator and support counterexamples]]
show why the rational center's denominator and full source modes must be
retained. In particular e=(1,1,1,2,1,1,4), v=(1,1,1,1,1,1,5), b=1,
c=-2667/139 and p/q=2 give x=-17 and nonintegral y=-2059/139.
At b=-2465, the source (1,1,1,2,1,2,2,2) and target
(1,1,1,2,1,2,1,3) are positive integer cycles of decreasing rank but
rho_e(Y) has the common factor Y^2+4Y+8 with Y^8-2^12, whereas rho_v
has remainder -512. The scalar theorem therefore supplies no general
full-support conclusion.
