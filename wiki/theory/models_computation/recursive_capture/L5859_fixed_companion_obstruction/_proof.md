---
name: theory/models_computation/recursive_capture/L5859_fixed_companion_obstruction/_proof
desc: "Exact author argument and scope for L5859."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/models_computation/recursive_capture/L5859_fixed_companion_obstruction/_proof

***

For a positive or zero index x whose orbit has been explicitly completed to 0,
let I(x)=b-2a for its path to 0. Appending the 0->0 letter u adds (a,b)=(1,2),
so I is independent of appending terminal loops.

Suppose two literal forward words F,G satisfy

    F(n)=G(m),   F(-3)=G(-3).

Writing their positive slopes as sigma_F,sigma_G gives

    sigma_F/sigma_G = (m+3)/(n+3).

If n+3=w2^L3^K and m+3=w'2^L'3^K' with both rough units coprime to 6,
this identity forces w=w'. It also forces

    a_F-a_G=K'-K,
    b_F-b_G=L-L',
    I(n)-I(m)=(L+2K)-(L'+2K').              (1)

The last equality follows by extending the common future to 0; any extra terminal
u loops have zero I. Conversely, when the two orbits are completed and the
rough unit and (1) agree, unequal numbers of terminal u loops can align the a
counts, after which the b counts agree as required. The common value 0 and the
slope ratio then give F(-3)=G(-3). Thus this is an exact criterion on completed
orbits, not merely a necessary count bound.

For n=61, n+3=64 and the completed word is

    ououpoouopuopooupop,       (a,b,I)=(14,29,1).

Every possible smaller same-companion owner must have m+3=2^j3^ell<64.
There are exactly fourteen nonnegative candidates:

    0,1,3,5,6,9,13,15,21,24,29,33,45,51.

Their complete literal paths to 0 were executed. None satisfies (1). The
canonical ell<=1 representatives already show the mismatch; the quantity
I(m)-j-2ell takes the values -1,-16,-3,-2,-13, whereas 61 has -5.
`smooth_obstruction.py` retains the complete fourteen-path calculation and
nonzero mismatch for every candidate.

Therefore no exact common -3 companion join from 61 reaches any smaller owner,
with no forward-clock or inverse-depth bound. Nevertheless

    61 -> 92 -> 69 -> 104 -> 78 -> 19

is ordinary descent. This refutes only a mandatory fixed-companion supplier,
not a grammar allowing forward descent, changes of companion or actual-unit
information. In particular it does not replace the larger universal capture gap.
