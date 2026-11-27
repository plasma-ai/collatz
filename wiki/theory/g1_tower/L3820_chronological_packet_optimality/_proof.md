---
name: theory/g1_tower/L3820_chronological_packet_optimality/_proof
desc: "An actual floor word from 379 refutes equality between chronological and unrestricted positive packet costs."
tags: []
sources: []
created: 2026-10-28T21:51:00Z
updated: 2026-10-28T21:51:00Z
---

# theory/g1_tower/L3820_chronological_packet_optimality/_proof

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

From the one original integer x_0=379, with deep-run threshold two, the
complete edges (D,K,C) and normalized banks are

    (2,3,1),(4,9,37),(4,7,31),(4,10,133),
    95,107,17,11,1.

Every edge meets the stated floor. Their full row is

    2^29=454382055+531441+1942056+10285056+69730304.

The unrestricted recurrence gives 536339471. It is attained by adding
all tolls except the first to the source (inactive), then adding 531441=3^12
in the sole active merge. The gcd is one and Q=2^29-3^12=536339471.

Chronological orders are exactly consecutive toll-block partitions. With
P_i=t_0+...+t_i, their recurrence is

    G(0)=1,
    G(k)=min_(0<=i<k) G(i)*q(P_i,P_k-P_i).

For k=1,2,3,4 the exact values are 95,35815,14963735,7836441415.
In particular the chronological minimum is strictly greater than the
displayed unrestricted cost. The claim is refuted. The final cost is still
close to the full binary clock in logarithmic size; this finite example
asserts no asymptotic fractional saving.

**Verification record.** Author-recorded refutation, tier 0. The portable
evidence checks the word, floor and both exact minima. No independent
verification is claimed.
