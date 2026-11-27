---
name: theory/models_computation/moving_scale_hubs/L8714_finite_pair_consumer
title: Finite-height heavy-pair consumer
desc: Complete first exits through height O(A^(8/5)) suffice for a quadratic consumer with an explicit A^(5/4) error.
id: L8714
statement: Use L8713 quantities, mu=12/5 and t=5/12. For dyadic A=2^k>=8 put beta=5/4, J_A=ceil(3k/5), H_A=2^J_A A, F_A=sum_(j=0..J_A)t^j K_(A,j), and Bhat_A=sum_(j=0..J_A-1)t^j D_(A,j). Then E_A<=F_A, 0<=Q_A-F_A<=(5/7)A^beta, and F_(2A)=mu(F_A-E_A)+Bhat_A+X_A where 0<=X_A<=(17/3)A^beta. Let v_A(f)=#{1<=n<A:e_A(n)=f}, m=floor(A^(1/4)), E_A^H=sum_(e:v_A(e)>m)v_A(e)^2 and Bhat_A^H be Bhat_A restricted, at each completed destination, to L_j(f)+N_j(f)>m. Then 0<=Bhat_A-Bhat_A^H<=(24/7)A^beta, 0<=E_A-E_A^H<=A^beta and 0<=B_A-Bhat_A^H<=(60/7)A^beta. For shortcut 3x+1, an eventual dyadic bound Bhat_A^H<=mu E_A^H+C A^beta with fixed C>=0 implies every positive integer orbit is bounded.
status: proved
tier: 0
depends_on:
- L8713
- L5299
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T00:18:24Z
---

# Finite-height heavy-pair consumer

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L8714_finite_pair_consumer/_proof|_proof]]: A subcritical additive power pays remote and light costs while preserving the complete first-exit consumer.

***

The [proof](_proof.md) keeps complete first exits and original source pairs.
Its potential uses finitely many integer-cutoff partitions, not a
bounded-time sample.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_index|L8713 supplies the fixed-cohort quantities and complete tails]].
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|L5299 supplies the subfloor first-exit consumer]],
using its author-recorded boxed predecessor premise.

**Standing.** Author-recorded, tier 0. The reduction and conditional implication
are proved. Their antecedent is
[[theory/models_computation/moving_scale_hubs/L8715_finite_heavy_pair_bound/_index|the open finite heavy-pair estimate]]; boundedness itself
is not established.

## How to verify

Read the proof. The
[[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
checks the exact identity on the three maps at source scales
256,512,1024,2048 and the shared endpoint potential at 4096:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --pairs-only
~~~

## Roadmap

No author-proof gap remains in the reduction. Its
[[research/models_computation/moving_scale_hubs/pair_potential|arithmetic continuation]]
must bound heavy components after complete transport, including newborn-only
components. This does not prove L8711's linear-error supplier or a
bounded-weight comparison \(F_A\le4E_A\).
