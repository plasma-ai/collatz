---
name: theory/models_computation/tao_power_rate/L1168_reached_energy_observation
title: 'L1168: reached energy loss and a conditional mixing criterion'
desc: Exact geometric-filter dissipation charges nonzero phases; a late observation gives joint mixing, while failure
  forces actual near-invariant height vectors.
tags: []
sources: []
id: L1168
statement: Fix n>=1 and primitive xi modulo 3^n. For c_j(A)=E[e(-xi Y_j/3^n)1_(A_j=A)], g_j(A)=e(-xi 2^(-A)/3^(n-j+1)),
  E_j=sum_A|c_j(A)|^2 and W_j=sum_A|1-g_j(A)|^2|c_j(A)|^2, one has W_j<=5(E_(j-1)-E_(j+1)) for 1<=j<n. If some log_2(3)/2<alpha<1
  and delta,eta>0 satisfy E_j>=exp(-eta n) implies W_j>=delta E_j uniformly in primitive xi and ceil(alpha n)<=j<n
  for all sufficiently large n, then (H) holds. Uniform positive exponential decay of E_n is equivalent to (H).
  If (H) fails, a sequence of actual frequencies has L_n=log(1/E_n)=o(n), sum_(j=1)^(n-1)W_j/E_j<=20L_n and sum_(j=1)^(n-1)||D(c_j/sqrt(E_j))||_2^2<=(9/2)L_n,
  and its normalized quadratic height law is concentrated at A=2j+o(n) uniformly in j<=n.
status: proved
tier: 0
depends_on: []
created: '2026-10-24T19:38:39Z'
updated: 2026-10-24T21:09:00Z
---

# L1168: reached energy loss and a conditional mixing criterion

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_proof|_proof]]: Exact inverse-filter identities, a height cutoff, and a failure profile for the actual joint Fourier law.

***

## Statement

With [[theory/models_computation/tao_power_rate/notation|the joint law]],
retain actual untwisted height coefficients c_j(A) at ambient conductor n.
Set E_j=sum_A|c_j(A)|^2, g_j(A)=e(-xi 2^(-A)/3^(n-j+1)), and
W_j=sum_A|1-g_j(A)|^2|c_j(A)|^2. The discrete derivative is
Dv(A)=v(A+1)-v(A). For 1<=j<n,

    W_j<=5(E_(j-1)-E_(j+1)).

Fix sigma/2<alpha<1, sigma=log_2 3. A sufficient open observation is
that some delta,eta>0 satisfy, uniformly for all primitive xi and all
ceil(alpha n)<=j<n once n is sufficiently large,

    E_j>=exp(-eta n) implies W_j>=delta E_j.          (O)

Under (O), the energy exponent can be taken as
min(eta,((1-alpha)/2)log(1+delta/5)); the proof transfers any positive
energy exponent to a positive exponent for the complete joint law.
Existence of uniform positive exponential decay of terminal E_n is
equivalent to (H).

If (H) fails, a sequence of actual frequencies satisfies L_n=log(1/E_n)=o(n),

    sum_(j=1)^(n-1) W_j/E_j<=20L_n,
    sum_(j=1)^(n-1)||D(c_j/sqrt(E_j))||_2^2<=(9/2)L_n.

For each fixed epsilon>0 its normalized quadratic mass outside
|A-2j|<=epsilon n tends to zero exponentially, uniformly in j<=n.
The [proof](_proof.md) gives the exact quantitative interpretation and
the concentration near phase zero for all but o(n) columns.

## Standing and verification

**Proved implications, author-recorded (tier 0).** Observation (O) remains
open. The theorem neither excludes the described reached profile nor
proves exponential mixing. The proof is elementary filter algebra,
height truncation, and Chernoff bounds. No independent review or Lean proof
is retained. The
[[research/models_computation/tao_power_rate/reached_energy|finite actual-state tests]]
retain counterexample searches and rounding limits separately from this
proof.

The [[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|conditional density theorem]]
would consume (H) downstream; it is not a premise of the present result.

## Roadmap

No gap remains in the displayed conditional deductions. A proof of (O),
an accumulated observation, or exclusion of the simultaneous actual-state
profile would close the mixing input. The common xi and reachability from
c_0 are essential unresolved restrictions; unrelated favorable residues
or arbitrary inputs do not settle them.

The [[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_index|quadratic path extension supplies an exact terminal-conditioned path and a sufficient entropy bound]]
without assuming an unconditioned height law for the surviving energy.
Its global observation remains open.
