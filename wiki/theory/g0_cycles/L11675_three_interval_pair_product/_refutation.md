---
name: theory/g0_cycles/L11675_three_interval_pair_product/_refutation
desc: "A literal native rotation word refutes divisibility by the product of pair commutators."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11675_three_interval_pair_product/_refutation

***

For B_0=(1,2), B_1=(2,1), B_2=(2,3), use s=3,p=7,c=2
in the three-interval rotation. The resulting literal word is

    W=(1,2,2,3,2,3,1,2,2,3,2,3,2,1,2,3,2,3,2,3).

It has D=17588699260015, C(W)=5735576165285, and gcd(D,C(W))=5.
The three pair commutators are -2,-122,-168. Their product is not
divisible by 5. At forcing d=D/5=3517739852003 the seed C(W)/5
has every literal edge prescribed by W and closes; the replay checks
the entire orbit, not only its fixed-point equation.

Thus the position-free product statement is false even for a genuine
positive native integer orbit. It does not refute an ordinary-only
supplier. The [[theory/g0_cycles/L11673_complementary_interval_exclusion/_index|complementary interval construction]]
retains the missing position and gives a different valid bound.
