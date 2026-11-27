---
name: theory/models_computation/L1004_continuous_profile_potential_obstruction
title: "L1004: continuous-profile potential obstruction"
desc: "A high-mass coherent segment shows that every stated continuous-profile supersolution spends its initial conductor charge."
tags: []
sources: []
id: L1004
statement: "For primitive centered residues r modulo 3^N define d(r)=v2(r), R(r)=r/2^d(r), r_b=center_(3^(N-2))(r 2^(-b)), and (K_N g)(r)=sum_(b>=2)(b-1)2^(-b) phi_(N-2)(r_b)g(r_b). Choose consistently either phi_N(r)=exp(-sin^2(pi r/3^N)/4) or phi_N(r)=1-sin^2(pi r/3^N)/4. Suppose W_N(r)>0, m>=1 is fixed, delta is real, and K_N K_(N-2)...K_(N-2m+2)W_(N-2m)(r)<=exp(-delta)W_N(r) for every N>=2m+1 and every primitive centered r. If f is continuous on {(x,y):x,y>=0, x log 2+y<=log 3} and log W_N(r)=N f(d(r)/N,log|R(r)|/N)+o(N) uniformly in r, then delta/(2m)<=f(0,0). Consequently any uniform upper bound W_N(r)<=exp((kappa+o(1))N) has delta/(2m)<=f(0,0)<=kappa, and this certificate yields no positive uniform exponential decay rate."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T22:55:26Z
updated: 2026-10-24T22:59:14Z
---

# L1004: continuous-profile potential obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L1004_continuous_profile_potential_obstruction/_proof|_proof]]: Two fixed-probability transitions and a coherent family of original-law mass tending to one force the contraction ceiling.

[[theory/models_computation/L1004_continuous_profile_potential_obstruction/evidence/_index|evidence/]]: Exact forced words and high-mass coherent corridors test the profile obstruction without numerical trigonometry.

***

**Standing: author-recorded, tier 0.** The [proof](_proof.md) treats the
actual paired process with its positive phase factors. It excludes a
specified potential class; it does not refute either positive supplier,
the joint Fourier hypothesis or Collatz convergence.

## Statement

For primitive centered residues r modulo 3^N define d(r)=v2(r), R(r)=r/2^d(r), r_b=center_(3^(N-2))(r 2^(-b)), and (K_N g)(r)=sum_(b>=2)(b-1)2^(-b) phi_(N-2)(r_b)g(r_b). Choose consistently either phi_N(r)=exp(-sin^2(pi r/3^N)/4) or phi_N(r)=1-sin^2(pi r/3^N)/4. Suppose W_N(r)>0, m>=1 is fixed, delta is real, and K_N K_(N-2)...K_(N-2m+2)W_(N-2m)(r)<=exp(-delta)W_N(r) for every N>=2m+1 and every primitive centered r. If f is continuous on {(x,y):x,y>=0, x log 2+y<=log 3} and log W_N(r)=N f(d(r)/N,log|R(r)|/N)+o(N) uniformly in r, then delta/(2m)<=f(0,0). Consequently any uniform upper bound W_N(r)<=exp((kappa+o(1))N) has delta/(2m)<=f(0,0)<=kappa, and this certificate yields no positive uniform exponential decay rate.

The profile includes the remaining conductor charge. It covers every
finite positive sum of fixed powers of conductor, dyadic depth and
odd-core magnitude, and uniform subexponential multiplicative corrections.
Every fixed grouping length m is covered. A leading arithmetic distinction
between cores, or an inequality proved only on a justified reached-state
class, lies outside the assertion.

## Roadmap

The stated obstruction is proved. The
[[research/models_computation/height_preserving_phases/weighted_restarts|actual-core restart argument]]
still needs a global arithmetic or reached-law estimate. The
[[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_index|unmarked quadratic comparison]]
explains why these positive factors are useful sufficient suppliers.
The proof uses their explicit formulas and no unproved Fourier premise.

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L1004_continuous_profile_potential_obstruction/evidence/main.py

The [evidence description](evidence/_index.md) distinguishes exact
transition and original-law corridor checks from the analytic all-scale
obstruction. Both modes run all fixtures. No independent review or Lean
proof is claimed.
