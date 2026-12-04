---
name: theory/g0_cycles/L2672_signed_prefix_filter_repair/_proof
desc: "Exact full-D localization, lifted root and derivative conditions, and the signed boundary-swap witness."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2672_signed_prefix_filter_repair/_proof

***

Let R_w(Y)=sum_i 2^(S_i) Y^(K-1-i) for a word w with prefix sums S_i.
Set G(Y)=Y^K-2^A and D=2^A-3^K. The retained source is the concatenation
of 11 2^t for t=(2,3,4,5,6), with

```text
K=30, A=50, D=920008774747975,
b=36800350989919, E=D/gcd(D,b)=25,
source primitive rank=(30,474609512712287).
```

Every source state is b R_rot_i(e)(3)/D, a positive odd integer, and every
ordered row and the closing row hold. This is the actual retained source,
not a family of rational words or a repeated presentation.


## Full prime powers and the period-dividing prime

Rotate the source forward by three places. This only changes the anchor.
Its word is

```text
e=(2,1,1,2,2,2,1,1,2,2,2,2,1,1,2,
   2,2,2,2,1,1,2,2,2,2,2,2,1,1,2).
```

Let Z be the positions of the second ones of its paired blocks, let
h_i=1_Z(i), and form the virtual word f_i=e_i+h_(i+1)-h_i. The virtual
forcing U has coordinates 2^(S_i+h_i) and polynomial P=R_f. The original
forcing W and actual cofactor C satisfy

```text
(Y+2)U=6W,  (Y+2)J=6C,  (Y-3)J=bU,
5J integral,
J_i/U_i=(3x_i-b)/5 at second ones, (6x_i-b)/5 elsewhere.
```

These are exact consequences of the actual source rows. They are the
source-specific input to the L2668 consumer, not assumptions about a target.

For an integer polynomial R of degree below 30, define F as the unique
degree-below-30 representative of R/P modulo G. All the following facts
are checked in exact arithmetic:

1. gcd(P,G)=1 over Q, so this quotient exists on the entire cyclic algebra.
2. Let L be the least common multiple of the reduced coefficient
   denominators of P^(-1) modulo G. The entire part of L supported on
   primes dividing D is exactly 25. No other prime divisor of D is omitted.
3. gcd(P,G) modulo 5 is Y+2. P has a simple root at 3 modulo 5, whose
   unique lift modulo 25 is beta=8. Both P(8) and G(8) vanish modulo 25.
4. Dividing P by Y-8 leaves a remainder divisible by 25. The quotient is
   a unit modulo (5,G).
5. G'(3)=0 modulo 5, because 5 divides the original period 30.

**Proved fixed-source criterion.** The complete L2668 certificate

```text
every coefficient of F has denominator prime to D,
and F(-2)/5 has denominator prime to D
```

is equivalent, for this P, to the two simultaneous conditions

```text
R(8)=0 modulo 25,
R'(3)=0 modulo 5.                         (C)
```

**Proof of the coefficient condition.** Only 5 can occur in a bad
denominator. If F is 5-integral then evaluating R=PF modulo G at 8 gives
R(8)=0 modulo 25. Conversely, in (Z/25)[Y]/(G), write P=(Y-8)V with V a
unit. R(8)=0 means R=(Y-8)T in that quotient, so R=P V^(-1)T modulo 25.
Lift a solution to a 5-integral polynomial Z. Then R-PZ=25H modulo G,
and F=Z+25 P^(-1)H is 5-integral because 25 clears every 5-denominator
of the inverse. This proves the equivalence without assuming R describes
an integral target.

**Proof of the remaining fifth.** Once F is 5-integral, R=PF+GH for a
5-integral H. Differentiate and evaluate at 3 modulo 5. Since
P(3)=G(3)=G'(3)=0 and P'(3) is a unit,

```text
R'(3)=P'(3) F(3) modulo 5.
```

Thus R'(3)=0 is equivalent to F(-2)=0 modulo 5, exactly the remaining
condition on F(-2)/5. At the other primes dividing D, division by 5 is a
unit. This proves (C), including the period-dividing prime and its full
valuation, in the complete algebra rather than by separate root tests.

**Integrality consumer, with no target assumption.** Write
F(Y)=(Y+2)H(Y)+F(-2). The certificate makes H and F(-2)/5 integral at
every prime dividing D. Therefore

```text
FJ=6HC+(F(-2)/5)(5J)
```

is integral at every such prime by the actual source identities. If FU
is a positive literal power vector V, then y_i=(FJ)_i/V_i has the same
property because V_i is a power of two. Literal closure independently
expresses y_i=b R_rot_i(v)(3)/D, whose reduced denominator divides D.
Together these facts force integer y_i. Oddness follows from odd b, odd
carry numerators and odd D; positivity follows from b>0, D>0 and positive
literal letters. This is where the one actual integer source enters.
The filter and its congruences were obtained before asserting target
integrality. There is no cancellation of forcing b in the certificate.

