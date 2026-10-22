---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/rectangular_supplier
title: Universal chronological height supply and the escape boundary
desc: |
  A limsup contact profile and a correlated deficit integral give
  affordable chronological rows for every DIV* word, recorded as L849.
  Evaluated escape at that price remains the exact missing link.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# Universal chronological height supply and the escape boundary

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|chronological
matrix]] retains every parity position. Its rectangular count now
has an all-DIV* supplier:
[[theory/g1_tower/L849_chronological_height_supplier/_index|L849]],
an author-recorded result by Plasma AI. It gives arbitrarily large N,
u between (3/5)N-2 and (24/29)N+2, and nonzero integral W with

```text
QF_N-P=0 mod z^N,
sum_(b=1)^u |W_b|X_b <=2^(N-u-N/400),
max(||P||_infinity,||Q||_infinity)<=2^(2N).
```

Here Q_j=3^(O_(u-j))W_(u-j) and P is the degree<u truncation
of QF_N. No source theorem, finite-unit hypothesis, count-only
compression or restriction on choices is used. TENDING is not needed
for this height conclusion. It remains available at the escape link.

## The construction and why its two prices compose

Choose scales attaining d=limsup (log_2 X_n)/n. After passing to
a subsequence the scaled height profile U has

```text
U(0)=0,   U>=0,   slopes in [-1,log_2(3)-1],
U(t)<=dt on [0,1],   U(1)=d.
```

Write V(t)=dt-U(t), a=3/5-d. For u+r=1 with u>r, this same
deficit satisfies

```text
integral_0^u V-r max V >=-a r^2.                 (1)
```

The endpoint V(1)=0 and the downward slope bound force the
triangle below a high peak. This couples the image-count cost
of a deficit with the volume gained from enlarging the corresponding
column widths. Discarding that correlation gives an insufficient
lower bound at intermediate growth rates; it does not refute the
actual rectangular count.

Set

```text
r=(1+d)/(29/5-3d),    u=1-r,
L=r-1/200,           B=L-dr,
f(b)=min(B+db,L)-U(b).
```

These widths are positive. If
A(h)=max_b[U(b+h)-U(b)] and C(h,b)=A(h)-U(b+h)+U(b),
then (1) gives the simultaneous bounds

```text
integral_0^u f-integral_0^r max_b(C+f) >=79/23200,
r-max_b(U+f)=1/200.                              (2)
```

The first bound pays the exact image count using integer widths
floor(2^[T f(b/T)]). The second pays the weighted global affine
height of their difference. The logarithmic counting overhead is
O(T log T) against a positive multiple of T^2, and the height
overhead is o(T) against a positive multiple of T. Rounding both
uT and rT down keeps the finite matrix inside the inspected prefix.
The [[theory/g1_tower/L849_chronological_height_supplier/_proof|complete
proof]] states this transfer with the active columns and zero rows
retained. Its [[theory/g1_tower/L849_chronological_height_supplier/evidence/_index|exact
controls]] include an ordered logarithmic-depth prefix.

## The remaining literal exclusion obligation

Under a fixed rational literal seed nu=a/c, c>0 odd, the supplied
integer is

```text
I=cP(2)+aQ(2)=c 2^u sum_b W_b y_b,
v_2(I)>=N,   |I|<=max(|a|,c)2^(N-N/400).          (3)
```

Thus all sufficiently late supplied forms satisfy I=0 if that seed
exists. This fact alone is consistent with the hypothesis. A nonzero
coefficient vector is not a nonzero evaluated pair, and a nonzero
evaluated pair is not necessarily a nonzero literal form.

The exact target for a chronological selector is now: on every
DIV*/TENDING word, for each hypothetical positive integer seed n,
find cofinally many contact rows with the price in (3), or another
unbounded positive price margin, and P(2)+nQ(2)!=0. A row with
P(2)Q(2)>0 suffices without knowing n. Two independently evaluated
pairs with a common price bound suffice even for a fixed rational
seed. These are sufficient interfaces; neither is claimed here.

There is also a direct fixed-denominator test for two paid rows with
nonzero denominator evaluations and a simple determinant root at 2. If
Delta=P_1 Q_2-P_2 Q_1=z^N(z-2)S and
g=gcd(|Q_1(2)|,|Q_2(2)|)>0, simultaneous literal equality implies
g/gcd(g,2^N S(2)) divides the original seed denominator. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_exclusion_interfaces|literal
composition]] proves this by differentiating the determinant. For a
positive integer realizer that quotient must equal one on all late
supplied windows. This criterion still requires two affordable rows
at the same order, the simple root and useful divisor behavior;
L849 supplies none of these extra conditions.

Any correction or multiplier must preserve formal contact and
integrality and must charge its change to the weighted norm
sum_b |W_b|X_b. Cancelling a common factor z-2 at no price is
unjustified. Likewise, a selector for the local binary-ratio matrix
at 2^a/3^d is not yet a selector for this zero/power-of-three matrix
at 2. Its hypotheses and its height currency must be transferred.

