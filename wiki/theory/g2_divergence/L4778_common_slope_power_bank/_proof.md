---
name: theory/g2_divergence/L4778_common_slope_power_bank/_proof
title: "Common centres, exact products and a charged filter"
desc: "Composition gives the macro banks; extremal prefix and suffix valuations survive grouping; a period filter refunds only a justified common factor."
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# Common centres, exact products and a charged filter

***

For a depth word u with affine data (t,o,E_u), put
Q=3^o-2^t and c_u=22E_u-7Q. Substitution into Y=22z+7 gives

```text
Y_after+c_u/Q=(3^o/2^t)(Y_before+c_u/Q).             (1)
```

Equal counts of twos and threes fix t,o,Q for all their
permutations. In particular, 23 and 32 have t=7,o=5,Q=115,
E_23=172,E_32=136 and c_23=2979,c_32=2187.
The adjacent interchange identity is

```text
E_(p23s)-E_(p32s)=36*2^T(p)*3^O(s).                 (2)
```

It follows directly by composing the two letters, then the prefix
and suffix. This permits a common denominator, not a free
coefficient refund when the multiset itself grows.

## Binary macro bank and its primitive product

For the zero baseline, the centred coordinate W=115Y+2187
satisfies 128W_next=243W+91080*epsilon. Iteration gives

```text
128^m(115Y_end+2187)
 =805*3^(N+5m)+2187*3^(5m)+91080*P_epsilon.          (3)
```

The one baseline similarly gives

```text
128^m(115Y_end+2979)
 =805*3^(N+5m)+2979*3^(5m)-91080*P_(1-epsilon).      (4)
```

At S={infinity,2,3,5,11,23,331}, 805 has outside-S core seven,
whereas 2187,2979 and 91080 are S-units. With k nonbaseline
letters, the coordinates are the source, the initial term and k
pulses. The pulses have strictly decreasing three-valuations
according to their positions, below the initial term; the
source lies strictly above it for N>=20. This proves that every
nonempty subsum is nonzero.

The sum of absolute bank coordinates is at most

```text
(2979+792)*3^(5m)=3771*3^(5m)<805*3^(N+5m).          (5)
```

For the pulse contribution, sum the geometric progression and
use 91080/(243-128)=792. The primitive common divisor is a
power of three: the source and initial coefficients have gcd
one, and all other coordinates have only their stated prime
support. Dividing this common power removes no two-adic precision.
The archimedean norm of the primitive vector is its source H;
all selected finite-place norms are one.

Coordinate forms at all places therefore have numerator product
seven. At two replace the source coordinate by the full sum.
The source is odd, so the extra factor is 2^(-q), where
q=7m+v_2(115Y_end+c_baseline). Each form system has determinant
one. Dividing by all k+2 norm factors gives

```text
7*2^(-q)/H^(k+2),    H<=805*3^(N+5m).               (6)
```

