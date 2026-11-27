---
name: theory/models_computation/tao_power_rate/L1163_column_cancellation_countermodel
title: 'L1163: column cancellation alone does not force exponential decay'
desc: A coefficient-array model satisfies the exact column sum rule and geometric size bounds, with superpolynomial but nonexponential twisted row norms.
tags: []
sources: []
id: L1163
statement: Fix a positive odd u prime to three and E_j=e(-u(1-3^(-j))/4). There exist complex arrays c_j(A), j>=1,A>=0, vanishing for A<j, with |c_j(A)|<=binom(A-1,j-1)2^(-A) for A>=j, such that sum_{j=1}^A E_j^(-1)c_j(A)=-1/2 for A=1 and zero for A>=2. Their row norms decay faster than every inverse power of j but not at any positive exponential rate; the same failure holds for sup_{|z|=1}|sum_A c_j(A)z^A|. These arrays are a scalar countermodel, not the Syracuse law.
status: proved
tier: 0
depends_on: []
created: '2026-10-24T15:42:17Z'
updated: 2026-10-24T15:50:50Z
---

# L1163: column cancellation alone does not force exponential decay

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1163_column_cancellation_countermodel/_proof|_proof]]: Two adjacent depths cancel at every height while their individual norms have stretched-exponential decay.

[[theory/models_computation/tao_power_rate/L1163_column_cancellation_countermodel/height_norms|height_norms]]: Arbitrarily high starting heights reproduce a cold block even at core one; a linear height tilt alone loses its gain by Jensen.

***

## Statement and scope

Fix a positive odd integer `u` prime to three and let
`E_j=e(-u(1-3^(-j))/4)`. There are complex coefficient arrays satisfying
the exact column rule

    sum_(j=1)^A E_j^(-1)c_j(A)=-1/2 if A=1, else 0,

the support restriction `c_j(A)=0` for `A<j`, and the full geometric
envelope `|c_j(A)|<=binom(A-1,j-1)2^(-A)` for `A>=j`, whose row norms
are superpolynomially small but not exponentially small.
The same holds for their largest size twist.

These arrays are not asserted to arise from a common Syracuse law or
from actual compatible word phases. They refute an implication from the
listed scalar inputs alone, not the
[[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|actual uniform core estimate]].
The relevance is that [[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_index|the renewal algebra supplies exactly such column identities]].
That algebra is context for the countermodel, not a premise needed to
verify its explicit construction.

## Standing and verification

**Proved, author-recorded (tier 0).** The
[[theory/models_computation/tao_power_rate/L1163_column_cancellation_countermodel/_proof|explicit two-term construction]] gives every
coefficient and verifies all quantifiers. A separate
[[theory/models_computation/tao_power_rate/L1163_column_cancellation_countermodel/height_norms|height-norm obstruction]] explains why
an unrestricted fixed-block operator norm also loses the needed input.
Neither result rules out a proof using reachable heights and the actual
phase correlations. No independent review or Lean proof is retained.

The construction is elementary and needs no numerical certificate.
The evidence for L1161 additionally checks its telescoping coefficient
pattern with rational coefficients; that finite check does not replace
the nonexponential sequence in the proof here.

## Roadmap

There is no remaining author-level gap in this countermodel. A positive
core estimate must use further compatibility beyond these scalar
identities. The [[research/models_computation/tao_power_rate/_index|research sketch]] identifies that
missing input without treating this countermodel as an actual-frequency
obstruction.
