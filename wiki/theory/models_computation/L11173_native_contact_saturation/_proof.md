---
name: theory/models_computation/L11173_native_contact_saturation/_proof
title: "Full-width contact saturation: proof"
desc: "An explicit odd-denominator construction preserves every primitive original congruence."
tags: []
sources: []
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T06:00:00Z
---

# Full-width contact saturation: proof

Use the complete identities (N1) and the primitive price (N5) of [[theory/models_computation/L11171_native_source_modules/_index|L11171]].

There is a precise obstruction to dropping the low-degree/weight restriction.
Let m>=2, use either representation through m, and allow deg A,deg P<=m-1
with A*E_m-P=0 modulo X^m. Suppose some x_j is odd for1<=j<m.
Among pairs with odd original affine content, their primitive projections
are exactly all primitive integer(u,v) with2^m dividing u*x0+v. The
forward inclusion is(N5); an even content could reduce its precision, so
it is excluded from this exact unchanged-precision assertion.

For the constructive inclusion put q=(u*x0+v)/2^m, i=m-j and
Delta=z_j-2^i*z_m. It is a unit in Z_(2), since z_j is odd there. Set

```text
t=(q-u*z_m)/Delta,
A(X)=u-2^i*t+t*X^i,
P(X)=(A*E_m) modulo X^m.                              (N7)
```

All coefficients have odd denominators. Direct convolution and(N1) give
A(2)=u and x0*A(2)+P(2)=2^m*q, hence P(2)=v. Clear all coefficients
by one odd D. The resulting original pair is(Du,Dv), whose full content
is exactly D because(u,v) is primitive; removing it preserves precision m.
This is a complete construction, not an unbounded-search assertion.

In particular, whenever2^m>x0, choose(u,v)=(1,2^m-x0). Its nonzero
original value and its original triangle bill are exactly2^m. Such equality
rows can occur for every one of the control maps. Their existence does not
force a strict inequality or consume forbidden-orbit information. It also
does not bound the weighted polynomial coefficients in(N7). The surviving
repair must retain a restrictive degree, useful weighted height, or an
additional native property. It cannot infer progress solely from reaching
the full-width primitive arithmetic boundary.
