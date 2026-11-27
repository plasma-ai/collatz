---
name: theory/spine_potential/L8961_half_descent_ancestry_tail/_proof
desc: "A one-visit reset-band inventory bounds every omitted original ancestor by its full-path carry price."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8961_half_descent_ancestry_tail/_proof

***

Each completed reset halves its positive source. A fixed original m
can therefore visit B_k at most once among its reset sources, including
its time-zero source. If that visit is to n after ordinary time d,
positive affine carry gives lambda_d(m)<=n/m<2^(k+1)/m.

The nonnegative ancestry expansion of L8953 consequently yields

```text
sum_(n in B_k)(b-b_M)(n)f(n)
 <=sup_(B_k)f *2^(s(k+1)) sum_(m>M)v(m)m^(-s).
```

No visit is included for an uncompleted reset. The inequality does not
assume that every omitted source eventually visits any lower band.

Put a(m)=2^v_3(m+1). Divisor counting gives
sum_(m<=X)a(m)<=2X+1. On an integer dyadic interval [R,2R),
its a-mass is at most 4R. Since
v(m)m^(-s)<=a(m)m^(-1-2s), that interval contributes at most
4R^(-2s). Summing the dyadic intervals starting at the positive integer
M bounds sum_(m>M)v(m)m^(-s) by
4 M^(-2s)/(1-2^(-2s)), as claimed. Including m=M only enlarges this
upper bound.

The test function must be bounded on the fixed band. A computational
use with a whole head cost must first establish all those finite heads
and a valid maximum bound. Applying the inequality with an unproved
finite maximum would be circular. The theorem does not by itself give
uniform-in-band or uniform-in-horizon late-cost control.
