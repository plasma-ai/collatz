---
name: theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling
title: 'L1167: a necessary ceiling for joint Fourier decay'
desc: Conditioned geometric words and analytic nonvanishing force gamma at most I(log_2 3), and a lower ordinary-core
  growth exponent.
tags: []
sources: []
id: L1167
statement: For the joint law Phi_n in the notation page, any constants C,gamma>0 with sup_(3 not dividing xi,tau
  real)|Phi_n(xi,tau)|<=C exp(-gamma n) for all n satisfy gamma<=I(log_2 3), where I(s)=log(2/s)+(s-1)log(2(s-1)/s).
  If 0<rho<1, kappa>=0 and |Phi_n(u,tau)|<=C u^kappa rho^n for every positive odd u prime to three, n>=1 and real
  tau, then kappa>=max(0,(-log rho-I(log_2 3))/log 3). For the same joint law with base five, no positive uniform
  exponential rate exists.
status: proved
tier: 0
depends_on: []
created: '2026-10-24T19:38:39Z'
updated: 2026-10-24T19:49:20Z
---

# L1167: a necessary ceiling for joint Fourier decay

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_proof|_proof]]: A uniform composition bridge and local holomorphy give a nonnumerical necessary Fourier-rate ceiling.

***

## Statement

Use [[theory/models_computation/tao_power_rate/notation|the joint offset-size law]]
and set sigma=log_2 3 and I(s)=log(2/s)+(s-1)log(2(s-1)/s).
Every exponent gamma in the uniform joint mixing hypothesis (H) satisfies

    gamma<=I(sigma),

whose right-hand side is approximately 0.05497947. This is a necessary
upper ceiling, not an attained decay rate or a proof of positive decay.

For 0<rho<1 and kappa>=0, a bound |Phi_n(u,tau)|<=C u^kappa rho^n
uniform over all positive ordinary odd u prime to three, all n and all
twists requires

    kappa>=max(0,(-log rho-I(sigma))/log 3).

At rho=sigma-1 this restricts the open core exponent to approximately
0.43803<=kappa<0.48808. The upper limit comes from the separate sufficient
[[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_index|core-to-mixing bridge]],
not from this ceiling. The corresponding base-five joint law has no
positive uniform exponential rate.

## Standing and verification

**Proved, author-recorded (tier 0).** The
[complete argument](_proof.md) conditions on one total height, proves a
uniform composition-tail estimate, and obtains nonvanishing arbitrarily
near the critical tilt by local holomorphy. Its lower bound needs no
numerical nonvanishing premise. The odd-core consequence uses actual odd
integer lifts of the dyadic frequency.

No independent review or Lean proof is retained. Verification is by reading
the proof; the finite coefficient checks in the
[[research/models_computation/tao_power_rate/reached_energy|reached-phase research account]]
are implementation diagnostics only. Untwisted oscillation and a density
rate are not bounded below by this statement.

## Roadmap

The displayed necessity proof has no remaining author-level gap. The
[[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|uniform core estimate]]
remains open in the restricted interval. Equality with the ceiling,
extremality of dyadic frequencies, and existence of any positive joint rate
are not established.
