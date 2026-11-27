---
name: theory/g1_tower/pointwise_slack/L8849_flat_packet_barrier/_proof
desc: |
  Complete author-recorded argument for L8849.
tags: []
sources: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:47:00Z
---

# theory/g1_tower/pointwise_slack/L8849_flat_packet_barrier/_proof

***

## Full gcd and packet endpoints

The source leaf is odd; the packet containing the last toll has
3-adic valuation zero. Therefore the full gcd g is prime to six.
Since g divides 3^E_n M it divides M. It also divides the full sum
X=2^N m_n, and so divides m_n. Thus H>=2^N.

For a packet with first index l and last index u, the distinct increasing
2-adic valuations of its terms show that its 2-adic valuation is B_l.
The distinct decreasing 3-adic valuations show that its 3-adic valuation
is E_n-E_(u+1). Removing both factors and retaining just the last positive
term gives

```text
out(P_I)>=2^(B_u-B_l) C_u.
```

The span clock B_u-B_l includes every packet index except its tip and
also every omitted index in the span. Summing these span clocks over a
partition counts every nontip K at least once. Hence

```text
sum_l(B_(u_l)-B_(min I_l)) >= N-sum_l K_(u_l).
```

Insert the packet lower bounds into psi. This proves the first claimed
upper bound. Then use log C_u>=0 and g<=M for the second.

## Certificate consequence and exact limitation

There are d-1 tips. For fixed d,M, the last upper bound is o(N) under
max K_i=o(N). Since log H>=N, epsilon log H+c_d eventually exceeds it,
even for negative fixed c_d. This is uniform over all partitions because
the upper bound is independent of their choice apart from their tips.

The theorem concerns this specified flat positive certificate with the
source alone. It is not a statement about all subtotal trees, arbitrary
Subspace Theorem certificates, signed relations, or source-containing
packets. Such packets retain their actual subtotal and full gcd. The
[[theory/g1_tower/pointwise_slack/L8835_source_paid_interval_uncrossing/_index|internal-113 control]]
shows why those banks cannot simply be replaced by M.

The slow-clock hypothesis max K_i=o(N) is explicit. It is not asserted
for every admissible target path. The bound uses actual tip deficits,
not rho times their clocks: the floor is a lower bound on a deficit and
cannot be substituted into this upper bound. The evidence checks 240
partitions on the six retained exact fixtures, including full gcds and
integer comparisons. Positivity is essential to the terminal-term bound;
native minus does not satisfy it.
