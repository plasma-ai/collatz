---
name: theory/g0_cycles/L2590_closed_affine_antichains/_proof
desc: A constant exponent-two block gives distinct subset slopes on a negative affine line, with a short common residue interval.
tags: []
sources: []
created: 2026-10-27T14:56:00Z
updated: 2026-10-27T14:56:00Z
---

# theory/g0_cycles/L2590_closed_affine_antichains/_proof

***

The word has K=R+1 and E=2R+1, so gcd(K,E)=1. Its unique exponent
1 proves primitivity. Solving its affine closing equation gives

    y_0=(2*4^R-3^R)/(2*4^R-3^(R+1))>1.

Its denominator is positive and prime to six. Let x=y_1=(3y_0+1)/2.
Along the exponent-two block,

    y_(1+j)=1+(3/4)^j(x-1),  0<=j<=R,

where phase R+1 is phase zero. All values are greater than one, and
y_0 is the minimum. Since (3/4)^R<1/3 for R>=4, y_0<5/3 and x<3.

For each i in {2,...,R}, both adjacent exponents are 2. The outgoing
row gives y_i=1 modulo 8, and the incoming row gives y_i=1 modulo
3, hence y_i=1 modulo 24. Congruences here use rational denominators
prime to six, so they are well defined on the actual closed values.

The subset points are

    A_T=sum_(i in T)(3/4)^(i-1),  B_T=m-A_T.

Distinct subsets have distinct slopes: in a nonzero signed difference,
the largest index has uniquely least dyadic valuation and coefficient
+1 or -1, so the difference cannot vanish. Since B decreases strictly
with A, the points form an antichain for coordinatewise order.

The total excess of the available vertices over one is

    (x-1) sum_(j=1..R-1)(3/4)^j <3(x-1)<6.

Every m-subset sum lies between m and m plus this excess, and all have
residue m modulo 24. There are binomial(R-1,m) such sums. Taking a
middle layer gives exponential growth because the largest of the R
binomial coefficients is at least 2^(R-1)/R.

For two different subsets the form is (A_T-A_U)(x-1), so its only
zero is 1. In particular y_2-y_3 is positive and less than 24, has
the required divisibility, and cannot vanish on the domain x>1.

At R=24 and m=11 the class contains 1352078 points. Its total excess
is exactly 1686590423972088/562102664811869, which is less than 4.
The large antichain therefore blocks only the stated counting shortcut;
the admissible-domain repair resolves this family.
