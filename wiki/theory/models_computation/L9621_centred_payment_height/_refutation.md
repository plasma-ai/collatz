---
name: theory/models_computation/L9621_centred_payment_height/_refutation
title: "Argument for L9621"
desc: "centred full-divisor payment does not guarantee a height cap."
tags: []
sources: []
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:05:08Z
---

# Argument for L9621

***

The identity is strong enough for full native integrality, but not for
the cap. Take

    w=00011111011011011001,
    u=10000111001111111100,
    v=11011011110111000100.

Here p=20,k=12,D=d=517135,H=1580017, and

    S_w=5882504,
    S_u=10622555=S_w+3*H,
    S_v=1142453=S_w-3*H.

The complete source maximum is 14997164. The ordinary positive target uv
has minimum 422201 and maximum 91017752, strictly larger. All native
phases follow exactly from the three retained words and offset; the
local evidence reconstructs them.

More generally S_uv=H*S_w-D*H*t, so the target cuts are
X-d*t and X+d*t, where X=d*S_w/D. Every cyclic numerator is positive
when D>0, so full integrality does hold for such words. The cap does not
follow from the two cut values alone; high internal phases matter.

The elementary range gives a finite selection test, not existence:

    S_min=3^k-2^k,
    S_max=2^(p-k)*(3^k-2^k),
    0<t<=floor(min(S_max-S_w,S_w-S_min)/H)

after swapping u,v if needed. Adjacent swaps of a zero and a one give
the extrema. Also3|t: each numerator is nonzero modulo 3, and their sum
is 2*S_w, forcing both summands to be S_w modulo 3; H is a unit modulo 3.
The example uses t=3 and satisfies the full conditions. It does not
refute any existence statement specifically conditioned on offset 1.
