---
name: theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/finite_samples
title: Finite marked-weight enclosures
desc: Exact finite comparison of complete weights, unweighted-prefix suffixes, and the determined-phase count.
tags: []
sources: []
created: '2026-10-24T15:44:18Z'
updated: '2026-10-24T15:44:18Z'
---

# Finite marked-weight enclosures

***

Fix `epsilon=1/256`, `J=floor(n/2)`, and
`t=floor(17J/20)`. Three expectations are compared: the complete `G_n`,
the suffix weight `R_(n,t)`, and the determined-phase weight `D_n`.
All use the actual marked event `b_j=3`, not an independently sampled
subset of points.

## Inputs

For each `n` in `40,80,160,200` use the four frequencies

    1,
    2^k mod 3^n,                   k=floor(log_2(3^n))-8,
    13*2^max(0,k-4) mod 3^n,
    2^(4t+kc) mod 3^n,             kc=max(0,floor(log_2(3^(n-2t)))-8).

Two additional inputs are the actual L1155 resonances with
`(n,D)=(53,84),(306,485)`: put `q=3^n`, `r=2^D-q`,
`d1=floor(log_2(q/(256|r|)))`, and `xi=r 2^(2+d1) mod q`.
The retained height is `H=4n+32` in all eighteen rows.

## Exact arithmetic

Write the truncated height mass after `j` pairs as `I_j(y)/2^(y+j)`.
The initial value is `I_0(0)=1`. A transition is

    I_j(y)=2 sum_(b>=2)(b-1)I_(j-1)(y-b)
             -2 1_(the point is active and white) I_(j-1)(y-3).

The subtraction halves the contribution of the marked increment three.
The active predicate is respectively always true, `j>t`, or
`y-1>=ceil(n log_2 3)+8`. Two prefix sums evaluate the convolution;
all colors are computed as exact modular inequalities. The omitted
probability is at most

    P(B_J>H)=2^(-H)sum_(h=0)^(2J-1)binom(H,h).

Since each weight lies in `[0,1]`, the retained mass is a lower bound
and adding this tail is an upper bound. Both share denominator `2^(H+J)`.
The asset keeps the exact numerators; the entry point redoes the complete
calculation and independently enumerates small words.

For orientation, at `n=200` the late-lift input has approximate upper
values `0.00009935` for `G_n`, `0.2872` for `R_(n,t)`, and `0.2785`
for `D_n`. These rounded values describe only this input. The exact
central-atom inequality of
[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/_proof|the suffix-reset proof]] explains why discarding prefix
weights can leave a large late trap; it does not bound the weighted
maximum. No fitted exponent or claim about unsampled frequencies is made.

The [[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/evidence/_index|evidence account]] gives the command and full
finite domain. The identity and asymptotic equivalence are proved on
[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/_index|the claim page]] independently of these samples.