The equivalent large-coordinate implementation multiplies by L P^(-1),
tests every coefficient modulo 25, and tests the evaluation at -2 modulo
125. All 1024 profiles agree with the two-condition implementation.
The derivative condition is substantive: the balanced-neighborhood
scalar admissions in the linked research miss it. Since 8=3+5, (C) is also equivalent to
R(3)=0 modulo 25 and R'(3)=0 modulo 5 in this particular cell. It is not
a general replacement for full-mode conditions in other cells.

## Source-relative construction outside every zero union

At a 12 boundary, increase its shared prefix by one, replacing 12 by 21.
At a 21 boundary, decrease its shared prefix by one, replacing 21 by 12.
For this anchored source the ten possible changes occur at positions

```text
j       1    3    6    8   12   14   19   21   27   29
height -1   +1   -1   +1   -1   +1   -1   +1   -1   +1.
```

No two positions are adjacent. Every subset therefore remains a literal
positive binary word, with the same K and A. This is a construction from
the ordered source, not independent choices of mode solutions.

A change at j changes R_e by delta_j Y^(29-j), where
delta_j=2^(S_j) for height +1 and -2^(S_j-1) for height -1. Since
F_e=(Y+2)/6 already satisfies the full certificate, each change has the
following additive charge in Z/25 x Z/5:

```text
(delta_j 8^(29-j) modulo 25,
 delta_j (29-j) 3^(28-j) modulo 5).
```

The last derivative charge is zero when j=29. The ten charges are

```text
j    1       3      6      8      12     14     19     21      27     29
   (18,3)  (4,3)  (6,1) (18,1) (1,4)  (3,0) (23,0) (19,4)  (2,3)  (6,0).
```

Thus a subset whose charges sum to zero gives the entire full-D
certificate before any target-integrality test. Exactly ten of the 1024
subsets do so. Seven lower the original maximum, one is unchanged, and
two increase the maximum to 475792142862431 and 501941189317727. These
last two are explicit reminders that signed admission does not supply rank.

### A two-change witness

Select j=6 with height -1 and j=21 with height +1. Their charges sum to
(25,5)=0 in Z/25 x Z/5. Here S_6=10 and S_21=34, giving the particularly
simple exact identity

```text
R_v(Y)-R_e(Y)=512 Y^8 (2^25-Y^15).
```

The target is

```text
v=(2,1,1,2,2,1,2,1,2,2,2,2,1,1,2,
   2,2,2,2,1,2,1,2,2,2,2,2,1,1,2).
```

The unique F=R_v/P has 30 nonzero coefficients, thirteen negative,
common coefficient denominator 69242844270821376, and

```text
F(-2)/5=39945/1048576.
```

Both denominators are prime to the entire D. Every coefficient is reconstructed from the fixed source and target by
`evidence/util/signed_profiles.py` under the segment_filters research owner;
no saved success output is needed.
The exact vector equations FU=V and FJ=H are checked in every phase, with
V_i=2^(prefix_i(v)) and H_i=V_i y_i. Every y_i is positive, odd and
integral; every equation 3y_i+b=2^(v_i)y_(i+1), including closure, is
checked. The primitive periods of both original source and target are 30,
and

```text
max x_i = 474609512712287,
max y_i = 464943055472735.
```

Hence this is a strict original-rank descent. The comparison uses the
original primitive source, with no source repetition or period inflation.

### Escape from the union restriction

For each target, enumerate every translate of the source virtual zero set Z
that lies inside its set of ones. A union representation exists only if
the union of all those translates covers every target one. For this
two-change witness there is no contained translate at all. Every one of
the seven strict targets fails the cover test, including rotations: five
contain no translate and the other two contain just one, which does not
cover their ten ones. Thus none belongs to the complete positive-cone
zero-union family, or to the earlier signed extension over that family.

The best of the seven has maximum 353412285984959. All seven are recorded
with their full filters and actual integer states. These are seven
different cycles because their maxima are different; no duplicate count
is used to infer a universal theorem.

### Scope and remaining link

Balanced-neighborhood perturbations chosen by scalar admission miss
an extra derivative condition. The source-relative construction instead
cancels both polynomial charges while keeping the letter inequalities.
This resolves the retained K=30 failure without relying on positive
coefficients or a union of virtual zeros. It does not show that every
paired source has a nonempty strict kernel slice, much less every ordinary
source of arbitrary shape and gcd. A finite zero-sum family need not have
a strict-rank element; even this family has two admitted enlargements.

The identity above is an exact explanation of one successful pair, not a
claim that a factor of the period determinant always supplies a target.
For b=1 the original K=30 word itself is not an integer source. The
changed-forcing success cannot be substituted for the missing ordinary
existence premise, and the even-even counts do not cover coprime sources.


The [[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|evidence contract]]
replays every displayed finite certificate under optimized Python. The
[[research/g0_cycles/trace_integrality/segment_filters/signed_profiles|signed-profile assessment]]
keeps the failed scalar repair and the minus and five-map controls.
