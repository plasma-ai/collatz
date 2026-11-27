---
name: theory/g1_tower/L3319_odd_unit_head_obstruction/_proof
desc: |
  Coupled residuals construct two exact dyadic values; a finite head cone
  and ordinary integer size force small legal heads to vanish at two thirds.
tags: []
sources: []
created: 2026-10-28T04:50:25Z
updated: 2026-10-28T04:50:25Z
---

# theory/g1_tower/L3319_odd_unit_head_obstruction/_proof

[[theory/g1_tower/L3319_odd_unit_head_obstruction/_index|..]]

***

## Two residuals and positive odd units

Start r_0=-27 and v_0=-1. Maintain negative odd integers r_j,v_j
with r_j=v_j-2 modulo four. Set s=j+7=p_(j+1)-p_j and let u0
be the least nonnegative residue of r_j-2^(s+1) modulo 2^(s+2).
It is positive and odd. Choose u_j from {u0,u0+2^(s+2)} and set

$$
 r_{j+1}=3^s\frac{r_j-u_j}{2^{s+1}},\qquad
 v_{j+1}=\frac{v_j-u_j}{2}.                         \tag{1}
$$

Both states are negative odd integers for either choice. Indeed the
first quotient is odd by the residue defining u0, while
u_j=r_j=v_j-2 modulo four makes the second quotient odd.
Changing the choice changes r_(j+1) by -2*3^s modulo four and
changes v_(j+1) by a multiple of four. Exactly one choice therefore
preserves r_(j+1)=v_(j+1)-2 modulo four. In particular u_0=741,
and 0<u_j<2^(s+3)=2^(j+10).

Put c_j=2^j u_j. Subtracting one term and using (1) proves inductively

$$
 -1-\sum_{i<j}c_i=2^jv_j,\qquad
 -27-\sum_{i<j}c_i\xi^{p_i}
       =\frac{2^{p_j+j}r_j}{3^{p_j}},\qquad \xi=2/3.       \tag{2}
$$

The residual orders are exactly j and p_j+j. They tend to infinity,
so (2) proves the two dyadic values. The coefficient bounds
2^j<=c_j<2^(2j+10), together with quadratic p_j, give real
radius exactly one. The terms 2^(2j+10)xi^p_j have successive
ratios 4xi^(j+7)<=4xi^7<1/2. Consequently

$$
 0<\Phi_{\mathbb R}(\xi)
 <\frac{1024}{1-4\xi^7}<2048.                         \tag{3}
$$

If Phi were rational over Q, its real analyticity at xi would rule
out a pole there. Its convergent dyadic power series would then
evaluate to the same ordinary rational value. This contradicts
the positive real value and negative dyadic value in (2).

The finite ordinary sums are 1+sum_(i<j)c_i=-2^jv_j. Already
1+c_0=742 differs from the clock-one value two. Thus this source
matches the limiting dyadic identity at one without satisfying
the literal cumulative-power identity.

## Positivity of a finite polynomial head

Write ||Q||_xi=sum_i |Q_i|xi^i. For any nonnegative formal series,
let M=Phi_D(xi)>0 and E=Phi_D(xi)-Phi_(D-m+1)(xi). If B=H+T,
deg H<m, ord T>=K>=m and A=[B Phi]_(<=D), then

$$
 |B(\xi)-H(\xi)|\le\|T\|_\xi,\qquad
 |A(\xi)-H(\xi)M|
      \le\|H\|_\xi E+\|T\|_\xi M.                  \tag{4}
$$

For the H contribution, expand sum_i H_i xi^i Phi_(D-i)(xi).
Each omitted terminal mass is at most E. Bound the truncated
T contribution by ||T||_xi M. This proves (4) without using
an infinite real tail. In particular both evaluations have the
same nonzero sign as H(xi) if

$$
 \|T\|_\xi+\|H\|_\xi E/M<|H(\xi)|.                \tag{5}
$$

## Explicit confinement for D at least 256

Use the constructed series. Fix D>=256 and the stated L,K,m.
Put q=max_i|B_i|, beta=log_2(3), alpha=beta-1. Suppose H(xi)
is nonzero. Its integer coefficients give
|H(xi)|>=3^(-(m-1)); also ||H||_xi<=3q and
||T||_xi<=3q xi^K. Since K>=D/5+1, m<=D/32 and
q<=2^(D/32),

$$
 \frac{\|T\|_\xi}{|H(\xi)|}
 \le q3^m\xi^K
 \le2^{((1+\beta)/32-\alpha/5)D}
 <2^{-7D/320}<1/4.                                \tag{6}
$$

Here beta>3/2 follows from 3^2>2^3, and
((1+beta)/32-alpha/5)=(37-27beta)/160<-7/320.

For a supported exponent p_j<=D, j<=sqrt(2D). Since D>=128,
2j<=D/4. Thus every coefficient of degree at most D is less
than 2^(D/4+10). There are at most m terms in the terminal band,
so E<=m 2^(D/4+10)xi^(D-m+1). As M>=c_0>=1,

$$
 \frac{\|H\|_\xi E}{M|H(\xi)|}
 \le q3^m m2^{D/4+10}\xi^{D-m+1}
 <m2^{10-5D/32}
 \le2^{10-D/8}<1/4.                               \tag{7}
$$

The exponent before the strict bound is at most
(40-30beta)D/32<-5D/32. The last step uses m<=2^m and
m<=D/32. Equations (6)-(7) prove (5). Orienting B by a sign
therefore gives B(xi)>0 and A(xi)>0.

Keep the fixed prefix f=Z^3 Phi and original bank Y=8. The integers

$$
 U=3^{D+3}B(\xi),\qquad V=8\,3^D A(\xi)
$$

are positive. Equation (2) gives f_2(xi)=-8. Because B Phi-A
has integral coefficients and formal order at least L,

$$
 v_2(8U+V)\ge L+3.                                 \tag{8}
$$

The complete coefficient price, retaining the prefix, satisfies

$$
 P=3^{D+3}(\|B\|_\xi+\xi^3\|A\|_\xi)
 <(81+24\cdot2048)q3^D<2^{16}q3^D.                 \tag{9}
$$

Thus 0<8U+V<=8P<2^(19+(beta+1/32)D). But beta<8/5
because 3^5<2^8, and
L+3-[19+(beta+1/32)D]>(27/160)D-16>0 for D>=256.
This contradicts (8). Therefore H(xi)=0, as claimed.

## Scope and controls

This is an obstruction to a specified source relaxation and head-height
argument. It does not assert low rank of the complete source or absence
of larger nonroot forms. It does not imply that every individual short
row is an exact root; it confines its head evaluation instead.

The constructed series retains the ordinary integer Y=8. For every
nonzero original-bank form, the ordinary size/divisor inequality
therefore holds independently of a lattice reduction. The seed-seven,
minus-sign and multiplier-five cyclic roots are retained in the exact
evidence. No transfer of this construction to an actual Collatz word
is made. Its free odd units, rather than the orbit's forced Mersenne
units and cumulative powers, are precisely its missing arithmetic.
