---
name: theory/g0_cycles/L2376_unbounded_seed_return_gain/_proof
desc: "Exact construction and scope for L2376."
tags: []
sources: []
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:35:00Z
---

# theory/g0_cycles/L2376_unbounded_seed_return_gain/_proof

***

**Verification record.** Author-recorded construction and argument. No
independent verification. All arithmetic comparisons in the finite witnesses
use exact integers or fractions.

## One fixed first-return graph

Use H=3,d=1163. The positive normal loop is

$$2059,2507,3179,4187,5699,7967,11369,2059.$$

Its exponent word is (1,1,1,1,1,1,4), with gain g=2187/1024>1.
The retained input specifies an 88-edge head from seed 169 to 2059 and a
17-edge tail from 2059 to 169. Each edge satisfies its exact valuation
and sign choice. No intermediate vertex is a crossing seed. The tail
uses the normal loop's last high edge with a reversal to exit.

Put Q_m=head loop^m tail. Its length and total are 105+7m and
233+10m. Its only eligible outputs are 473,2171,1247, all at exponent 4.
Its peak is 38203, already attained on the fixed head/tail. Loop insertion
changes none of those facts. With q=3^105/2^233<1, its gain is qg^m,
unbounded as m grows. The evidence validates the input paths themselves;
it does not use a cached search-success label.

## Full positive rational closures

The signed walk Q_m Q_0^n closes at 169/1163 and has odd reversal parity
when n is positive even. Choose m so its full gain
G=q^(n+1)g^m is less than one. The normalized sum recurrence on this
same word has a unique positive rational fixed point, because its affine
map is u -> Gu+b with b>0. The complete inverse phases follow from the
ordinary cycle formula on the corresponding doubled literal word.

The ratio theta=-log(q)/log(g) is irrational. A rational ratio would
make a nonzero integer combination of the exponent pairs (105,233)
and (7,10) vanish. Their determinant is 105*10-233*7=-581, and
unique prime factorization excludes that relation. Fractional parts of
(2j+1)theta are dense in the unit interval (the elementary irrational
rotation theorem). Take n=2j and m=floor((n+1)theta) along a subsequence
where the positive fractional part tends to zero. Then G increases to one
from below, with m,n unbounded.

The full affine sum offset stays bounded below by a positive constant:
the last Q_0 alone has a fixed positive offset. Thus the sum fixed point
u_0=b/(1-G) tends to infinity. Every internal sum phase tends to infinity
too. The head and tail comprise fixed positive affine maps. In the expanding
normal loop, successive lap starts increase; its finitely many interior
maps have positive slopes bounded below. The Q_0 block map is contracting with a fixed
point independent of n; its successive block values decrease toward that
fixed point, but end at u_0, which tends to infinity. Within each block,
the finite set of positive slopes gives a fixed positive lower multiple
of its incoming value. The difference vertices meanwhile remain in the
same bounded graph. Hence both physical inverse phases eventually exceed
one everywhere.

## Primitivity and exact samples

Each head has two maximal normalized letters 8 separated by a gap 15.
The next head is separated by gap 90, except for one gap 90+7m.
For m>0 this unique longer gap makes the normalized exponent word
primitive. The evidence also checks each retained doubled literal word
for primitivity directly. In the general family, a proper literal period
would also be a period of the normalized word: the height is determined
by the half-word exponent sums, and the normalized exponent is obtained
from it by the fixed half-coordinate formula. Primitivity of the normalized
word forces any literal period to be the half-period or the full period.
A literal half-period makes the two half sources equal and the height zero,
contrary to H=3. Thus the full literal word is primitive.

The finite evidence constructs and checks all original phases for:

| m | n | Full length t | Full total a | Minimum original phase |
| ---: | ---: | ---: | ---: | ---: |
| 182 | 2 | 1589 | 2519 | greater than 3 |
| 304 | 4 | 2653 | 4205 | greater than 19 |
| 425 | 6 | 3710 | 5881 | greater than 1 |

The signed denominator is exactly 1163, since the seed numerator 169 is
coprime to it. It does not divide B-1=7. The positive rational sources
therefore are not ordinary forcing-one sources; their full sum conductors
also fail. Neither closure, positivity above one, nor primitivity repairs
an unrestricted gain ceiling without actual ordinary arithmetic.
