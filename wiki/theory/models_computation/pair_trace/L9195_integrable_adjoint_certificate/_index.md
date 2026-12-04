---
name: theory/models_computation/pair_trace/L9195_integrable_adjoint_certificate
desc: "A finite-cost strict adjoint account is a rate-free no-divergence certificate."
tags: []
sources: []
id: L9195
statement: |
  Let P f(x) sum (3/2^a)^2 f((2^a x-1)/3) over positive odd
  integer predecessors. At L6000/L7552 scope, L529 is equivalent
  to existence of V>=0 and r(x)>0 with V>=PV+r and
  sum_(x odd)V(x)/x^2<infinity. It is also equivalent to vanishing
  of every f>=0 with f(y)=(3/2^(a(y)))^2 f(Sy) and f(y)<=C/y^2
  for some finite C. Such f vanish on bounded basins and equal
  b_D/L(y)^2 on each divergent eventual-merger class D,
  where 0<=b_D<=C. Neither equivalence constructs V or proves L529.
status: proved
tier: 0
depends_on: [L6000, L7552]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:17:55Z
---

# theory/models_computation/pair_trace/L9195_integrable_adjoint_certificate

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9195_integrable_adjoint_certificate/_proof|_proof]]: Complete argument and scope for L9195.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]] supplies finite completion on divergent integer orbits; [[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|L7552]] identifies the fixed-source surviving trace.

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared executable evidence checks the exact guards, balances and finite witnesses]].
Run its documented `main.py` from the repository root. The mathematical
proof, not the finite run, supplies each infinite or continuous-parameter statement.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/source_banks/history_accounts|history-account construction retains the simultaneous finite-cost and positive-surplus gap]].
L529 and the separate actual signed-excursion supplier remain open.
