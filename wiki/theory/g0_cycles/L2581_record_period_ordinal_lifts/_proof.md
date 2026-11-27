---
name: theory/g0_cycles/L2581_record_period_ordinal_lifts/_proof
desc: Record inequalities determine order; integer cylinders preserve it but retain a nonzero metric defect.
tags: []
sources: []
created: 2026-10-27T09:07:01Z
updated: 2026-10-27T09:07:01Z
---

# theory/g0_cycles/L2581_record_period_ordinal_lifts/_proof

***

For a proper cyclic segment of length l and exponent total h, put
a=3^l/2^h. If a<1, the least dyadic power above 3^l is no larger
than 2^h. The record hypothesis therefore gives a<rho. Equality a=1
is impossible. Thus every proper segment has a>1 or a<rho.

Its affine equation is y_j=a y_i+b with b>0. If a>1, then y_j>y_i.
If a<rho, the complementary segment has multiplier rho/a>1 and a
positive affine constant, so y_i>y_j. For i<j in a chosen rotation,
a=A_j/A_i. Hence y_i<y_j exactly when A_i<A_j. This also proves
that all A_i are distinct. The argument is unchanged by rotating the
starting phase.

Write the prefix maps as f_i(x)=A_i x+B_i. The same exponent word
applied to the rational cycle has f_i(y_0)=y_i, so

    f_i(x)-y_i=A_i(x-y_0).

Since q is prime to six, the residue n_0*q^(-1) modulo L exists.
For x in that progression, qx-n_0=Lj. At every i<=K,

    q f_i(x)-n_i=3^i 2^(E+r+1-S_i) 3^s j,

where n_K=n_0 and S_K=E. The ordinary trajectory is integral and
odd throughout: the initial congruence modulo 2^(E+1) agrees with
the odd rational word cylinder, and after each division at least
one binary digit of oddness remains. Equivalently, induction on the
rows shows that the next value is odd and that its preceding row
has exactly the specified valuation. The displayed difference is
divisible by M, proving all the claimed residue matches.

As x tends to infinity in this progression, the rank order of the
f_i(x) is the rank order of their distinct leading coefficients A_i.
The finitely many comparisons and positivity conditions therefore
hold for all sufficiently large x. For 0<i<K the proper prefix has
A_i>1 or A_i<rho. Thus 1 and rho lie in the same gap among these
prefix coefficients. The affine values f_0(x) and f_K(x) have the
same rank relative to the remaining f_i(x), for all sufficiently
large x as well.

Finally f_K(x)=rho x+(1-rho)y_0. For x>y_0,

    x-f_K(x)=(1-rho)(x-y_0)
             =(D/q)2^(r+1)3^s j > 0.

This is an integer because q divides D. In particular the two
endpoints are not the same actual integer. Matching their rank and
residue has not supplied that equality.

Multiplication by q^(-1) permutes residues modulo M. Hence every
equal-arity cross-cut subset-sum congruence on the numerators n_i
also occurs on these ordinary integer values. But a positive
integer gap divisible by M is at least M. It cannot pass the real
window 0<S<M. This proves the claimed information-loss consequence.
For any finite list of smooth moduli, use their least common multiple.
An unbounded precision requirement or actual metric closure is outside
this consequence.

For a separated balanced tuple let S(x)=alpha x+beta, S*=S(y_0).
The order result gives alpha>0. If R=x-f_K(x), then

    S(x)=S*+alpha R/(1-rho).

The correction coefficient has the form integer/D. Removing this
term can make the result nonintegral even when every f_i(x) is an
ordinary integer. No integer core floor may be transferred to that
corrected value without an additional argument. At actual closure
R=0; the theorem supplies no strict bound on S* there.
