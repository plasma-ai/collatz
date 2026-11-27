---
name: theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge
title: 'L1161: a uniform odd-core estimate implies joint mixing'
desc: A size-twisted first-crossing identity gives a core-to-mixing exponent; exact column cancellation and inverse-dyadic tails retain their separate scopes.
tags: []
sources: []
id: L1161
statement: Set lambda=log_2 3. Suppose 1/3<r<1, 0<=kappa<-log(r)/log(3), and C<infinity satisfy |Phi_ell(u,tau)|<=C u^kappa r^ell for every ell>=1, every positive odd u prime to three and every real tau. Then (H) holds with exponent gamma=min(-log r-kappa log 3, -log r-lambda log((1+r)/(2r)))>0. The first-crossing identity, doubling identity and finite coefficient tail identities in the proof hold without this hypothesis.
status: proved
tier: 0
depends_on: []
created: '2026-10-24T15:42:17Z'
updated: 2026-10-24T15:50:50Z
---

# L1161: a uniform odd-core estimate implies joint mixing

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_proof|_proof]]: Geometric memorylessness gives the conditional exponent; coefficient telescopes give exact column and inverse-dyadic identities.

[[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/evidence/_index|evidence/]]: Finite geometric-word resets and cyclotomic checks of column, doubling, and inverse-dyadic identities.

***

## Statement

Let `Phi_n(v,tau)=E[e(-v X_n/3^n) exp(i tau A_n)]` with
`e(x)=exp(2 pi i x)` and
[[theory/models_computation/tao_power_rate/notation|the reversed offset-size law]].
Suppose `1/3<r<1`, `0<=kappa<-log(r)/log(3)` and `C<infinity`
satisfy

    |Phi_ell(u,tau)|<=C u^kappa r^ell                 (OC(r,kappa))

for every `ell>=1`, positive odd integer `u` prime to three, and real
`tau`. Then the joint mixing hypothesis (H) holds with exponent

    gamma=min(-log r-kappa log 3, I(r))>0,
    I(r)=-log r-(log_2 3)log((1+r)/(2r)).

The [[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_proof|proof]] gives exact first-crossing,
doubling, column-cancellation and inverse-dyadic tail formulas without
assuming exponential decay. Those identities do not supply their own
analytic core estimate.

## Standing and verification

**Proved conditional, author-recorded (tier 0).** The antecedent is open.
The fixed choice `r=log_2 3-1` is the
[[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|separate open odd-core hypothesis]].
The unrestricted existence of admissible parameters is equivalent to
(H): conversely (H) itself gives `kappa=0` and a sufficiently weak rate
`r` in `(1/3,1)`. No strict weakening of the density target is claimed.

The unrefereed
[[../library/rstation_2026_syracuse_fourier_renewal/_index|renewal note]]
motivates the first-crossing decomposition. Every consumed identity is
re-derived here, including the size twist. No source numerical
certificate or unproved asymptotic assertion is used.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/evidence/main.py

The check verifies finite word phase/size resets and exact cyclotomic
coefficient identities. Its
[[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/evidence/_index|scope]] does not include an asymptotic
core estimate. No independent review or Lean proof is retained.

For context, [[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150 converts (H) into the density bound]];
that downstream implication is not used to prove this claim.

## Roadmap

The conditional transfer and exact identities have no remaining
author-level gap. Proving the antecedent requires a uniform estimate for
the actual compatible phases, including ordinary core growth and all
size twists. The [[theory/models_computation/tao_power_rate/L1163_column_cancellation_countermodel/_index|column-cancellation countermodel]]
prevents replacing that estimate by scalar cancellation identities alone.
The [[research/models_computation/tao_power_rate/_index|research sketch]] retains this as an alternative
to the positive white-mark majorant.
