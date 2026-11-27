---
name: theory/g1_tower/pointwise_slack/L8853_ordinary_source_tail_supplier
desc: |
  An open ordinary-source bound for finite real tails in the equal-clock slice.
tags: []
sources: []
id: L8853
statement: |
  There exist h>=2 and A_h>=0 such that for every positive ordinary
  integer M prime to six and every nondecreasing integer profile phi(i)>=h
  tending to infinity, there is a finite B_(M,phi) for which every
  nonempty finite path from M with D_i=K_i>=phi(i), positive integer
  banks and tolls prime to six, 2^K_i m_(i+1)=3^K_i m_i+C_i,
  and log2 C_i<=.951K_i obeys
  sum_(j<n)log2(1/r_j)<=log2 m_n+.01log2 X+A_h H_D+B_(M,phi).
  Here B_j=sum_(i<j)K_i, N=B_n, X=2^N m_n,
  H_D=sum_(i<n)(1+log2(2K_i)), eta=2^N m_n/3^N,
  r_j=eta*(3/2)^B_j-m_j for j<n, and r_n=0.
  The constant is independent of the path and its finite length.
status: open
depends_on: [L8847]
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:51:00Z
---

# theory/g1_tower/pointwise_slack/L8853_ordinary_source_tail_supplier

[[theory/g1_tower/pointwise_slack/_index|..]]

***

## Statement and standing

This statement is open. No infinite-path exclusion or keystone classification is claimed.

## How to verify

Read the exact statement and the conditional consumer below.

The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] replays the retained finite controls; finite replay is not a proof of an all-length arithmetic bound.

## Remaining input

All r_j for j<n are positive. The equal-clock slice has
eta<M+4/5 and the original envelope with c=1 automatically, as proved in
[[research/spine_potential/pointwise_slack/tails|the tail analysis]].
The profile supplier in
[[theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_index|L8846]]
implies this statement by the exact finite-tail identity, since its
amplification terms and log(eta/M) are nonnegative. Strict weakening
relative to the full target is unknown.

For an infinite path in this slice satisfying eventually
K_(i+1)>=K_i/12, the stopping theorem
[[theory/g1_tower/pointwise_slack/L8847_tail_stopping_price/_index|L8847]]
gives, uniformly for its finite prefixes,
sum log(1/r_j)>=(theta+.049)N-o(N), theta=log2(3)-1.
The asserted upper bound has leading term
(theta+.01log2(3))N, and hence excludes that restricted path. No claim
that amplification is o(N) is needed for this consumer.

The unresolved input is arithmetic about the one ordinary source.
Positive real-tail estimates alone do not prove it. Sparse endpoint
confinement does not imply confinement at omitted times, and the
amplification terms can be linear on finite CRT families; their changing
sources are not counterexamples to this statement.

## Roadmap

The displayed source-sensitive inequality remains open; its stated conditional consumer is the next arithmetic obligation.
