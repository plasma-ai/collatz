---
name: theory/g0_cycles/L2702_signed_u_path_encoding/_proof
desc: "Telescoping physical exponents and uniqueness of the antiperiodic signed solution give the graph encoding."
tags: []
sources: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# theory/g0_cycles/L2702_signed_u_path_encoding/_proof

***

For a path with initial height h, telescoping gives

```text
sum e=a+h, sum e'=a-h, e'_i-e_i=h_(i+1)-h_i.
```

Hence the concatenated word has total 2a and its actual first height is
h. The height recurrence shows that every subsequent height agrees with
the path, ending at -h. Its second half is the negative of the first.

The affine physical map of the concatenated word has slope
3^(2t)/2^(2a)<1 and positive intercept. Its unique fixed point is
rho(word)/(2^(2a)-3^(2t))>0. All its phases are positive and have odd
reduced numerator and denominator: every rotated rho is odd and the
denominator is odd. Thus the displayed exponents are exact rational
2-adic valuations, not merely exponents in a formal affine identity.

The actual signed coordinate of this rational source obeys

```text
2^alpha_i U_(i+1)=3U_i+2^ell_i-2^r_i,
U_t=-U_0.
```

The prescribed integer path obeys the same equations. The difference
delta of two solutions would satisfy both
delta_t=(3^t/2^a)delta_0 and delta_t=-delta_0. Therefore delta_0=0 and
the solutions agree everywhere. The second half is antiperiodic too,
so the entire source U is integral.

Conversely take a primitive rational source with full U and define its
actual h, ell, r and alpha. If h_(i+1)>=0, then alpha=e+ell_i>=e;
if h_(i+1)<0, then alpha=e'+r_i>=e'. Thus alpha is positive in both
cases. The displayed
edge recurrence and physical reconstruction then hold.

For completeness, U cannot vanish in a primitive source. If the two
scaled phases coincide, their rational 2-adic valuations force h=0;
the two physical phases coincide, contradicting primitivity. Since their
reduced denominators are odd, the integral U is odd when h is nonzero
and even when h=0. Thus every vertex belongs to the stated graph and
the path ends at (-h,-u).

This proves the unbounded encoding only. A finite height or U restriction,
a return-alphabet restriction, and global leastness require additional
arguments. Constructed words must be checked separately for primitivity
and nonconstant absolute height.
