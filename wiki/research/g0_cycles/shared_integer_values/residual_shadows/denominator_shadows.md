---
name: research/g0_cycles/shared_integer_values/residual_shadows/denominator_shadows
desc: >-
  An infinite family with unbounded full-power certificate surplus, and a strict bound for its single minus-three residual evaluation.
tags: []
sources: []
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# research/g0_cycles/shared_integer_values/residual_shadows/denominator_shadows

***

This proves the unbounded-surplus statement
[[theory/g0_cycles/L2513_unbounded_denominator_shadows/_index|L2513]]
and the fixed-family quantitative repair
[[theory/g0_cycles/L2515_fixed_lane_residual_bound/_index|L2515]],
at author standing. It consumes the exact factorization and source
height estimate of [[research/g0_cycles/shared_integer_values/residual_shadows/periodic_lanes|L2512's periodic-lane construction]].
The strict supplier C_pm0<D is not refuted.

## An entire denominator prime power absent from true content

First fix n=17,m=27,p=7,q=3*5^t with t>=1, and lanes i=1,j=15.
The mechanical base is

```text
(2,2,1,2,1,2,2,1,2,1,2,2,1,2,1,2,1).
A=3^17=129140163, B=2^27=134217728,
D_1=B-A=5077565=5*1015513.
```

Use U with its unique one at position six. Work modulo M=5^(t+1),
with a=-A,b=B,r=b/a. All inverses below are units modulo M.
Evaluate P_0,c_i,c_j at X=-3 and G_p,U_p at Y=a. Their values are

```text
P_0(-3)=100424773, c_i(-3)=-57395628, c_j(-3)=-50331648,
U_p(a)=b^6,
eta=-2(P_0 G_p+c_i U_p)/(c_j G_p(1-r)).
```

Since r=-1 modulo five and p is odd, G_p is a unit. Direct reduction
of the displayed coefficients gives eta=0 modulo five.

The unit u=B/A satisfies v_5(u-1)=1. Binomial expansion gives
v_5(u^k-1)=1+v_5(k): first prove the step k=5, iterate, and note
that raising to an exponent prime to five preserves the valuation.
Thus u has order 5^t modulo M and generates the entire group of
units congruent to one modulo five. There is a unique ell_0 modulo
5^t with u^ell_0=1-eta. If ell_0 is even add 5^t; otherwise leave
it. The resulting ell is odd and satisfies 0<ell<2*5^t<q.
Set V_0=V_ell=1, all other entries zero.

The word V has full period q: its weight two cannot be divisible
by a proper repetition count, which would be odd. U has period seven,
and gcd(7,q)=1, so the literal source is primitive. Since
v_5(u^q-1)=t+1 and q is odd,

```text
r^q=-1 modulo M,
G_q(a)/a^(q-1)=2/(1-r) modulo M,
V_q(a)/a^(q-1)=1+r^ell=eta modulo M.
```

Substitution in R=P_0G_pG_q+c_iU_pG_q+c_jV_qG_p proves
R(-3)=0 modulo M. At X=3, by contrast, G_q is zero modulo five,
G_p is a unit and V_q=2*A^(q-1) modulo five. Thus R(3) is a unit.
The same binomial valuation formula applied to D_l=B^l-A^l gives

```text
v_5(D)=t+1, v_5(H(3))=0, v_5(g)=0.
```

K=npq is odd, so F_+(-3)=-3D and F_-(-3)=-D. The congruence
P_f(-3)=0 modulo M permits polynomial division by X+3 modulo M.
Multiplicativity of the resultant then shows that M divides both
anchor resultants. The full-divisor consumer
[[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]]
also gives g dividing them. Since gcd(g,M)=1, h_0=f and B(f)=0,

```text
M*g divides C_pm0,
M*g divides gcd(D,C_pm0).
```

The exact base source has minimum greater than 108; inverse positivity
therefore gives min y>54 for every constructed source. The evidence
recomputes that base inequality from its seventeen rational values.
No constructed source is an integer cycle, since v_5(D)>v_5(g).

The logarithm is constructive: choose one of five possible lifts for
each base-five digit. At t=1,2,3 its second marked positions are
5,45,195, with lengths 1785,8925,44625. Exact numerator transport
checks minimum greater than 78 in these three instances.

## The same obstruction beyond every fixed source height

Take any sufficiently large odd prime n. Set m_0=ceil(n log_2 3)
and choose the least m_1>=m_0 with m_1 congruent to 3n modulo four.
If 25 divides 2^m_1-3^n, replace m_1 by m_1+4. Otherwise keep it.
The resulting m satisfies

```text
0<m-n log_2 3<8, v_5(2^m-3^n)=1, gcd(n,m)=1, n<m<2n.
```

Indeed the congruence modulo four ensures divisibility by five.
If the first choice is divisible by 25, multiplying 2^m by sixteen
changes its difference from 3^n to 15*3^n modulo 25, with valuation
exactly one. For n>=23 the stated interval is inside (n,2n), so
primality of n ensures coprimality.

Choose two distinct nonzero epsilon-two phases. Among binary words U
of length seven, choose a nonconstant one with alternating sum
-P_0(-3)/c_i(-3) modulo five. Every residue is available: one even
position, one odd position, two even positions, two odd positions,
or one of each. Such U has full period seven and makes eta zero
modulo five. The same logarithm construction and valuation argument
therefore apply without change.

Now B<256A, so the proved height bound gives min y>n/3060.
Choose n above any prescribed height threshold first, then let t grow.
This proves unbounded C_pm0/g and unbounded gcd(D,C_pm0)/g on every
fixed minimum-height tail, with all labels at most three. First tests
at (n,m)=(173,275),(307,493) retain the full shadow and have source
minima above 56 and 12, respectively; the height theorem is not an
extrapolation from these two tests.

Consequently a bounded coefficient representation of a balanced cut
cannot by itself imply a universal constant norm/content ratio on
these sources. No claim about arbitrary additional source information
is being refuted by this observation.

## A strict bound for the actual minus-three evaluation

Return to the fixed base (17,27), p=7, U with one mark at six and
the two opposite-parity marks in V. For every odd l,
0<G_l(-A)<=B^(l-1), by its alternating geometric formula. The U
term has absolute value B^6. The two V terms have opposite signs,
so their difference has absolute value at most B^(q-1). Hence

```text
|R(-3)| <= (100424773+57395628+50331648) B^(p+q-2).
```

With rho=A/B and S=D_pD_q/D_1, q>=15 gives

```text
|R(-3)|/S <=
 ((B-A)*(100424773+57395628+50331648)/B^2)
 /((1-rho^7)*(1-rho^15)) < 565/1000.
```

The last comparison is an exact rational inequality, checked directly
from the displayed integers. The constant term of P_f is a power of
two, so P_f(-3) is nonzero modulo three. Since P_f=HR, R(-3) is
nonzero. Thus 0<|R(-3)|<565S/1000 and gcd(S,R(-3))<S.
This controls all prime powers at that single evaluation even though
their five-part grows without bound.

There is also an exact true-content bound:

```text
gcd(S,R(3)) divides 1015513.
```

The elementary identity gcd(D_p,D_q)=D_1 follows by the Euclidean
algorithm on p,q, since A,B are coprime. At a prime of D_p outside
D_1, the expression for R(3) reduces to the unit c_iU_pG_q.
At a prime of D_q outside D_1 it reduces to c_jV_qG_p. Up to unit
factors, V_q there equals B^ell+A^ell. Its gcd with B^q-A^q is one:
at an odd prime, B/A has odd order dividing q and cannot have a
power equal to minus one. The prime two never divides D_q.

Only primes in D_1 can remain. Since gcd(D_1,21)=1 and q=3*5^t,
the valuation of S at every such prime except five equals its
valuation in D_1. The prime five is already excluded by R(3).
This proves the full-power bound D_1/5=1015513.

## Exact remaining gap

Neither bound controls the common resultant divisor from other roots.
Distinct roots, ramification, and root changes after stabilization
are present in the [[research/g0_cycles/shared_integer_values/residual_shadows/coupled_carries|retained two-state sources]].
After removing the maximal exact common factor, a uniform estimate
for those residual resultants remains unknown. The fixed-base
true-content bound above is not asserted for arbitrary binary U or
for the varying high-height bases.
