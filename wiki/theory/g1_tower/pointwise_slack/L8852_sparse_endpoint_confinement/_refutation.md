---
name: theory/g1_tower/pointwise_slack/L8852_sparse_endpoint_confinement/_refutation
desc: |
  Complete author-recorded argument for L8852.
tags: []
sources: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:47:00Z
---

# theory/g1_tower/pointwise_slack/L8852_sparse_endpoint_confinement/_refutation

***

The one-edge path M=5, D=K=3, C=1 has final bank 17, since
8*17=27*5+1. Its source, bank and toll are positive and prime to six;
its floor holds and its envelope has c=1. Here

```text
eta=136/27,   r_0=1/27,   r_1=0,
{(3/2)eta}=5/9>1/2.
```

The omitted time t=1 disproves the statement. More generally, whenever
m_j is odd and 0<r_j<1/3, the first omitted fractional part is
1/2+(3/2)r_j. Endpoint smallness therefore cannot supply an all-time
small-band hypothesis.

Coarsening one step to multiplier 3^K/2^K does not remove the issue.
The natural floor-tail width is of order 2^(-(theta+.049)K), while
single-step interval decoupling at denominator 2^K requires width at
most 2^(-K). Their ratio grows exponentially. The equal-clock controls
in [[theory/g1_tower/pointwise_slack/L8848_local_tail_amplification/_index|L8848]]
have 2^K r_1=2^K C_1/3^K>1 for large K and test this precise failure.
A theorem controlling the growing coarse alphabet from one ordinary
source is not supplied by the sparse endpoint condition.
