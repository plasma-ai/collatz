---
name: theory/g1_tower/L1461_odd_carry_root_lattice/_proof
desc: |
  An exact evaluation ideal yields kernel and successive-minimum formulas;
  fixed-integer CRT accumulation does not create independent root directions.
tags: []
sources: []
created: 2026-10-24T23:09:42Z
updated: 2026-10-24T23:09:39Z
---

# theory/g1_tower/L1461_odd_carry_root_lattice/_proof

***

This is the author-recorded proof of
[[theory/g1_tower/L1461_odd_carry_root_lattice/_index|L1461]]. Use the
group sums and primitive budget of
[[theory/g1_tower/L1459_primitive_grouped_budget/_index|L1459]].

## Evaluation ideal and geometry

Every carry-only outside part is prime to 6, as is their gcd I.
Since `A=3^D` is invertible modulo I, the common outside factor is

```
g = gcd(I,AM+B) = gcd(I,M-R),
R = -B A^(-1) modulo I.
```

For `Lambda(I,R)={(U,V):UR+V=0 mod I}`, write `V=-UR+It`.
The evaluation at the same M is `U(M-R)+It`. Its values generate
exactly the ideal gZ. The projection onto the U-coordinate is
surjective, and the vertical period is I, so the index is I.
At evaluation zero, the least positive U is `q=I/g`; consequently
the kernel is `q Z(1,-M)`.

Set `c=M^2+1`. Its shortest nonzero kernel vector has norm
`q sqrt(c)`. Every nonzero evaluation is a nonzero multiple of g,
so Cauchy–Schwarz gives norm at least `g/sqrt(c)`. If `g^2>cI`,
the kernel vector is strictly shorter than every vector off its line.
This proves the asserted first minimum and the lower second minimum.

Bezout gives a vector w of value g. Its determinant with
`q(1,-M)` is `qg=I`, so these vectors form a lattice basis.
Subtract a multiple of the kernel vector to make the component of w
parallel to it at most half its length. The perpendicular component
has length exactly `g/sqrt(c)`. Thus

```
||w||^2 <= g^2/c + q^2 c/4,
```

which proves the second-minimum upper bound.

For a nonnegative representative, choose

```
U = ((M-R)/g)^(-1) mod q, 0<=U<q,
V = g-MU,
```

using U=0 when q=1. Since `g^2>=MI` implies `g>=Mq`, V is
nonnegative. The vector lies in the lattice, evaluates to g, and
`U+V<=MU+V=g`, so its Euclidean norm is at most g. If U>0,
the lower bound obtained from this very form is `(g-V)/U=M`.
If U=0 it is a constant equality. Merely requiring like signs removes
the short zero direction but cannot preserve its short scale: every
nonzero vector with like signs has nonzero evaluation at M>0.

For pairwise coprime I_i the intersection of the lattices is the
CRT lattice with modulus `I=product I_i` and the common residue R.
Taking gcd with M-R gives `g=product gcd(I_i,M-R_i)`. Its kernel
coefficient is `I/g=product(I_i/g_i)`, always along `(1,-M)`.
No second independent root direction appears from the coprimality.

## A useful late-bank partition

For two groups on the g=1 face, suppose b>=0 is the last carry index
in the bank group. Its exact 3-factor is `3^alpha_b`; the other
group's outside part is I. The bank group also attains the minimum
2-valuation. L1459 therefore gives

```
2^B_prim = (y_bank/3^alpha_b) I/g^2
          >= 3^(sum_(l<=b)d_l) M I/g^2.
```

Thus `B_prim<=K` implies
`g^2/I>=M 3^(sum_(l<=b)d_l)/2^K`. If the bank group contains
the final carry, the right side is `M P_k`, `P_k=3^D/2^K`.
For nondecreasing unbounded depths with bounded increments,
`K=D+o(D)`, so `P_k -> infinity`. For fixed M, this eventually
forces `g^2>(M^2+1)I`. The preceding geometry then applies.
An earlier last bank carry does not give the same conclusion; nor
does this theorem exclude a different primitive-budget supplier.

## One actual integer, two successive prefixes

The bank-1 chain retained in L1459, with depths `(17,1,1,5,2)`,
has bank group plus first carry against the remaining three carries.
Its data are

```
I=1957, R=928, M=1, g=103,
kernel generator=(19,-19), squared norm=722.
```

The shortest nonzero-evaluating vector is `(59,44)`, value 103,
squared norm 5417. Reduction along `(19,-19)` minimizes the norm
among value-103 vectors; larger absolute values have squared norm
at least `4*103^2/2>5417`. These observations also give an exact
small enumeration check.

The next actual gap is 1 and depth is 4. The full banks become

```
(1,32285041,24213781,1135021,34476263,9696449).
```

At that endpoint grouping carry indices 0 and 1 together gives
`I'=7,R'=1,g'=7`. Their lattice intersection has

```
I_total=13699, R_total=2885, g_total=721,
kernel generator=(19,-19),
shortest nonzero-evaluating vector=(356,365), squared norm=259961.
```

The last minimum follows by the same kernel reduction and the bound
`4*721^2/2>259961` for larger evaluation. Its positive-form seed
bound is `(721-365)/356=1`, the same M. This is an actual fixed
integer across both prefixes. It refutes an automatic gain from
fresh factors, without refuting any additional H1 asymptotic input.

## Factor transport and controls

Any common outside factor at endpoint k divides m_k. On g=1,
`gcd(m_j,m_(j+1))=1`, since their reset toll is 1. Thus every
pair of common outside factors at consecutive endpoints is coprime,
regardless of how the groups are reassigned. Skipping endpoints can
retain a factor. At constant depth theta, with `a=3^theta` and
`b=2^(theta+1)`, the two-reset identity is

```
b^2 m_(j+2)=a^2 m_j+(a+b).
```

Hence `a+b | m_j` implies `a+b | m_(j+2)`. The evidence constructs
one positive bank realizing six such resets at theta=4.

For the local two-carry factor `I(d)=3^d+2^(d+1)`, exact elimination
gives

```
gcd(I(d),I(d+Delta)) divides 3^Delta-2^Delta.
```

It is 1 at Delta=1 or 2: at Delta=2 the only possible prime is 5,
but `I(d)=2^d[(-1)^d+2] mod 5` is nonzero. Consequently, for
consecutive adjacent-carry pairs on a nondecreasing tape with increments
at most h, once their middle depths differ the common factor of all
such groups is at most `3^(2h)-2^(2h)`; for h=1 it is 1.
This only addresses that pair class. Flat plateaus and global interleaving
are separate cases.

The evaluation-lattice algebra is sign-independent and also applies
with the outside-{2,5} part to 5x+1. Adjacent bank gcd for a general
gap divides `2^g-1`; it need not be 1. The cycles with bank 1 and
`(q,eta,d,g)=(3,1,1,1),(3,-1,2,1),(5,1,2,3)` have common
outside factor 1 and are preserved, including the 5x+1 chart filter.
Positive carries are needed for the raw inequalities and the late-bank
lower bound. None of this shared lattice algebra supplies the
multiplier-3-specific H1 input.