Choosing the majority baseline makes k=min(#23,#32)<=m/2.
This does not fix the dimension. Extracting fixed coefficients,
the generators for N,m and the k positions give rank at most
k+2, still growing.

For an integer relation involving the source, its nonzero
integer source coefficient has absolute value at least one.
If M is the largest absolute coefficient, the triangle inequality
and (5) imply

```text
805*3^(N+5m)<=M*3771*3^(5m),
M>=(805/3771)*3^N.                                 (7)
```

This lower bound does not give an upper bound on coefficients
of exceptional relations.

Subtracting (3) and (4) yields only

```text
91080*sum_j 128^j*243^(m-1-j)=792*(243^m-128^m).
```

Thus the two baseline precisions cannot be multiplied as
independent congruences.

## Exact period quotient

Put P(X)=sum_(j<m)epsilon_j X^j and extend epsilon by zero.
Then

```text
(1-X^ell)P(X)=sum_(j<m+ell)(epsilon_j-epsilon_(j-ell))*X^j.
```

At X=128/243, clearing powers of three multiplies P_epsilon
by Q_ell=243^ell-128^ell. Apply this to (3).
All coefficients, including the endpoint multiplier, share the
actual factor 115: 115 divides Q_ell, 805=7*115 and
91080=792*115. Divide out 115 once to obtain the stated quotient.

The multiplier Q_ell/115 is odd, so the complete equation has
exactly the original two-adic precision. Each term with j>=m
contains 792*128^j, divisible by 2^(7m+3). Moving all such
terms into the endpoint keeps at least 7m bits of precision.
It need not keep a surplus exceeding that guarantee.

There are at most ell+D_ell nonzero interior difference
coordinates and at most ell terminal coordinates. The new source
coefficient is 7Q_ell. Its outside-S core is part of the charge:
for ell=2,4,8 those cores are

```text
2597, 195899501, 735645696131591357.
```

An additional common divisor must be verified against every
remaining coordinate. The genuine factor 115 does not justify
discarding Q_ell. At the smaller place set {infinity,2,3,11},
five and twenty-three also remain charged. For ell=1, Q_ell=115,
so the source coefficient is again 805 and the difference
coefficient is 792.

A periodic code has no interior lag defects. This removes its
bank-only geometric relations with explicit new coefficients.
It gives no second independent dyadic congruence.

## Equal-count centre valuations

For a single depth the Y-centres are 81 and 9. In composing
expanding affine maps, the total centre is a positive weighted
average of their centres: if maps have multipliers a,b>1, the
weights are b(a-1) and b-1, whose sum is ab-1.
Induction gives 9Q<=c_u<=81Q. Also Q is odd, E_u is divisible
by four, and, from the last letter d,

```text
c_u=3^d(22E_prefix-7*3^O(prefix))+36*2^(T(prefix)+d).
```

Thus c_u is odd and divisible by nine.

For distinct equal-count u,v, remove their common prefix p.
The E difference acquires the factor 2^T(p). In the remaining
words, the first differing letters give leading contributions
4*3^(h-2) and 8*3^(h-3); their difference has two-valuation two.
All subsequent contributions are divisible by eight. Multiplication
by 22 adds one, giving v_2(c_u-c_v)=T(p)+3.

Remove instead the common suffix s. This contributes 3^O(s).
The differing last blocks of the remainders are U2 and V3.
Their final powers of two agree because their total times agree,
so they cancel. The remaining difference is 9(E_U-3E_V), up
to sign. Both shorter prefixes are nonempty, and E_U is prime
to three. Thus v_3(c_u-c_v)=O(s)+2.

The unmatched part contains both a two and a three. Consequently

```text
3<=v_2(c_u-c_v)<=t-4,
2<=v_3(c_u-c_v)<=o-3.                              (8)
```

In a bank of maximal runs of equal-count macros, consecutive
boundaries differ by at least t and o. The coefficient valuation
spreads in (8) are at most t-7 and o-5. Their switch coordinates
therefore retain strict opposite valuation orders. Every contiguous
merger preserves its extreme valuations. The centres and differences
can still have large outside-S cores; (8) does not make them units.

## Literal scope and controls

The evidence checks all 510 binary codes through length eight
algebraically, then verifies fixed original powers for specified
codes. The codes 00,01,101,0110,01101001 have respective ordinary
realizers N=613940,126260,99002630,2095967540,2955214307017485620.
Each realizer is fixed through both baseline equations and every
cut. These large sources do not estimate a uniform D12 constant.

A useful nonpower family shows the exact-source requirement.
For m>=1 choose a positive odd k<=4829 satisfying

```text
2^(7m+4)k=136 mod 805,
z=(2^(7m+4)k-136)/115>0,
U=(22z+7)/7 not divisible by three.
```

Take the least positive odd solution modulo 805 and try k,k+1610,
k+3220. These preserve the congruence, while changing U nontrivially
modulo three. The resulting z is a positive ordinary multiple of
seven. Since 115z+136=2^(7m+4)k, reversing the 32 multiplier shows
the literal future (32)^m with terminal depth three.
Equivalently, its successive 32 anchors satisfy
115z_i+136=243^i*2^(7(m-i)+4)k, which verifies every
departure and intermediate depth.

Here U>1 is not a power of three and log_2 U=7m+O(1). Omitting
the source core in a substitute for D12 would require
7m<=(7+5log_2(3))m/20+O(1), which is false. This refutes only
the unpaid nonpower substitute.

For 3x-1 the native depth-two cycle z=4 has zero centre form.
The literal quinary prefix 332223 from 14743768 to 214550063188
has balanced denominator 2997, rather than 115. Identity (2)
has coefficients -36 for the signed map and 300 for the quinary
map. Common-slope algebra alone therefore proves no separation
from either control. The actual source gap and the unproved
uniform price cannot be replaced by real convergence.
