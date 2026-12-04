---
name: theory/g1_tower/pointwise_slack/L8858_shifted_geometric_bank_ledger/_proof
desc: |
  Geometric cuts of the shifted cumulative clock retain every boundary bank at a fixed fractional total price.
tags: []
sources: []
created: 2026-10-28T12:48:46Z
updated: 2026-10-28T12:48:46Z
---

# theory/g1_tower/pointwise_slack/L8858_shifted_geometric_bank_ledger/_proof

***

All logarithms are base two. This is an author-recorded bookkeeping proof;
it supplies no arithmetic estimate inside a block.

For an arbitrary partition, each interior bank occurs once as a block source
and once as a block terminal. Expanding definitions gives exactly

```text
sum_k Lambda_k = N-log M-sum_i log C_i-L,
sum_k log X_k = N+log m_n+L.
```

No boundary bank or source coefficient is removed. In particular, summing
Lambda_k<=delta log X_k+F_k gives
Lambda<=delta log X+sum F_k+(1+delta)L.

The envelope and the choice of b give

```text
max(1,log m_j) <= theta(B_j+b).
```

Since every K_i>=2, B_j tends to infinity and every stopping index exists.
Write S_k=B_(t_k)+b. Then S_(k+1)>=R S_k and

```text
s_k=S_(k+1)-S_k >= (R-1)S_k
    >= (R-1)max(1,log m_(t_k))/theta.
```

At a completed stopping index n=t_q, S_q=N+b. The geometric series gives
sum_(1<=k<q)S_k<=S_q/(R-1), proving the charge bound. Also
S_q>=R^q S_0=R^q b, proving the bound on q. All arguments allow arbitrary
overshoots. An appended terminal remainder need not satisfy the span bound.
The choice b=2 ceil(max(1,log M+c)) works because theta>1/2.

The pointwise toll floor and growing individual clocks are not needed for
this lemma. They are needed for the intended exclusion consumer. The
[[research/spine_potential/pointwise_slack/spans|supplier analysis]] retains
that separation, including the direct original-prefix consumer.
