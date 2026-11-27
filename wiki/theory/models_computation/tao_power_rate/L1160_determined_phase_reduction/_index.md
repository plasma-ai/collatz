---
name: theory/models_computation/tao_power_rate/L1160_determined_phase_reduction
title: 'L1160: determined-phase contraction retains the full weighted gap'
desc: Exact binary phase reading after a global cutoff; exponential decay of its marked suffix weight is equivalent to decay of the full positive majorant.
tags: []
sources: []
id: L1160
statement: Fix L>=7, epsilon=2^(-L), K_n=ceil(n log_2 3), and let W_n be the white marked-pair count. Let W_D count only those marked white pairs (j,B_j) with B_j-1>=K_n+L and D_n(xi)=E[2^(-W_D)]. Uniform exponential decay of D_n over primitive frequencies is equivalent to uniform exponential decay of G_n=E[2^(-W_n)]. For lambda/2<alpha<1, t=floor(alpha n/2), m=n-2t, one has G_n<=D_n<=sup_eta G_m(eta)+C exp(-c n). If R_(n,t) counts only marks after t, then R_(n,t)(xi)=E G_m(xi 2^(-B_t)), and p_t sup G_m<=sup R_(n,t)<=sup G_m for m>=2,t>=1, where p_t=binom(4t-1,2t-1)2^(-4t) is comparable to t^(-1/2).
status: proved
tier: 0
depends_on:
- L1157
created: '2026-10-24T15:42:17Z'
updated: 2026-10-24T15:50:50Z
---

# L1160: determined-phase contraction retains the full weighted gap

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/_proof|_proof]]: A Chernoff cutoff and exact suffix reset give equivalence; a central prefix atom prevents more than polynomial supremum smoothing.

[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/evidence/_index|evidence/]]: Global binary blocks, counterexamples, independent positive-word sums, and finite enclosures for three marked weights.

[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/finite_samples|finite_samples]]: Exact finite comparison of complete weights, unweighted-prefix suffixes, and the determined-phase count.

[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/phase_reading|phase_reading]]: A global cutoff makes the binary blocks exact; local carry and sloping triangle exits require separate treatment.

***

## Statement

Use [[theory/models_computation/tao_power_rate/notation|the paired offset notation]], with
`lambda_0=log_2 3`, `J=floor(n/2)`, `b_j=a_(2j-1)+a_(2j)`, and
`B_j=sum_(h<=j)b_h`. Fix an integer `L>=7`, so
`epsilon=2^(-L)<1/100`, and put `K_n=ceil(n lambda_0)`.
Let `W_D` count marked white points satisfying `B_j-1>=K_n+L`, and set
`D_n(xi)=E[2^(-W_D)]`. Let `G_n=E[2^(-W_n)]` and
`g_n=max_(3 not dividing xi) G_n(xi)`.

For fixed `lambda_0/2<alpha<1`, put `t=floor(alpha n/2)` and `m=n-2t`.
There are positive constants `C,c`, depending on `L,alpha`, such that

    G_n(xi)<=D_n(xi)<=g_m+C exp(-c n).                 (1)

Thus uniform exponential decay of `D_n` is equivalent to that of `G_n`.
It is also equivalent to some uniform estimate
`P(W_D<=delta n)<=C exp(-c n)` with `delta,c>0`.

For any integers `t>=1, m=n-2t>=2`, let `R_(n,t)(xi)` be the expectation
of `2^(-V)`, where `V` counts only marked white points with `j>t`. Then

    R_(n,t)(xi)=E[G_m(xi 2^(-B_t) mod 3^m)],
    p_t g_m<=max_xi R_(n,t)(xi)<=g_m,
    p_t=binom(4t-1,2t-1)2^(-4t) comparable to t^(-1/2). (2)

## Standing and scope

**Proved, author-recorded (tier 0).** The
[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/_proof|proof]] retains the actual marking event and the
same frequency at the suffix conductor. The
[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/phase_reading|phase formulas]] justify the global
binary-reading cutoff and give exact counterexamples to two stronger
reading and stopping assertions.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_index|L1157 supplies the exact positive majorant and its implication for joint mixing]].
Equation (1) does not assert equivalence with (H), which might follow from
complex cancellation without exponential decay of this majorant.
The constants in the two equivalent exponential bounds may differ.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/evidence/main.py

The check recomputes exact block identities, independent small word sums,
two counterexamples, and the retained finite enclosures. Its scope is in
[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/evidence/_index|the evidence account]]. It proves no
uniform rate. No independent review or Lean proof is retained.

## Roadmap

The equivalence and suffix identity have no remaining author-level gap.
Uniform exponential contraction remains open. The
[[research/models_computation/tao_power_rate/_index|research sketch]] explains why a successful proof must
keep the weight paid before a late trap is reached.
