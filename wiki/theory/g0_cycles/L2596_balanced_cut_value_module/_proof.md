---
name: theory/g0_cycles/L2596_balanced_cut_value_module/_proof
desc: Primitive numerator reduction, the balanced value module, and its shifted-gcd and exponent-gcd identities.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:30:00Z
---

# theory/g0_cycles/L2596_balanced_cut_value_module/_proof

***

All indices are cyclic. Write E=sum e_i and S_j=sum_(i<j)e_i.
Composition gives

    n_0=sum_(j=0)^(K-1) 3^(K-1-j)*2^S_j,
    2^e_i*n_(i+1)=3*n_i+D,       D=2^E-3^K>0.

The same formula at each cyclic rotation gives positive odd n_i
prime to three. Thus D and g=gcd(n_0,D) are prime to six. The rows
propagate gcd(n_i,D) unchanged, since two and three are units modulo
D. A common divisor of all n_i divides D by any row. Consequently
g=gcd_i n_i. The reduced numerators z_i=n_i/g and denominator q=D/g
satisfy

    2^e_i*z_(i+1)=3*z_i+q,
    gcd_i z_i=1,       gcd(z_i,q)=1.

The values are nonconstant: equal positive values would force every
exponent to be equal. Therefore b=gcd_i(z_i-z_0)>0. A balanced
integer form is an integer combination of the differences
(z_i-z_0)/q. Bezout on those differences shows that its value module
is exactly (b/q)Z.

For a nonzero rational r, its core is the absolute value after
removing its complete powers of two and three. Since q is prime to
six, C(bk/q)=C(b)*C(k)/q. This is at least C(b)/q, and a Bezout
vector attaining b/q proves attainment. For raw numerators the
minimum numerator core is g*C(b), because g is prime to six.

Modulo b, every z_i equals z_0. Any common divisor of b and z_0
would divide all z_i, so gcd(b,z_0)=1. An exponent-one row gives
q=-z_0 modulo b, hence gcd(b,q)=1. Reducing any other row gives

    b divides (2^e_i-2)*q,
    b divides 2^e_i-2.

The Euclidean identity gcd(2^a-1,2^c-1)=2^gcd(a,c)-1 follows by
reducing the larger exponent modulo the smaller; iterating it yields
gcd_i(2^e_i-2)=2*(2^delta-1). Thus b divides that number. All z_i
are odd, so b is even; the displayed bound has exactly one factor
two, so v_2(b)=1.

The exponent-one row also shows b divides every z_i+q. Conversely
any divisor of all z_i+q divides every difference z_i-z_0. This proves
b=gcd_i(z_i+q). If delta=1, b=2; if delta=2, b is 2 or 6. Both
cases give C(b)=1.

For (1,1,1,4), direct composition gives

    D=47,       (n_0,n_1,n_2,n_3)=(65,121,205,331),
    g=1,        b=gcd(56,140,266)=14.

The unrestricted module is (1/47)Z, whereas the balanced module is
(14/47)Z and its minimum core is 7/47. Also
2*y_2-y_0-y_1=224/47 has this core. Its positivity follows from
y_2>y_1>y_0, so automatic nonvanishing is not limited to two-vertex
forms.

Every closed positive unit source whose values all exceed one has
an exponent-one row: otherwise (3*y+1)/4<y at every step. It has
a larger exponent because D>0 excludes the all-one word. Thus the
module hypotheses cover that domain, but the bound on b alone does
not establish C(b)<q for arbitrary delta. At q=1 no nonzero integer
cut can have subunit core.
