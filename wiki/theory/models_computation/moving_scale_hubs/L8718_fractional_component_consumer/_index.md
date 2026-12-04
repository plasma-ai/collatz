---
name: theory/models_computation/moving_scale_hubs/L8718_fractional_component_consumer
title: Fractional component price and conditional boundedness consumer
desc: A complete 5/3-power potential has linear finite-height tails and an explicit centered birth inequality; two uniform actual-source estimates would imply boundedness.
id: L8718
statement: 'For T(n)=n/2 on even n and (qn+c)/2 on odd n, with (q,c) in {(3,1),(3,-1),(5,1)}, let e_B(n) be the first value at least B, or zero if no such value occurs. For integer A>=2 set p=5/3, mu=21/10, t=10/21, K_(A,j)=sum_(f>0) #{1<=n<A:e_(2^j A)(n)=f}^p, E_A=K_(A,0), and Q_A=sum_(j>=0)t^j K_(A,j). At height 2^(j+1)A let L_j,N_j count original sources in [1,A),[A,2A) by nonzero exit, and set B_A=sum_(j>=0)t^j sum_f((L_j+N_j)^p-L_j^p), Z_A=sum_(j>=0)t^j sum_f|2N_j-L_j|^p. Then Q_A<=(21/11)(A-1)^p, Q_(2A)=mu(Q_A-E_A)+B_A, and B_A<=(63/64)mu(Q_A-E_A)+(22/3)Z_A. For dyadic A=2^k>=2 put J=ceil(2k/3), F_A=sum_(j=0..J)t^j K_(A,j), and Zhat_A=sum_(j=0..J-1)t^j sum_f|2N_j-L_j|^p. These use heights at most 2^J A<2A^(5/3), and 0<=Q_A-F_A<=(10/11)A, 0<=Z_A-Zhat_A<12A. For shortcut 3x+1, if fixed K_Q,K_Z>=0 satisfy F_A<=2E_A+K_Q A and Zhat_A<=K_Z A at every sufficiently large dyadic A, then Phi(A)=O(A^((3/5)log_2(21/10))), where Phi is the largest first-exit fibre of n<A, and every positive integer orbit is bounded.'
status: proved
tier: 0
depends_on:
- L5299
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T03:24:16Z
---

# Fractional component price and conditional boundedness consumer

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L8718_fractional_component_consumer/_proof|_proof]]: Absolute convergence, complete source transport and Holder comparison give a linear-tail conditional consumer.

***

The [proof](_proof.md) retains each original source through every future
merger and absorption. It bounds the entire future without assuming
termination. The finite-height hypotheses are
[[theory/models_computation/moving_scale_hubs/L8719_fractional_uniform_suppliers/_index|open uniform estimates]],
not conclusions of the finite checks.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|L5299 consumes the subfloor first-exit exponent]],
using its author-recorded boxed predecessor floor. The fractional identities
are proved directly. The
[[theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_index|quadratic construction]]
is a comparison, not a required premise.

**Standing.** Author-recorded, tier 0. The conditional implication is proved;
boundedness and both uniform antecedents remain open. No independent review,
strict-weakness classification, or keystone standing is asserted.

The [[research/models_computation/moving_scale_hubs/fractional_potential|relaxed-error derivation]]
shows that both errors may instead be \(O(A^\beta)\) with
\(1\le\beta<35/32\); \(\beta=17/16\) preserves the same exponent.
This remains a conditional implication with open antecedents. The
[[research/models_computation/moving_scale_hubs/residue_forcing|full-box residue estimate]]
and [[research/models_computation/moving_scale_hubs/root_first_dip|weighted root first-dip bound]]
retain the specific mean and merger costs still needing uniform estimates.

## How to verify

Read the proof. The
[[research/models_computation/moving_scale_hubs/fractional_potential|research account]]
describes the exact shortcut counterexamples and native controls. From the
repository root run:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --credit-only
~~~

The [[research/models_computation/moving_scale_hubs/evidence/_index|evidence contract]]
states the finite scope, rational enclosures and unresolved quinary tails.

## Roadmap

No author-proof gap remains in the stated conditional consumer. Its
uniform return and discrepancy hypotheses require new arithmetic control
of the actual integer-source components. Neither follows from the tests.
