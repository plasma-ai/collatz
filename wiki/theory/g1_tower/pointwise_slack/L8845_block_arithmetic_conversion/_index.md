---
name: theory/g1_tower/pointwise_slack/L8845_block_arithmetic_conversion
desc: |
  The open arithmetic conversion after complete geometric boundary costs have been separated.
tags: []
sources: []
id: L8845
statement: |
  There exist h>=2 and A_h>=0 such that for every positive integer M
  prime to six and every c>=0 there is a finite B_(M,c) for which
  every finite path 2^K_i m_(i+1)=3^D_i m_i+C_i from m_0=M,
  with positive integer banks and tolls prime to six, D_i,K_i>=h,
  log2 C_i<=951K_i/1000, and
  log2 m_j-log2 M<=(log2 3-1)sum_(i<j)K_i+c, obeys
  Lambda<=(1/100)log2 X+P_res(Pi)+A_h sum_i(1+log2(K_i+1))+B_(M,c).
  Here N=sum_i K_i, X=2^N m_n, Lambda=N-log2 M-sum_i log2 C_i,
  P_res is the complete residual defined in L8842, and Pi is the
  backward partition choosing the largest s<t with 60 B_s<=B_t.
  All constants are independent of the finite path and its length.
status: open
depends_on: [L8842, L8834]
created: 2026-10-28T04:58:45Z
updated: 2026-10-28T08:51:00Z
---

# theory/g1_tower/pointwise_slack/L8845_block_arithmetic_conversion

[[theory/g1_tower/pointwise_slack/_index|..]]

***

## Exact remaining gap

[[theory/g1_tower/pointwise_slack/L8842_complete_block_heights/_index|L8842]]
constructs and prices the complete data. It does not prove this
inequality, denoted AC. The frame still has one coordinate per toll,
and its full projective height still includes the ternary clock.
The relation rows depend on the point and vanish there; they cannot
be substituted as fixed height-one forms in an arithmetic theorem.

## Conditional consequence

The complete residual bound gives
P_res<=aN/59+O_(M,c)(log N)+R_n, a=log2(3). Under the floors,
[[theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget/_index|L8834]]
supplies R_n=o(n) when K_i tends to infinity. The log-clock sum is
o(N). The floors and envelope then imply

```text
.049N-log M <= Lambda
  <= (.01a+a/59)N+o(N).
```

Since .01a+a/59<.049, AC would exclude the specified infinite
paths. This is a sufficient implication, not an equivalence or a
claim of a strictly weaker keystone. The separate reduction from
an actual orbit remains outside this argument.

[[research/spine_potential/pointwise_slack/blocks|Finite first tests]]
retain all constants as unknown: the 256-edge fixture gives a
nonzero required coefficient when B_(M,c) is artificially set to zero,
but refutes no possible A_h or B_(M,c).

## Roadmap

For a repeated cycle, R_n=r(N_0-aE_0) is linear in its repetition
count. Retaining that carry in L8842 shows that AC forces
(.039-a/59)(N_0/t)<=A_h[1+log(N_0/t+1)]+g_h, where
g_h=-log(1-2^(-.049h)). It therefore bounds floor-cycle mean clock.
The [[research/spine_potential/pointwise_slack/profiles|scope analysis]]
keeps the complete derivation and separates this from the target's
fixed-bank minimum-K consequence. No single repeated cycle tests the
target's K_i tending to infinity condition.

The active profile-dependent alternative AC_phi keeps the full P_res,
requires K_i>=phi(i) and permits B_(M,c,phi). It is not substituted
into this unprofiled statement. Its proof remains open as well.

Prove a length-independent arithmetic conversion, or replace it with
a source-chain construction that pays all record divisors. Complete
boundary accounting alone leaves this step open.
