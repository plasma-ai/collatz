---
name: research/g0_cycles/nonaffine_words/source_admission/product_codes
desc: "Literal quadratic product rows, a complete zero-offset classification and the bounded-offset obstruction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/source_admission/product_codes

***

This construction acts on the actual positive integer source point. The
[[research/g0_cycles/nonaffine_words/source_admission/product_graph|source-relative repair]]
retains its inverse while relaxing the restrictions that fail below.
All statements on this page are author-recorded.

## Polynomial row and its limit

For positive odd integers a,b, set H=3ab+a+b. Then
3H+1=(3a+1)(3b+1), so T_1(H)=T_1(a)T_1(b). This one exact
row is not a cyclic polynomial semiconjugacy. For positive integers A,B,
T_1(AB)<3AB+A+B, so its product output cannot automatically be the
next H value. For a=b=-1 the formal input H=1 gives the trivial
positive fixed point; nontriviality is not preserved by the identity.

At native forcing d the corresponding literal identity is

    T_(d^2)(3ab+d(a+b))=T_d(a)T_d(b).

For the retained prime source the seed and successor are coprime to
d^2; in unit-normalized coordinates the seed has conductor d^2.
Thus an additive same-conductor obstruction cannot simply be applied
to an arbitrary polynomial operation. This identity itself does not
preserve the original native forcing.

## Moving integer offset and decorated inverse

Write x=ab+c and T_1^2(x)=AB+c', where A=T_1(a), B=T_1(b),
a,b are positive odd integers and c,c' even integers. Let e,f be the
two source valuations and u,v the factor valuations. Under the extra
equal-clock condition S=e+f=u+v, exact expansion gives

    3(a+b)=9c+2+2^e-2^S c'.                         (1)

Given x,c,c',e,S, recover a,b as the roots of

    z^2-(a+b)z+(x-c)=0.

The discriminant must be a square; roots must be positive odd integers;
their actual valuations and the closing row must pass. The source point
is recovered from ab+c, and its retained first letter recovers the
intermediate source phase. This is a decorated inverse, not an inverse
from an undecorated target word.

For multiplier m and odd forcing d the same-clock sum identity is
md(a+b)=m^2 c+md+d*2^e-d^2-2^S c'. Its dependence on the forcing
and multiplier is essential to the controls.

## Zero offset: complete classification

If c=c'=0, equation (1) becomes 3(a+b)=2^e+2. Every positive integer
literal row has e even, one factor 1 and the other (2^e-1)/3; both
factor successors equal 1.

Indeed, odd a,b force e even. At e=2 their sum is two. At e>=4 their
sum is 2 modulo four, so they are either both 3 or both 1 modulo four.
The first case has u=v=1, contradicting u+v=e+f>e. In the second,
u,v>=2 and

    (3a+1)+(3b+1)=2^e+4

has valuation two. Thus u!=v and min(u,v)=2. If a,b>1, each of
3a+1,3b+1 is strictly below 2^e. The inequality u+v>e forces the
larger valuation to be e-1. That integer would equal 2^(e-1), which
is 2 modulo three, contradicting its form 3b+1. Hence one factor
is 1, and the formula and landing follow.

The exact test of odd x<100001 gives the nine rows
1,5,21,85,341,1365,5461,21845,87381. This supports the proof's
implementation; it does not replace its unbounded argument.
On the basic 5x+1 cycle, x=3 has a zero-offset row with factors
(1,3) swapping to (3,1). The factor 1 is not fixed for that map.
On 3x-1 equation (1) instead yields sum (2^e+4)/3 at zero offset.
The required signed and multiplier controls are all replayed with their
own literal rows; no ordinary exclusion applies to them unchanged.

For the squarefree conductor q=13*186793 rational source, (1) forces
a+b to have denominator dividing three for any integer offsets.
But ab=X-c retains denominator q. At either prime dividing q, the
discriminant (a+b)^2-4(X-c) has valuation -1 and cannot be a rational
square. No equal-clock rational inverse exists on that source with
integer offsets. This argument does not apply after dropping equal clocks.

## Fixed offset obstruction and genuine integer prefixes

[[theory/g0_cycles/L11648_bounded_offset_product_code/_index|L11648 proves that even offsets bounded by 32 and equal clocks cannot encode a nontrivial ordinary cycle]].
It first forces a factor successor at most 16639, handles the resonance
c=-4,e=5 explicitly, verifies finite ordinary convergence below that
bound and compares the source and factor clock products. Neither a
source-height bound nor a bound on the number of code rows is assumed.

The same valuation estimate gives a conditional broader statement. For
|c|<=B and R=9c+4+2^e nonzero, 2^v2(R)<=2(9B+4). At least one
factor successor is below (9B+4)(2B+3/2). If 9c+4=-2^e with even
c, then e=5 modulo six. The resonant row has equal factor valuations;
its next row has unequal valuations. Thus resonances cannot persist.
An explicit convergence proof for all positive odd integers below that
bound excludes the corresponding fixed offset class. That convergence
premise is not supplied for arbitrary B. No unbounded-offset exclusion
follows.

Nontrivial integer rows nevertheless exist with moving offsets:

    27=3*9+0,       T_1^2(27)=31=5*7-4.

The test of all 1077120 triples with odd 3<=a<=b<=511, even
c in [-32,32] and initial source guard 3|c|<=x finds 17330 admitted
rows. The total triples includes those rejected by the guard. The
longest admitted prefix has four rows:

| x | a | b | c | Source letters | c' |
| ---: | ---: | ---: | ---: | --- | ---: |
| 1625 | 11 | 145 | 30 | (2,1) | -24 |
| 1829 | 17 | 109 | -24 | (4,1) | -18 |
| 515 | 13 | 41 | -18 | (1,4) | -10 |
| 145 | 5 | 31 | -10 | (2,3) | -6 |

The next factor is 1, so this is no nontrivial closed image. For
c<=0 and both factors at least 3, equation (1) implies c'<=0:
if c'>=2, its right side is at most 2+2^e-2^(S+1)<0, while its
left side is positive. At c=0 the zero-offset theorem excludes c'=0,
so c'<=-2. These are local facts, not a global closure argument.

The bounded-offset initial tests on the retained 164 native plus
sources have no admitted initial state. The
[[research/g0_cycles/nonaffine_words/source_admission/evidence/_index|evidence]]
replays the finite prefixes and required controls. The failed small
class motivates source-relative offsets and unequal clocks; it does
not declare those repairs impossible.
