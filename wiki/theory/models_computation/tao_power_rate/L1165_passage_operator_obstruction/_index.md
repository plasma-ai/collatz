---
name: theory/models_computation/tao_power_rate/L1165_passage_operator_obstruction
title: 'L1165: growing passage tests do not contract every fine input'
desc: The positive integer passage operator has a polynomial primitive-character response and almost disjoint rows, even at growing logarithmic passage lengths.
tags: []
sources: []
id: L1165
statement: For each positive integer m set mu=log(4/3), delta=mu/4, x=x_m=exp(100000m), n0=floor(log(x_m)/(10 log 2)), and let k be any integer with 5m<=k<=n0-m. Put q=3^k, Q=3^(k+m), I_x=[x exp((mu-delta)m),x exp((mu+delta)m)], D_x={M positive odd with first Syracuse passage below or equal to x at time m}, and C^x f(r)=q sum_(M in D_x intersect I_x, M=r mod q) f(Syr^m(M) mod Q)/M. There are absolute C,c>0 such that the normalized primitive coefficient q^(-1)sum_r C^x f_m(r)e(-r/q), where f_m(u)=e(4^m u/Q), equals (mu/2)binom(2m-1,m-1)4^(-m)+O(exp(-c m)), uniformly in the stated k range. Moreover there is a real signed measure d on Z/q with l1 norm one and zero projection modulo 3^m such that the l1 norm of (C^x)^*d is at least mu/2-C exp(-c m). Here e(t)=exp(2 pi i t), the coefficient is normalized only by q, and the adjoint uses counting-measure pairing. These are generic input counterexamples, not a lower bound for the actual Syracuse fine-scale discrepancy.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T17:53:25Z
updated: 2026-10-24T17:53:25Z
---

# L1165: growing passage tests do not contract every fine input

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1165_passage_operator_obstruction/_proof|_proof]]: A cyclic record identity yields a central-height Fourier resonance; sparse row supports give an almost-isometric fine signed input.

***

The [[theory/models_computation/tao_power_rate/L1165_passage_operator_obstruction/_proof|weighted passage calculation]]
gives the exact limiting operator, a uniform comparison with positive
integer harmonic sums, and two obstructions to generic contraction.
One bounded endpoint character has a primitive input coefficient of
order m^(-1/2). Two inputs in the same coarse residue class can retain
almost disjoint output distributions.

These parameters lie in the finite range used by
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|the conditional density theorem]].
That theorem is application context, not a premise of this proof.
The examples do not bound the operator on the particular discrepancy
of the Syracuse law. They also do not obstruct an argument using extra
information about the particular forward-invariant bad set.

## Standing and verification

Proved, author-recorded, tier 0. No independent review or Lean proof is
retained. The proof includes the cyclic record identity, exponentially
small clipping and height tails, and finite integer counting errors.
It requires no fitted exponent.

The [[research/models_computation/tao_power_rate/phase_and_passage_tests|finite phase and passage tests]]
include exact rational checks of the cyclic identity and exploratory
integer pushforwards. Their entry point is
wiki/research/models_computation/tao_power_rate/evidence/main.py.
Finite tests check the formulas and do not replace the asymptotic proof.

## Roadmap

No author-level gap remains in this generic operator obstruction.
The [[research/models_computation/tao_power_rate/_index|remaining density-rate argument]]
must estimate the actual correlated input or use a new property of its
endpoint set. Neither implication is supplied by this result.
