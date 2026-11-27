---
name: theory/g0_cycles/nonlinear_supported_generation/L9107_accepted_cross_ratio_packets/_proof
desc: "Reduced cross-ratio gaps, exact native recipes, an ordinary quadratic-class escape and the constant-exponent obstruction."
tags: []
sources: []
created: 2026-10-28T13:33:06Z
updated: 2026-10-28T13:33:06Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9107_accepted_cross_ratio_packets/_proof

***

## Literal operation and acceptance

Write T_(q,d)(n)=(qn+d)/2^alpha, where alpha is the exact positive
2-adic valuation of qn+d. Here q is 3 or 5, d is nonzero odd and coprime
to q, and all accepted states are positive odd integers prime to qd.
The top qn+d must be positive. Fix the original source's prime support
S before any operation. An accepted row requires both n and T_(q,d)(n)
supported on S. A generated endpoint becomes a new accepted input only
after checking its own successor on the same S.

For four accepted states a<b<c<e, set

    A=(b-a)(e-c), B=(c-b)(e-a), C=(c-a)(e-b)=A+B,
    g=gcd(A,B), U=A/g, V=B/g, W=C/g=U+V.

For r(n)=(qn+d)/(qn), cancellation of the nonzero common factor d/q
in each difference gives

    ((r(a)-r(c))*(r(b)-r(e))) /
    ((r(a)-r(b))*(r(c)-r(e))) = W/U.

This is an identity between actual source ratios, not a formal assignment
of valuations. Permutations and reciprocals give the four positive
orientations W/U,W/V,U/W,V/W; the other two orientations are negative.

Since gcd(U,V)=1, each orientation is reduced. Also gcd(qx+d,qx)=1
for a primitive input x, because gcd(d,qx)=1. The difference of the
reduced numerator and denominator of r(x) is therefore exactly d.
If d>0, an orientation can be a primitive row only when V=d with
x=U/q, or U=d with x=V/q. If d<0, it requires one summand equal to
|d| and x=W/q, with the corresponding orientation below one.
Conversely these equalities give r(x) identically, provided x satisfies
the positive odd integer, coprimality and positive-top conditions.
For ordinary d=1, one summand must be exactly 1; support of a rational
fraction is insufficient. Support of x and its successor is a separate
test even after the literal equality holds.

For every accepted primitive row, the actual two charges are

    v2(r(x))=alpha,       vq(r(x))=-1.

Homogeneous degree of a cross-ratio is not Laurent degree of a product
of original ratios. In particular neither charge follows by treating
subtraction as multiplication. The evidence checks both on the actual
resulting fraction in every retained recipe.

## Ordinary path and quadratic escape

Take the ordinary forward path from 2639 through its first occurrence of
5, and freeze the primes in these 52 states. It is a path, not a periodic
source. Its states include the four inputs

    (263,265,319,337),
    (A,B,g)=(36,3996,36),     (U,V,W)=(1,111,112).

The orientation W/V=112/111 is the ordinary row ratio at 37:
3*37+1=16*7. Both 37 and 7 belong to the frozen support. The parity
functional v37+v107 vanishes on the radicand 3n(3n+1) for every original
path row, including 5->1, but is one on 3*37*112. Thus this new row's
quadratic square class is outside the span of all original row classes.
The exact path is reconstructed and every parity value checked by the
evidence. This separates a literal nonlinear operation from pure
quadratic-unit multiplication without assuming ordinary periodicity.

Support does not propagate automatically. On that same source path,
the quadruple (91,103,323,325) supplies 715->1073. Its supported
continuation is 1073->805->151; the next state is 227, outside S.
The row at 151 must therefore be rejected as an endpoint addition.

## Native cyclic recipes

The evidence's `assets/recipes.json` retains each full original cycle,
and verifies its primitive positive states and every cyclic endpoint
before freezing its support. Each row below is accepted against that
original support. Previously accepted new inputs may serve as parents;
the support is never enlarged. The notation CR lists the four parents
of a cross-ratio operation. All unmarked arrows are actual endpoint
completion with the successor separately paid.

For native q=3,d=-1, the source is

    (17,25,37,55,41,61,91).

