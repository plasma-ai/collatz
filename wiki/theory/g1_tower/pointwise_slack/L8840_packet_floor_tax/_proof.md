---
name: theory/g1_tower/pointwise_slack/L8840_packet_floor_tax/_proof
desc: |
  Complete author-recorded argument for L8840.
tags: []
sources: []
created: 2026-10-28T04:58:45Z
updated: 2026-10-28T05:10:19Z
---

# theory/g1_tower/pointwise_slack/L8840_packet_floor_tax/_proof

[[theory/g1_tower/pointwise_slack/L8840_packet_floor_tax/_index|Statement and standing]]


## Valuations and the last term

Write T_I=sum_(i in I)x_(i+1). The least binary valuation occurs only
at i=l and equals B_l. The least ternary valuation occurs only at
i=u and equals E_n-E_(u+1). Thus

```text
P_I=T_I/(2^B_l 3^(E_n-E_(u+1))).
```

The contribution of its last positive term is
2^(B_u-B_l)C_u, proving the first bound. Positivity and unit tolls
are essential here. Subtracting the original toll logarithms gives

```text
Delta_I >= sum_(l<=i<u)K_i-sum_(i in I,i<u)log C_i
         = sum_(i in I,i<u)(K_i-log C_i)+H_I.
```

Under the individual floors every selected nonfinal term is at least
(49/1000)K_i. Summing over a partition counts each selected index
exactly once, either as a packet tip or as a nonfinal index. Hole
clocks can occur in several spans and are charged in every such span.
This proves the stated sum of taxes.

Without using the floors, sum the first lower bound for log P_I.
The identity

```text
sum_I(B_(max I)-B_(min I))
  = N-sum_I K_(max I)+sum_I H_I
```

proves the last conclusion. In particular, if the packet-tip clocks
sum to o(N), the compressed deficit has no positive linear lower
bound inherited merely from the original floors.

## Complete replacement identity and scope

With Lambda=N-log M-sum_i log C_i and
Lambda_collapsed=N-log M-sum_I log P_I, exactly

```text
Lambda=Lambda_collapsed+sum_I Delta_I.
```

A toll-only subtree may therefore be collapsed algebraically, but
its Delta_I must remain in an upper estimate of Lambda. No comparison
of different fixed-dimensional constants, and no classification of
useful arbitrary trees, follows. The native minus relation has signed
summands and loses the positivity step. For multiplier five, the
analogous valuation proof removes two and five and needs that map's
own floor margin. Finite generalized paths need not be Collatz orbits.
