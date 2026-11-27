---
name: theory/spine_potential/paid_excursion/L11418_integer_suffix_conic_selection/_proof
title: "L11418: Proof"
desc: "Nonnegative weighted suffixes characterize primitive native conic filters and give a conditional height-rate consumer."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11418: Proof

***

Let phi=c(rho). Polynomial division gives

    c(x)=phi+(qx-p)sum_(j<K)(s_(j+1)/q)x^j.             (1)

This identity holds without a sign assumption. It proves necessity of
the suffix signs in any stated conic representation, as well as rational
sufficiency. To recover the primitive integer object, compute

    U_j=p U_(j+1)+c_j q^(K-j),
    U_0+(qx-p)sum_(j<K)q^j U_(j+1)x^j=q^K c(x).

The signs give U_0>0 and B_j>=0. Since c is primitive, the gcd of
the coefficients on the right is q^K. Any common divisor t of U_0
and the B_j therefore divides q^K. Dividing by t produces the claimed
integers and gcd(C,b)=1; their raw polynomial has coefficient gcd g.

Suppose qZ_(i+1)=pZ_i+(p-q)e_i holds in positive integers through
all h+K binary digits, and R_i(c)=sum c_j e_(i+j)=0 for i<h.
The coefficient identity implies Mb=C e_[0,h), so
[[theory/spine_potential/paid_excursion/L11414_native_positive_conic_certificate/_index|L11414 supplies the unchanged-source sign, divisibility and endpoint]]:

    gS_0=CZ_0+(p-q)sum b_j e_j>0,   q^h|S_0,
    S_0=(C/g)beta^h Z_h+((p-q)/g)beta^h a_h,
    1<=(Z_0+1)phi/q^h+min(delta(c),(p-q)a_h/g)/p^h,
    a_h=sum_(j<K)b_j e_(h+j), beta=q/p.

The last endpoint digit is included. If M=||c||_infinity, then

    phi<=M(rho^(K+1)-1)/(rho-1), delta(c)<=(K+1)M.

Under the stated rates the first upper term tends to zero. The second
does too, because tau<log q<log p. The same constant Z_0 is essential.
This conditional consumer supplies no existence or height estimate.

Positive phi alone does not give the suffix signs. For p/q=9/8,
the fully admitted word110 from v_0=63 has states63,71,80,90.
The h1 vector c=(3,-3,1) kills its digit row and has phi=57/64>0,
but s_1=-15/8. Neither orientation is a native positive filter.

For kappa=2,tau=0 the parameter condition is p^2<q^3. It holds
for the three specified native-three instances and fails for native five
(25,8) and the positive infinite binary3/2 ceiling control. A rational
source loses integer divisibility, a 2-adic source loses the positive real
bound, and a reflected negative source can lose S_0>0.
