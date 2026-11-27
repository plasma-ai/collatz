---
name: theory/g0_cycles/L2585_repeated_equal_gain_blocks/_proof
desc: Carry injectivity and a strict size bound contradict the divisibility forced by a repeated-pair fixed point.
tags: []
sources: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# theory/g0_cycles/L2585_repeated_equal_gain_blocks/_proof

***

Put R=2^e, T=3^l. For B=(a_0,...,a_(l-1)), let
S_j=sum_(i<j)a_i and C_B=sum_(j<l)3^(l-1-j)2^S_j. Its map is
(Tx+cC_B)/R. Since R!=T, composing r copies of A followed by r
copies of B and solving the fixed-point equation gives

    x=c(T^r C_A+R^r C_B)/[(R-T)(R^r+T^r)].

An integer x would therefore imply R^r+T^r divides
c(T^r C_A+R^r C_B). Modulo that factor R^r=-T^r, and T is
coprime to the factor. Hence

    R^r+T^r divides c(C_A-C_B).

The carries are distinct. At fixed l,e they determine the word:
for l>=2, C_B=3^(l-1)+2^a_0 C_tail, where C_tail is odd.
Thus v2(C_B-3^(l-1)) recovers a_0. Iterate on the tail, and
recover the final exponent from the fixed total. For l=1 there
are no distinct words with equal total, so that case is vacuous.

Since all exponents are positive, S_j<=e-(l-j). Therefore

    0<C_B <= R sum_(t=1..l) 3^(t-1)/2^t
           =R((3/2)^l-1)<RT.

Consequently

    0<abs(C_A-C_B)<RT<R^2+T^2<=R^r+T^r.

For abs(c)=1 this contradicts the required divisibility. This proves
the statement for both forcing signs and all integer fixed points.

The bound is unit-sensitive. For A=(1,2,2), B=(2,2,1), r=2,
the factor is 32^2+27^2=1753 and the carry difference is -14.
The rational unit cycle has denominator 1753; its offset-1753
integer clearing satisfies the divisibility. Replacing a literal
unit by an arbitrary odd offset would make the stated exclusion false.
