---
name: theory/models_computation/L11170_native_correction_filters/_proof
title: "Native correction filters — proof"
desc: "Exact endpoint algebra preserves all coefficients and explains vanishing on the native control cycles."
tags: []
sources: []
created: 2026-10-29T03:09:42Z
updated: 2026-10-29T03:09:42Z
---

# Native correction filters — proof

The literal shortcut step gives
2^d x_(i+1)^d=x_i^d+F_(d,i), in either parity. After applying gamma
at shift j, multiply by2^d-1 and subtract2^d C_d. The result is
2^d N_(d,j+1)=N_(d,j). All endpoints and N_(d,j) are integers,
so iteration gives2^(dL)|N_(d,0). At j=0 the correction sum is
exactly C_d; the displayed bound is the triangle inequality with every
actual coefficient retained.

If x_(i+P)=x_i and P<=L, then N_(d,P)=N_(d,0), while the
propagation gives N_(d,0)=2^(dP)N_(d,P). Thus N_(d,0)=0. The
control periods are3,11,7,7 respectively for the3x-1 sources5,17
and5x+1 sources13,17. The result respects those cycles by vanishing,
not by discarding their sign or an endpoint.

## Degree-one original form

Fix the actual parity prefix e_i=x_i mod2. Write
x_i=(a^(o_i)n+b_i)/2^i, where o_i is the number of odd steps
before i and b_i is the complete integer offset obtained by iterating
that prefix from n=x_0. Put h_i=1-(a-1)e_i. At d=1,

```text
N_(1,0)=sum gamma_i(h_i*x_i-c*e_i).
```

Consequently2^T N_(1,0)=A n+B for the entire integer coefficients

```text
A=sum gamma_i h_i a^(o_i) 2^(T-i),
B=sum gamma_i[h_i b_i 2^(T-i)-c e_i 2^T].
```

After dividing by g=gcd(A,B)>0, the primitive value has guaranteed
dyadic precision T+L-v2(g), with the entire size price multiplied by
2^T/g. These coefficients are not treated as bounded or independent of
the source. A zero pair supplies no primitive form, and a nonzero pair
may still evaluate to zero.

For example, the retained source27 row at T=8,L=4 gives
(A,B)=(18855,23395), g=5 and value3771*27+4679=106496. Its
guaranteed divisor is2^12, smaller than the value. This is an exact
original-source form, not a contradiction.

**Verification.** Author proof. The finite checker reconstructs the
literal paths, correction moments, chosen rows and primitive pairs.
The actual growing coefficient matrix remains in the bound; no uniform
height or nonvanishing conclusion is inferred from the identity.
