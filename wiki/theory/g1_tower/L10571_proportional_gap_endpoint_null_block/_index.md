---
name: theory/g1_tower/L10571_proportional_gap_endpoint_null_block
desc: "A rank-forty endpoint source-null block survives every extra-vanishing condition in the interior-kernel quotient and defeats its proposed cofinal minimum bound."
tags: []
sources: []
id: L10571
statement: "For h>=12, let Y be the original weighted descent lattice, K its full three-source kernel and Kint the kernel supported away from the two endpoint windows. Then J=K/Kint has rank 40 and every successive minimum has logarithm (37/120)log2(a)h^2+O(h), for a in {3,5}. Its bank form vanishes exactly, so J survives every extra-vanishing sublattice of Y/Kint. Conditional on the explicit fixed-base gcd/Subspace-Theorem premise of L10546, the rank-95 quotient mean is (6/19)log2(a)h^2+o(h^2); at a=3 its proposed threshold [30log2(3)-111761/9000+(187/25)log2(3)]/94 exceeds the endpoint rate by more than 184/52875. Hence that cofinal first-minimum lower bound is false for every choice of extra-vanishing orders. No minimum bound on Y/K is refuted."
status: proved
tier: 0
depends_on:
- L3693
- L3695
- L10546
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T14:44:05Z
---

# theory/g1_tower/L10571_proportional_gap_endpoint_null_block

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10571_proportional_gap_endpoint_null_block/_proof|_proof]]: A rank-forty endpoint source-null block survives every extra-vanishing condition in the interior-kernel quotient and defeats its proposed cofinal minimum bound.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent
verification, fixed-tape exclusion, whole-pillar result or strict-keystone
classification is asserted.

[[theory/g1_tower/L10571_proportional_gap_endpoint_null_block/_proof|The proof]] gives the definitions, complete prices and scope.

**Dependency roles.** [[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies local four-window relations, source independence and complete safe weights]]; [[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 supplies the saturated full kernel and its induced metric]]; [[theory/g1_tower/L10546_proportional_gap_quotient_layers/_index|L10546 supplies the conditional covolume asymptotic, with its fixed-base premise retained]].

## How to verify

Read the proof and its named premises. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --taylor-quotient-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] states the finite domain and
required inputs. Finite replay supplements the uniform author argument;
it does not establish a cofinal selection theorem or raise its tier.

## Roadmap

The stated auxiliary result is complete. The remaining value-sensitive
selection and minimum bounds are open in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/taylor_quotient|the first-coefficient and quotient sketch]].
