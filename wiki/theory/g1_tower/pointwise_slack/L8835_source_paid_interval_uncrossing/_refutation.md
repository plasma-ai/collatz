---
name: theory/g1_tower/pointwise_slack/L8835_source_paid_interval_uncrossing/_refutation
desc: |
  Complete author-recorded argument for L8835.
tags: []
sources: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8835_source_paid_interval_uncrossing/_refutation

***

Use the five edges

```text
(D,K,C)=(4,3,7), (16,22,442421), (3,2,1), (2,3,5), (2,2,1).
m=(1,11,113,763,859,1933), B=(0,3,25,27,30,32).
```

The edge identities are exact, all banks and tolls are prime to six,
and every clock is at least two. Every floor is the integer comparison
C^1000<=2^(951K). The envelope with c=2 is the comparison
m_j 2^B_j<=4*3^B_j. The shared checker verifies these finite clauses.

After the first two edges, consider the three-edge suffix from 113.
Its leaves are 247131,81,180,32. Joining the packet 81+32=113 to
247131 gives gcd 113 and the primitive relation

```text
2187+1=2188=4*547.
```

At this node Psi=2 and H=2188. Its selective gain is
2-log2(2188)/100, approximately 1.889 bits. Adding the remaining leaf
180 contributes no positive gain. In the full path, common factors
from the initial clocks cancel at these joins and leave the same
primitive row. The first edge contributes

```text
g_0=3-log2(7)-log2(88)/100.
```

The exact interval optimum is g_0. To verify the optimum without
rounding, for every interval [s,t) put C=C_[s,t), g=gcd(m_s,C),
k=B_t-B_s, H=2^k m_t/g and

```text
R_(s,t)=2^(100k) g^200 /(m_s^100 C^100 H),
F_0=1,
F_t=max_(0<=s<t) F_s max(1,R_(s,t)).
```

Every toll-only node has zero positive gain. The remaining source
chain of any interval binary tree partitions the chronological tolls,
so this recurrence includes every such tree. Exact rational evaluation
on these five edges gives F_5=2^300/(7^100*88)=2^(100g_0).

The selected noninterval tree has gain at least
g_0+2-log2(2188)/100. Its gain advantage exceeds the entire source
and carry allowance because M=1 and

```text
2^200/2188 > ((2^32*1933)/3^27)^100.
```

The latter is an exact integer-power comparison. The carry is about
0.123 bits, whereas the gain advantage exceeds 1.88 bits. This refutes
the displayed universal finite-path statement.

The source is the same ordinary integer one throughout this witness.
No finite CRT source is substituted for an infinite source. Only a
finite h=2 control is claimed, and no Collatz word realization is
asserted. The three-edge suffix is a smaller counterexample if the
log M charge is omitted.

**Verification record.** Author refutation with a deterministic exact
checker; no independent review or Lean proof is asserted.
