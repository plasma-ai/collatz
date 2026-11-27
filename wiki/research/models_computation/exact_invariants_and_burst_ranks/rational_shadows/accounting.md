---
name: research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/accounting
title: "Local credit and primitive denominator cost"
desc: "Exact score cocycles, infinite scalar envelopes, reseeding debits, and unchanged anchored cofactors."
tags: []
sources: []
created: 2026-10-26T13:13:18Z
updated: 2026-10-26T13:13:18Z
---

# Local credit and primitive denominator cost

***

## Local identities

Use a primitive literal shadow -B/D and a matched positive integer n
as in the [whole-conjecture sketch](_index.md). Write
d=v2(Dn+B), psi=d-log2(1+B/D), s=d-log2(D+B), and U=2^psi.
All logarithms below are base two.

Writing c=B/D, the carried shadow has magnitude

    c'=c/2 on E, (3c-1)/2 on O.

The literal inverse language guarantees c'>=1. This does not follow
from c>=1 on an arbitrary even pair without its word. On an odd step,
primitive forward reduction is

    (D,B) -> (D,(3B-D)/2)/g,
    g=gcd(D,(3B-D)/2).

If D>1, then 3 divides D and not B, so g=3 exactly. If D=1, g=1.
This forward g is not the inverse-construction g. Since denominators
are odd and n+c is multiplied by 3/2 or 1/2, d drops exactly one.
Direct algebra gives

    U(n,p)/U(Tn,p') = (2D+B)/(D+B) >= 1       on E,
                    (D+3B)/(D+B) >= 2       on O.

For s the odd loss is instead

    log2((D+3B)/(D+B))-log2 g.

Ordinary integrality and positivity give a finite upper bound for s:

    2^d <= Dn+B <= (n+1)(D+B)/2,
    s <= log2((n+1)/2).                         (1)

The second inequality follows from (n-1)(B-D)>=0. It is not an upper
bound for psi. Subtracting the denominator price makes (1) available
but removes the positive odd-step margin while D>1.

There is an exact way to display the barter. Put

    u=oddpart(Dn+B),
    H=(n+c)/(1+c),
    theta=psi-log2 H=log2(D/u).

Then 1<=H<=(n+1)/2 and

    theta(n,p)-theta(Tn,p')=log2 3 on O, 0 on E. (2)

During a nonintegral shadow segment u is unchanged, and each odd step
divides D by three. After D becomes 1, every matched odd step multiplies
u by three. Formula (2) does not produce a budget: it identifies exactly
where the attempted denominator rebate goes.

## Scalar envelopes and reseeding

**[GAP 2: a finite envelope for the credited score.]** The supremum of
psi over P is infinite even at n=1. Pull -1 backward through (OE)^r:

    D=3^r, B=2*4^r-3^r,
    d(1)=2r+1, s(1)=0, U(1)=3^r.                (3)

More strongly, this supremum is infinite at every positive integer,
without assuming C. Extend its actual positive trajectory indefinitely,
including the usual 1,2 cycle if it reaches 1. It has arbitrarily many
odd steps. Pull -1 backward through prefixes ending odd. The carried
endpoint score is v2(n_t+1)-1>=0, and the proved local losses give
psi_0>=k_t. Thus no optimization over unbounded lookahead can silently
provide a finite initial score. A finite-horizon calculation with a new
first shadow at every horizon can hide all cost in that varying first
shadow; it is not GAP 1.

The finite score s from (1) has already lost the margin, and L5003 rules
out a unit-descent repair bounded above by log2 n plus a fixed constant.
That result does not rule out arbitrary nonuniform budgets or every
larger coefficient of log n.

An explicit local strategy also exposes the charge. At an odd n use
shadow -1 through its k=v2(n+1) odd steps. At the resulting even m, put
ell=v2(m), replace the shadow by -2^ell, and carry it through the ell
halvings. The new odd endpoint is n', with k'=v2(n'+1), and the shadow
has returned to -1. The exponentiated replacement debit and step loss are

    debit = 2^(k'+ell+1)/(1+2^ell),
    loss  = 2^(k+ell+1)/(1+2^ell).               (4)

Every denominator in this strategy is 1, yet every replacement costs
more than 2^k'. Hence pricing changes only by net denominator increase
does not even pay this exact strategy. A whole-word shadow avoids those
intermediate changes by prepaying a larger initial score, not by proving
the charges disappear.

For the actual return n=26203 -> 49747 with word OOE OOOE,
the whole shadow is (D,B)=(243,415), U0=62208/329, while the two
canonical burst replacements have total debit 512/9. Four repetitions,
the alternating h=3,4 word, and the changing h=3,5,4,7 word were also
checked with exact rational ratios. Their sources differ, as required
by CRT; they are not one infinite positive trajectory.

## Anchoring and cofactors

Let an actual prefix from n0 have t steps, h odd steps, and affine form

    n_t=(3^h n0+C)/2^t.

Pulling a local shadow (D,B) to the original source gives

    (D0,B0)=(3^h D, DC+2^t B),
    D0 n0+B0=2^t(D n_t+B).                       (5)

**[GAP 3: denominator savings from common-prefix normalization.]**
If D>1 is a primitive power of three, B0 is a unit modulo three.
Thus (5) is already primitive: its denominator is exactly 3^h D.
There is no cancellation across any length of that earlier prefix.
The evaluated odd cofactor is exactly unchanged. This is an algebraic
failure of a cancellation supplier, not a finite sample.

For a shadow pulled from -1 through the whole prefix, write

    n_t+1=2^a3^b v, gcd(v,6)=1.

Its raw pair is (3^h,C+2^t). Since its evaluation is 2^t(n_t+1),
its primitive pair and cofactor satisfy exactly

    g=3^min(h,b), D=3^max(h-b,0),
    u=oddpart(D n0+B)=3^max(b-h,0) v.             (6)

**[GAP 4: decreasing primitive odd cofactor.]** Once h>=b, this
cofactor is the already-existing burst core v. It increases on the
L5115 two-burst returns. At the positive source 26203, the t=0
shadow -1 has cofactor 6551, whereas the complete seven-step shadow
has cofactor 12437. The quotient path is

    (2,6551) -> (3,3685) -> (2,12437).

Thus cofactor monotonicity with literal-prefix extension is false.
This does not exclude ranks using more than that cofactor or choices
of different shadow strategies.

For two local nonintegral shadows the anchored determinant is exactly

    D10 B20-D20 B10=3^h2^t(D1 B2-D2 B1).          (7)

**[GAP 5: a cumulative payment from the two-form resultant.]**
The simultaneous-valuation bound from (7) is just the local bound
transported to the original coordinate. Its factors are exactly those
already present in the evaluated forms (5). It does not compare a
sequence of different switches, and supplies no upper bound on their
total positive debits. A theorem using additional dependence between
different literal words remains possible; the normalization identity
itself gives no new charge. This is the exact unproved inference, not
a theorem that all coupled-form methods fail.

The local and anchored identities are recorded precisely in [[theory/models_computation/L5116_primitive_shadow_accounting/_index|L5116]]. The global [budget consumer](_index.md) remains conditional.