CR(37,41,55,61) has (U,V,W)=(1,14,15) and gives input 5 with
ratio 14/15. The row is 5->7 of exponent 1; endpoint completion adds
7->5 of exponent 2. This closes M5. Under sign reversal it is the
negative ordinary cycle (-5,-7); it supplies no positive ordinary cycle.

For q=3,d=137, the original source at 41 has 40 states and exponent
sum 72. The complete construction is:

| operation | reduced (U,V,W) | accepted row | exponent |
| --- | --- | --- | ---: |
| CR(179,439,673,727) | (15,137,152) | 5->19 | 3 |
| endpoint from 5 | — | 19->97 | 1 |
| CR(19,41,589,1273) | (3,137,140) | 1->35 | 2 |
| endpoint from 1 | — | 35->121 | 1 |
| endpoint from 35 | — | 121->125 | 2 |
| endpoint from 121 | — | 125->1 | 9 |

This closes (1,35,121,125), with word (2,1,2,9), carry 119 and
conductor 16303=137*119. The original effective conductor is
34381086258471447335, coprime to the target effective conductor 119.
The target carry supplies that new factor. Its ordinary normalized
initial state is nevertheless 119/16303=1/137, not an integer.

For q=3,d=313, the original source at 47 has 49 states and exponent
sum 92. The complete construction is:

| operation | reduced (U,V,W) | accepted row | exponent |
| --- | --- | --- | ---: |
| CR(419,649,667,1045) | (2415,313,2728) | 805->341 | 3 |
| CR(473,779,803,1099) | (1887,313,2200) | 629->275 | 3 |
| CR(179,629,779,805) | (39,313,352) | 13->11 | 5 |
| endpoint from 13 | — | 11->173 | 1 |
| endpoint from 11 | — | 173->13 | 6 |

Every original source state has Legendre character -1 modulo 313;
629 has character +1. Thus this operation crosses the obstruction for
degree-one quotients and endpoints in L9106 without an even top product.
The target is (11,173,13), word (1,6,5), carry 143 and conductor
4069=313*13. Its effective conductor 13 is coprime to the original
15819555456269298664750501. Its ordinary initial state is 11/313.
The native Legendre escape and the ordinary-path quadratic escape are
different assertions; no target quadratic escape is inferred here.

All three targets have distinct states, nonnegative integer occupation
one at each state, and matched final-to-first endpoints. Determinism
therefore gives actual primitive native cycles. These constructions
already disprove a claim that every successful nonlinear packet merely
has its conductor absorbed by the offset. They do not supply an ordinary
unit-integral target from an ordinary cyclic source.

## Constant-exponent obstruction and retained controls

Suppose four consecutive distinct states have the same transition
exponent alpha on the three intervening edges. Put b=2^alpha.
The affine map n -> (qn+d)/b has a fixed center; after subtracting it,
the states form a geometric progression of ratio q/b. Reversing their
order if necessary does not change the reduced triple. Substitution
in A,B,C gives

    (U,V,W)=(q*b, q^2+q*b+b^2, (q+b)^2).

The first two entries are coprime: the second is prime to q and b,
and gcd(q,b)=1. Since d is odd, the even U cannot equal |d|. For
d>0 the remaining candidate input is U/q=b, which is even. For d<0
the candidate W/q is not an integer, as W is nonzero modulo q.
Thus this four-consecutive-state template never passes the primitive
odd-row gate. No claim is made for mixed exponents, nonconsecutive
source states or iterated accepted pools.

The positive ordinary fixed source 1, native M5, and multiplier-five
cycles (13,33,83) and (17,43,27) each have fewer than four distinct
initial inputs, so this particular operation cannot start on them.
This is not a general closure obstruction. The M17 construction and its
negative ordinary conjugate remain genuine control cycles, and the
multiplier-five controls remain nontrivial. The exact missing premise
for L526 is a useful complete construction from one positive ordinary
periodic integer source. No formal word, rational normalization, path
or 2-adic realization supplies that premise.

**Verification.** Author-recorded algebra and finite witnesses. The
retained checker replays the recipes, support, charges, both stated
character tests and cyclic matching with exact arithmetic. The general
identity and constant-exponent obstruction are proved above, not inferred
from their finite numerical checks.
