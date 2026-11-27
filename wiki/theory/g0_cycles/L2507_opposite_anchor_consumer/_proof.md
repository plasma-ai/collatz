---
name: theory/g0_cycles/L2507_opposite_anchor_consumer/_proof
desc: >-
  Argument and exact scope for L2507.
tags: []
sources: []
created: 2026-10-27T17:23:50Z
updated: 2026-10-27T17:23:50Z
---

# theory/g0_cycles/L2507_opposite_anchor_consumer/_proof

***

The polynomial F_+ is Eisenstein at three. The reciprocal of F_- is
3-QX^(K-1), also Eisenstein at three. Both are irreducible over
the rationals, and each has a positive real root. For any nonzero
nonnegative a, P_a is positive at a positive real argument. Its
degree is at most K-1, so it cannot have a common factor with F_+
or F_-. This proves both resultants are nonzero, including K=2.

The same cyclic equations give D*x_0=P_f(3). Under stabilization,
L2494 gives x'=2^t*x-u with integral u. Therefore

```text
P_(h_t)(3)=2^t*P_f(3)-D*u_0,
```

and g divides P_a(3) for a=f or h_t. The polynomial evaluations are
F_0(3)=-D, F_+(3)=-3D and F_-(3)=-D. The integer Sylvester
adjugate identity expresses each resultant as an integer-polynomial
combination of its two input polynomials. Evaluation at three proves
that g divides the entire resultant, not merely its radical.
Since gcd(D,6)=1, taking the core removes no factor of g.

The gcds in the statement include a nonzero original anchor and so
are positive, even when neutral terms vanish. Stabilization of nonzero
nonnegative forcing cannot end at zero: a last firing would add three
to its receiving coordinate, and no firing leaves a nonzero input
unchanged at zero. The two stable anchors are therefore also nonzero.
If x is integral, D divides P_f(3), so g=D and each positive
certificate is a multiple of D. A strict upper bound below D would
therefore refute an integer source. It is a separate open supplier.
