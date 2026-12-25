---
name: theory/g1_tower/pointwise_slack/L8844_small_cutoff_segments
desc: |
  A source-one positive loop refutes the uniform segment estimate at every cutoff at most 41.
tags: []
sources: []
id: L8844
statement: |
  There exists B0>=0 such that every finite positive integer path
  m_0=M, 2^K_i m_(i+1)=3^D_i m_i+C_i, with all banks and tolls
  prime to six, D_i,K_i>=41 and log2 C_i<=951K_i/1000, obeys
  N-log2 M-sum_i log2 C_i
  <=(1/100)(N+log2 m_n)+(1/50)N+B0, where N=sum_i K_i.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:58:45Z
updated: 2026-12-24T10:51:36Z
---

# theory/g1_tower/pointwise_slack/L8844_small_cutoff_segments

[[theory/g1_tower/pointwise_slack/_index|..]]

***

## Exact refutation

Take M=m_i=1 and repeat the edge

```text
D=41, K=65, C=2^65-3^41=420491770248316829.
```

C is positive, odd and prime to three. The exact inequalities
C^1000<=2^(951*65) and C^100<2^(97*65) hold. The first verifies
the floor. For n repetitions the left side minus the right side
before B0 is

```text
n*((97/100)*65-log2 C),
```

which tends to infinity by the second strict inequality. The same
counterexample satisfies every smaller cutoff. Standing is
refuted, author-recorded tier 0.

## How to verify and scope

The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]]
checks the displayed powers directly, without deciding by rounded
logarithms. The loop even has c=0, but its clocks are constant.
Thus it refutes neither the growing-clock target nor
[[theory/g1_tower/pointwise_slack/L8843_source_independent_segments/_index|U
with an unspecified larger cutoff]]. It is not asserted to be an
actual Collatz cycle.

## Roadmap

This cutoff statement is refuted. The loop above forces k0>41 in any
proof of U, and the seven-edge floor cycle of
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]]
(tier 0, unreviewed) raises the requirement to k0>=100.
