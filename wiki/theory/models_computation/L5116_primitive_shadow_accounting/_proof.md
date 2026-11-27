---
name: theory/models_computation/L5116_primitive_shadow_accounting/_proof
title: "Local cocycle and exact anchoring"
desc: "Primitive inverse words, forward score ratios, and an anchored form with no ternary cancellation."
tags: []
sources: []
created: 2026-10-26T13:13:18Z
updated: 2026-10-26T13:13:18Z
---

# Local cocycle and exact anchoring

***

Use the primitive pair and matched step in the [claim](_index.md).
Put d=v2(Dn+B), psi=d-log2(1+B/D), s=d-log2(D+B), and U=2^psi.
All logarithms in the argument are base two.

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

## Anchoring through an actual prefix

Let an actual prefix from n0 have t steps, h odd steps, and affine form

    n_t=(3^h n0+C)/2^t.

Pulling a local shadow (D,B) to the original source gives

    (D0,B0)=(3^h D, DC+2^t B),
    D0 n0+B0=2^t(D n_t+B).                       (5)

If D>1 is a primitive power of three, B0 is a unit modulo three.
Thus (5) is already primitive: its denominator is exactly 3^h D.
There is no cancellation across any length of that earlier prefix.
The evaluated odd cofactor is exactly unchanged. The cancellation
supplier therefore fails by this identity.

To verify the inverse-language hypotheses, pullbacks act by
E:(D,B)->(D,2B) and O:(D,B)->(3D,D+2B), followed by primitive
reduction. Induction preserves B>=D and makes D a power of three.
Every nonempty witnessing word is reduced on a matched step to its
literal suffix; the empty word is -1, whose actual odd step fixes it.
Thus each carried center remains in the same language.

In the odd reduction, if D=3 and B is a unit modulo three, the gcd
with D is exactly three. If D is a higher power of three,
(3B-D)/2 has exactly one factor of three. For D=1 the gcd is one.
On an even step B is even and reduction cannot change the odd D.
The evaluated raw numerator is multiplied by 3/2 on an odd step
or by 1/2 on an even step; dividing by an odd gcd does not change
its binary valuation. This proves dprime=d-1 and the score ratios.

For the anchored claim, 3 divides D and does not divide B, so
DC+2^t B is a unit modulo three. Its denominator is a pure power
of three and therefore coprime to that numerator. Evaluation gives
exactly 2^t(Dn_t+B); removing powers of two leaves the same positive
odd integer. Positivity of this ordinary integer is essential to the
height bound; no 2-adic order inequality is being asserted.
