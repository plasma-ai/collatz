---
name: theory/g1_tower/L3821_prefix_first_packet_optimality/_proof
desc: "An actual floor word from 4099 refutes completing an optimally grouped original prefix before every future preload."
tags: []
sources: []
created: 2026-10-28T21:51:00Z
updated: 2026-10-28T21:51:00Z
---

# theory/g1_tower/L3821_prefix_first_packet_optimality/_proof

***

For a positive row with distinguished source t_0, any source-path packet
order starts from {0} and repeatedly adjoins a nonempty disjoint subset of
the remaining leaves. At A+B put g=gcd(A,B),
Q=out(A/g)out(B/g), kappa=v2(A+B)-min(v2(A),v2(B)). The active outside
product is the product of Q over merges with kappa>0. In a complete
word-derived row no carry-only merge is active, so minimizing these
source-path products minimizes over all binary addition trees.

The exact dynamic program has F({0})=1 and

    F(I)=min_(nonempty B subset I\{0}) F(I\B)*q(I\B,B),

where q=Q at an active merge and q=1 otherwise. Each predecessor is a
proper source-containing subset. Induction on its size proves that this
enumerates every packet order exactly for minimization. It uses integer
products, never floating-point comparisons. The retained evidence replays
the original shortcut orbit and each complete edge before running this
finite recurrence.


## Exact counterexample

The first five complete depth-two edges from the one integer x_0=4099 are

    (D,K,C)=(5,12,781),(3,4,1),(2,5,1),(3,4,1),(4,12,127),
    banks 1025,61,103,29,49,1.

Every edge meets the stated floor. The full row is

    2^37=132368667075+415055421+80621568
                              +143327232+169869312+4261412864.

Index these leaves t_0,...,t_5. An unrestricted optimum of 2601659362169
is attained by the following source path:

    start t_0;
    add t_3, inactive;
    add t_1, active: kappa=12, Q=77581, H=77824;
    add t_4+t_5, inactive;
    add t_2, active: kappa=25, Q=33534749, H=33554432.

In the first active merge the primitive children are 77581 and 243.
The future toll t_3 allows the original coefficient 781 to be removed by
the full gcd before the original prefix has been completed.

For each root source set I, let p be its first omitted leaf index minus
one. The claimed normal form has exact minimum

    F({0,...,p}) * Q(sum_(i in I)t_i, sum_(i not in I)t_i).

The intermediate preload is inactive. Enumerating all proper I containing
0 and using the unrestricted recurrence for each prefix gives minimum
5197043556925, strictly greater than 2601659362169. Thus even optimal
prefix completion cannot always precede the future preload. This refutes
the equality assertion, while leaving the joining-bank upper bound in
L3818 intact. It also does not assert that all trees with two active nodes
have this restricted form.

**Verification record.** Author-recorded refutation, tier 0. The portable
evidence recomputes every prefix optimum and every root partition, verifies
the full unrestricted optimum, and replays the actual original word.
No independent verification is claimed.
