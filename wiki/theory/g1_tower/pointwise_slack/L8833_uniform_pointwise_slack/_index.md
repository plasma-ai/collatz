---
name: theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack
desc: |
  An open finite-prefix price bound sufficient to exclude the specified infinite paths.
tags: []
sources: []
id: L8833
statement: |
  There exist an integer h>=2 and a finite A_h>=0 such that for each positive
  integer M prime to six and each real c>=0 there is a finite B_(M,c) with the
  following property. Every finite path of positive integer banks m_i and
  tolls C_i prime to six, m_0=M, 2^K_i m_(i+1)=3^D_i m_i+C_i,
  integer clocks D_i,K_i>=h, log2 C_i<=951K_i/1000, and
  log2 m_j-log2 M<=(log2 3-1)sum_(i<j)K_i+c obeys
  N-log2 M-sum_i log2 C_i-(1/100)log2(2^N m_n)
  <=A_h sum_i(1+log2(K_i+1))+B_(M,c), where N=sum_i K_i.
status: open
depends_on: []
created: 2026-10-28T02:39:59Z
updated: 2026-12-24T10:51:36Z
---

# theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack

[[theory/g1_tower/pointwise_slack/_index|..]]

***

## Statement and significance

The frontmatter states a proposed bound uniform in the number of edges and
in the particular finite path. This finite-prefix form is a sufficient
supplier, not a claimed equivalence with an infinite-path exclusion.
All logarithms below are base two. Put a=log2(3), rho=49/1000 and
delta=1/100. Along an infinite path with K_i tending to infinity, the
left side is at least

```text
(rho-delta*a)N-(1+delta)log M-delta*c.
```

Its coefficient of N is positive: a<2, so rho-delta*a>29/1000.
For every epsilon>0, all but finitely many clocks obey
1+log(K_i+1)<=epsilon*K_i. Thus the proposed right side is o(N).
The bound would exclude every such infinite path. It is not proved.

The [[research/spine_potential/pointwise_slack/_index|proof sketch]] records
the precise integer-path model and the missing arithmetic construction.
The constants from fixed-dimensional S-unit estimates are not uniform in
the number of tolls and do not establish this statement.

## Standing and verification

This unprofiled statement also forces a uniform bound on cycle mean K:
repeating a floor cycle gives .99N_0-log P<=A_h sum(1+log(K_i+1)).
Replacing the entropy by sum(1+log(D_i+K_i)) keeps this extra cycle
consequence. The [[research/spine_potential/pointwise_slack/profiles|scope
analysis]] gives the full derivation and distinguishes it from the
fixed-bank minimum-K consequence already contained in the target.
No single repeated cycle tests K_i tending to infinity.

The active lower-profile supplier permits B_(M,c,phi) and requires
K_i>=phi(i) with phi tending to infinity. Its conditional equivalence
to the exclusion is [[theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_index|L8846]].
That separate statement does not change this card's quantifiers.

Open. Neither a finite path census nor the surviving tree identities
warrants this bound. No equivalence or strictly weaker keystone
classification is asserted.

## Roadmap

Construct a length-independent estimate retaining the source, every
internal bank, every joining gcd, and every individual toll floor;
or refute this finite-prefix supplier with one fixed pair (M,c).
This supplier and the open
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]]
are not both true: unit-toll cycles at unbounded depth have unbounded
mean clock, which breaks every A_h. This is
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]]
(tier 0, unreviewed), and it proves neither statement.
An exclusion of the infinite model would still require its separate
connection to Collatz orbits before settling a Collatz target.
