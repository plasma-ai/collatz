---
name: theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential
title: Complete discounted source-pair potential
desc: A fixed original cohort gives a finite quadratic potential, an exact birth-pair scale identity and rigorous complete-future tails.
id: L8713
statement: 'For T(n)=n/2 on even n and (qn+c)/2 on odd n, with (q,c) in {(3,1),(3,-1),(5,1)}, let e_B(n) be the first value at least B, or zero if no such value occurs. For integer A>=2 and j>=0 put K_(A,j)=sum_(f>0) #{1<=n<A:e_(2^j A)(n)=f}^2, E_A=K_(A,0), mu=12/5, t=5/12 and Q_A=sum_(j>=0)t^j K_(A,j). At height 2^(j+1)A let L_j,N_j count sources in [1,A) and [A,2A), respectively, by nonzero exit; put D_(A,j)=sum_f(2L_j(f)N_j(f)+N_j(f)^2) and B_A=sum_(j>=0)t^j D_(A,j). Then E_A<=Q_A<=(12/7)(A-1)^2 and Q_(2A)=mu(Q_A-E_A)+B_A. After Q levels 0 through J, its remainder is at most t^(J+1)s_J^2/(1-t), where s_J is the surviving original count. After B levels 0 through J, its remainder is at most t^(J+1)(2ln+n^2)/(1-t), where l,n are the surviving old and newborn counts.'
status: proved
tier: 0
lean: Collatz.L8713.claim
depends_on: []
created: 2026-10-28T00:18:24Z
updated: 2026-11-25T01:24:40Z
---

# Complete discounted source-pair potential

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_centered|_centered]]: An exact signed decomposition retains future mergers, birth imbalance and the roots of each finite component.

[[theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_proof|_proof]]: Absolute convergence and disjoint original source ranges give the scale identity without a termination premise.

***

The [proof](_proof.md) counts ordered pairs of original source identities,
including the diagonal pair \((n,n)\). Merged trajectories do not create
additional sources; repeated visits do not enter the count.

**Standing.** Author-recorded, tier 0. The declaration named in the
`lean:` field, `Collatz.L8713.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded. The potential is finite even if some
integer trajectories are unbounded. No universal absorption or quadratic
upper-cost theorem is assumed or proved.

The [centered and root-corrected identities](_centered.md) retain the signed
birth discrepancy together with mergers and absorption. Their covariance
need not be nonpositive. The
[[research/models_computation/moving_scale_hubs/pair_potential|whole-target sketch]]
states the remaining arithmetic comparison.

## How to verify

Read the proof and centered identities. The
[[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence contract]]
describes exact complete ternary sums and rigorous unresolved quinary tails.
Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --pairs-only
~~~

## Roadmap

The identity and remainder bounds have no remaining author-proof gap.
[[theory/models_computation/moving_scale_hubs/L8714_finite_pair_consumer/_index|The finite-height consumer]]
removes the remote contribution at a subcritical power cost, leaving
[[theory/models_computation/moving_scale_hubs/L8715_finite_heavy_pair_bound/_index|the uniform heavy-component bound]] open.
