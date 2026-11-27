---
name: theory/models_computation/L1003_weighted_quiet_restart_bound
title: "L1003: weighted next-quiet restart bound"
desc: "Original paired-exit probabilities and a discounted Green function bound the next deep quiet landing across arbitrary white waits."
tags: []
sources: []
id: L1003
statement: "For each 0<epsilon<1/2 and 0<a<1, let rho=(1+sqrt(a))/2 and eta=-log(rho)/(2 log 2). There is C=C(a,epsilon) such that the following holds. Let n>=N>=1 be integers, let r=2^s R be a primitive centered integer modulo 3^N with R odd, s>=1 and |r|<=epsilon 3^N, and let B_j be the sum of independent increments with P(b=h)=(h-1)2^(-h), h>=2. Put J=floor((N-1)/2), r_j=center_(3^(N-2j))(r 2^(-B_j)), tau=min{j>=1:B_j>s}, and sigma=min{j:tau<=j<=J, |r_j|<=epsilon 3^(N-2j)}, with sigma=infinity when absent. For D_n=ceil(log_2 n)+2, E[a^(sigma-tau) 1_(sigma<infinity,v2(r_sigma)>=D_n)] <= C(1+s)^(-eta), with the integrand zero when sigma=infinity."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T22:55:26Z
updated: 2026-10-24T22:59:14Z
---

# L1003: weighted next-quiet restart bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L1003_weighted_quiet_restart_bound/_proof|_proof]]: The exact paired exit law, all-gap Green envelope and composite conductor pinning prove the weighted next-quiet estimate.

[[theory/models_computation/L1003_weighted_quiet_restart_bound/evidence/_index|evidence/]]: Exact exit and Green identities, independently computed finite capacities and common-frequency two-restart diagnostics.

***

**Standing: author-recorded, tier 0.** The [proof](_proof.md) sums all
original first-exit paths and every intervening white wait. It proves a
bound for the **next quiet entry**, not the next deep entry after arbitrary
shallow quiet returns. Here a centered representative lies between
$-q/2$ and $q/2$, and negative powers of two are modular inverses.

## Statement and scope

For each 0<epsilon<1/2 and 0<a<1, let rho=(1+sqrt(a))/2 and eta=-log(rho)/(2 log 2). There is C=C(a,epsilon) such that the following holds. Let n>=N>=1 be integers, let r=2^s R be a primitive centered integer modulo 3^N with R odd, s>=1 and |r|<=epsilon 3^N, and let B_j be the sum of independent increments with P(b=h)=(h-1)2^(-h), h>=2. Put J=floor((N-1)/2), r_j=center_(3^(N-2j))(r 2^(-B_j)), tau=min{j>=1:B_j>s}, and sigma=min{j:tau<=j<=J, |r_j|<=epsilon 3^(N-2j)}, with sigma=infinity when absent. For D_n=ceil(log_2 n)+2, E[a^(sigma-tau) 1_(sigma<infinity,v2(r_sigma)>=D_n)] <= C(1+s)^(-eta), with the integrand zero when sigma=infinity.

The proof also gives the exact first-exit law and the discounted Green
function, and a two-stopping-time composition retaining the actual
successor core and prefix mass. If a white phase has absolute normalized
value greater than epsilon, either positive phase factor is at most
$a=1/(1+\epsilon^2)$. Thus the displayed weight is a valid upper relaxation
of its white losses; pre-exit losses are discarded.

The full-rise pinning in
[[theory/models_computation/tao_power_rate/L1173_composite_conductor_pinning/_index|L1173]]
is related arithmetic context. The proof here rederives the pinning and
sums all gaps with their original probabilities. No result about one
positive integer orbit is inferred. Negation preserves all statements;
the early-column size comparison uses $3^3<2^5$.

## Roadmap

The stated local estimate is proved. The
[[research/models_computation/height_preserving_phases/weighted_restarts|weighted restart argument]]
explains the remaining global charge and the shallow-return obstruction.
A fixed discount cannot be imposed on quiet intermediate states.

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L1003_weighted_quiet_restart_bound/evidence/main.py

The [evidence description](evidence/_index.md) states the finite domains,
exact arithmetic and independent recurrence checks. Both modes run the
full fixtures. Computation checks identities and finite compositions;
it neither proves the infinite estimate nor supplies a uniform Fourier rate.
