---
name: theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_proof
desc: |
  The small-source supplier implies growing-path exclusion directly and a stronger uniform floor-cycle mean bound.
tags: []
sources: []
created: 2026-10-28T12:48:46Z
updated: 2026-10-28T12:48:46Z
---

# theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_proof

***

Assume the displayed finite-path inequality, without claiming its existence.
All logarithms are base two. Put a=log 3, theta=a-1, delta=.01 and rho=.049.

For a hypothetical target path from M, define N=sum K_i, E=sum D_i,
X=2^N m_n, Lambda=N-log M-sum log C_i and H=sum(1+log(D_i+K_i)).
Positive affine expansion and the envelope give

```text
aE+log M<log X<=aN+log M+c,
E<=N+c/a,
Lambda-delta log X>=(rho-delta*a)N-(1+delta)log M-delta*c.
```

As K_i tends to infinity, n/N tends to zero. Concavity gives
H<=n[1+log((2N+c/a)/n)]=o(N). Since M is fixed,
N>=lambda0 max(1,log M) eventually. Apply the assumed inequality to
these whole prefixes and divide by N. Its right allowance tends to
epsilon, strictly below rho-delta*a, a contradiction. No blocking,
fixed-depth compactness or dimension-uniform source theorem was used.

For a cycle with t edges through bank b, write N0=sum K_i, E0=sum D_i,
Q0=N0-sum log C_i and H0=sum(1+log(D_i+K_i)). Its r repetitions have
Lambda=r Q0-log b, log X=r N0+log b and H=r H0. The source/span
condition eventually holds. Divide the assumed inequality by r and let
r tend to infinity to obtain

```text
Q0 <= (delta+epsilon)N0+A H0.
```

Positivity of the cycle expansion gives aE0<N0. The floor gives
Q0>=rho N0. With kbar=N0/t, concavity yields
H0/t<=1+log((N0+E0)/t)<1+log((1+1/a)kbar). Combining these inequalities
proves the asserted mean bound. Its left coefficient is positive because
epsilon<rho-delta*a<rho-delta. Linear growth exceeds logarithmic growth,
so the allowed kbar values have a finite upper bound depending only on A
and epsilon. If A=0 there are no such cycles.

This uniform mean bound is an additional consequence, stronger than a
bank-dependent bound on minimum K. A single repeated cycle does not satisfy
K_i tending to infinity. The fixed-bank ladder implication remains separately
recorded in L8851. Neither that required consequence nor this stronger one
has been discharged unconditionally.
