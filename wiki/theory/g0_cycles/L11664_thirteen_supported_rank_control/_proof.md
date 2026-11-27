---
name: theory/g0_cycles/L11664_thirteen_supported_rank_control/_proof
desc: "Exact argument and limitations of L11664."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11664_thirteen_supported_rank_control/_proof

***

The balanced word B=(1,2,1,2,2) has D=13 and phases
(319,485,367,557,421)/13. Let a proposed target have original period K<=5,
clock A and denominator 13^r, r>=0. Multiplication of its literal edges gives
2^A=product_j(3+1/x_j). Since x_j>1, the strict window is
3^K<2^A<4^K.

If r>0, its denominator divides 2^A-3^K. Modulo 13, ord(2)=12 and
3=2^4; hence A=4K modulo 12. For K=1,2,3,4,5 the possible integer A
in the strict window are respectively the empty set, the empty set, {5}, {7},
{8,9}; after imposing the congruence only (K,A)=(5,8) remains. Here
D=13, so no higher power occurs, and
[[theory/g0_cycles/L11663_balanced_minimum_maximum/_index|balanced maximum minimality]]
gives maximum at least 557/13.

If r=0, the proposed target is ordinary. The same five cells contain
exactly 131 positive compositions: 6+20+35+70. Directly evaluating
C(W) modulo D gives no zero. The complete finite enumeration, including
all last exponents and repeated presentations, is retained in the common
replay. Thus the ordinary case cannot supply a target either.

For context, an integer-valued rational polynomial on every integer tuple
cannot create a new denominator prime at a rational tuple. If p is absent
from the tuple's denominators, approximate that tuple by an integer tuple
modulo p^N, with N larger than the p-part of all coefficient denominators.
The difference of evaluations is p-integral and the integer evaluation is
integral, so the rational evaluation is p-integral too. This explains why
passing from q to q^2 does not automatically bypass this control. It is not
a theorem about operations defined only on special ordinary cycle tuples.

The control itself fails the full ordinary period and minimum restrictions;
it does not refute any supplier using those additional hypotheses.