The signed periodic control (1110)^infinity has seed -19/11.
At N=32,u=20, W_1=-1,W_5=1 supplies

```text
Q(z)=3z^15(27-z^4),
P(z)=3z^15(9+3z+z^2),
11P(2)-19Q(2)=0,
sum_b |W_b|X_b=109/16.
```

Both evaluated polynomials are positive. The row therefore escapes
every positive integer seed while vanishing at this signed rational
seed. It proves the logical distinction needed in (3), not a failure
of a TENDING selector: this periodic word does not have TENDING.

## A priced removal of a common evaluation root

There is an exact conditional correction for the first failure mode.
Suppose an integral chronological row of width u and order N has
both P and Q divisible by (z-2)^g, where 1<=g<u. Put
P'=P/(z-2)^g, Q'=Q/(z-2)^g and u'=u-g. These polynomials
are integral, have degree below u', and retain contact N because
z-2 is a unit in `Q[[z]]`. They reconstruct chronological weights

```text
W'_b=(-1)^g sum_(c=b+g)^u binom(c-b-1,g-1)
       [3^(O_c-O_b)/2^(c-b)] W_c,  1<=b<=u-g.    (4)
```

To see integrality of the new weights, expand division at z=0.
Each summand in Q'_j is a power-of-two denominator times Q_i
for i<=j. Each Q_i is divisible by 3^(O_(u-i)), hence by
3^(O_(u-g-j)). Since the monic division already gives integer
Q'_j and the denominators are prime to three, that last power
divides Q'_j. Expanding (z-2)^(-g) gives (4). Contact then
identifies P' with the required truncation of Q'F_N.

The positive affine transport from b to c gives
`[3^(O_c-O_b)/2^(c-b)]X_b<=X_c`. Summing (4) and using the
hockey-stick identity therefore yields

```text
sum_b |W'_b|X_b <=binom(u-1,g) sum_c |W_c|X_c.    (5)
```

Since r'=N-u'=r+g, the loss from the original price margin
is at most `log_2 binom(u-1,g)-g`. Thus a maximal common-root
multiplicity g=o(N) would be enough to remove the zero evaluated
pair from L849's supplied rows while retaining an unbounded
margin: log_2 binom(u-1,g)=o(N). It would still not remove a
nonzero evaluated pair with P'(2)+nu Q'(2)=0. Neither the
sublinear multiplicity hypothesis nor that latter escape is proved.

The factor in (5) cannot simply be replaced by one, even after
paying the gain of one in r. For the all-one word set m=16,
u=m+2 and

```text
R(z)=3^u sum_(j=0)^(m-1) 2^(m-1-j)z^j,
P(z)=(z-2)R(z),       Q(z)=(3-z)(z-2)R(z).
```

For every N>u these are integral chronological contact rows:
F_N(z)=(1-(z/3)^N)/(3-z). After division by z-2, direct
exact evaluation of the two weighted norms gives

```text
[sum_b |W'_b|X_b]/[2 sum_b |W_b|X_b]
 =602654094/559476301>1.
```

The denominator's factor two is precisely the gain from u to u-1
in the literal bound. Thus even the complete literal size price
can increase. This control disproves cost-free cancellation; it
does not disprove affordable cancellation after repricing, is not
a TENDING word, and is not asserted to be a row produced by
L849's box. The same exact evidence checks (4)-(5) at several
multiplicities on an ordered mixed parity word.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/_index|odd-content
successor]] also divides by 3^(m_g), where
`m_g=min_(0<=t<=u-g)(O_(t+g)-O_t)`. Integer chronological
weights and order N survive, and the price in (5) is reduced by
3^(m_g). [[theory/g1_tower/L850_limiting_growth_evaluated_rows/_index|L850]]
uses this factor to pay every possible multiplicity when the
logarithmic growth rate has a limit. Thus no small-multiplicity
premise is required in that class. Root padding on the logarithmic
family shows why a bound on every affordable representative would
be false. Literal equality remains separate, and nonlimiting profiles
still require a paid evaluated-pair supplier.

## Current sketch

Held at author standing are the ordered reconstruction, the exact
literal precision and transport, and L849's all-DIV* height supply.
The cube-profile inequality remains a sufficient conditional test;
its universal validity is unnecessary for this rectangle construction.
The local binary-ratio exclusions remain available with their stated
word and window restrictions.

The next live link is literal escape using TENDING or the literal
positive-realizer constraints, at the chronological price. At limiting
growth the nonzero evaluated pair is supplied by L850; all other
profiles retain that additional gap. The determinant-divisor test is
one exact alternative to independent evaluation; its pair and useful
lower-jet gcd supplier remains open. A failure
of a particular sign, support or correction proposal must be tested
on that exact interface; it would not undo L849's height conclusion.
There is no realizer exclusion, higher tier, repair of L765 or use
of L699 in this account.
