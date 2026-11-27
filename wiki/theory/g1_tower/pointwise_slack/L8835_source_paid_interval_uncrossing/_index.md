---
name: theory/g1_tower/pointwise_slack/L8835_source_paid_interval_uncrossing
desc: |
  A fixed-source-one finite path refutes an original-source-only chronology reduction.
tags: []
sources: []
id: L8835
statement: |
  Consider any finite path of n>=1 edges with positive integer banks m_i
  and tolls C_i prime to six, m_0=M, integer D_i,K_i>=2, and
  2^K_i m_(i+1)=3^D_i m_i+C_i. Put B_j=sum_(i<j)K_i,
  E_j=sum_(i<j)D_i, X=2^B_n m_n, x_0=3^E_n M and
  x_(i+1)=2^B_i 3^(E_n-E_(i+1))C_i. Suppose log2 C_i<=951K_i/1000
  and log2 m_j-log2 M<=(log2 3-1)B_j+c for a finite c.
  Then every binary tree T partitioning these leaves obeys
  G(T)<=G_int+log2 M+log2(X/x_0). Here at a node with child subtotals
  A,B put g=gcd(A,B), H=(A+B)/g, out(z)=z with its factors 2 and 3
  removed, sm(z)=z/out(z), and Psi=log2 sm(H)-log2 out(A/g)-log2 out(B/g).
  Define G(T)=sum_nodes max(Psi-(1/100)log2 H,0). G_int is the maximum
  of G over all binary trees whose nodes contain consecutive leaves.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8835_source_paid_interval_uncrossing

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8835_source_paid_interval_uncrossing/_refutation|_refutation]]: Complete author-recorded argument for L8835.

***

## Statement and standing

The proposed bound would reduce noninterval tree gains to interval
gains plus the original source and real carry. The [_refutation.md](_refutation.md)
gives a five-edge path from M=1 with c=2, satisfying every individual
floor. A noninterval tree gains more than this whole allowance.
Standing is refuted, tier 0, author-recorded.

The useful joining divisor is an internal bank. The counterexample
does not refute a bound with additional log-clock costs, a larger
minimum-clock hypothesis, or an infinite-path exclusion.
[[research/spine_potential/pointwise_slack/trees|The tree discussion]]
states the surviving record-join gap.

## How to verify

The shared [[theory/g1_tower/pointwise_slack/evidence/_index|exact checker]]
replays the path, its c=2 envelope, all floors, and a rational dynamic
program over every interval tree. It compares the chosen noninterval
tree by integer powers; no floating comparison carries the refutation.

## Roadmap

The proposed inequality is refuted. A replacement must pay internal
bank divisors rather than only the original source and real carry.
