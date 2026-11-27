---
name: theory/g1_tower/L10573_proportional_gap_formal_null_family
desc: "The exact four-window recurrence lifts to nonzero integral polynomial inputs of linear degree and coefficient height, with both formal scalar outputs zero."
tags: []
sources: []
id: L10573
statement: "For every h>=6, a in {3,5}, eta in {-1,1}, and four consecutive allowed windows d through d+3 in the direct deformation of L10563, there is a tuple W_delta in Z[t][u], supported on those windows, of degree O(h) and coefficient log-height O(h), whose evaluation at u=1 is nonzero and whose full field sums sum W_delta P_delta and sum W_delta C_delta are identically zero. Multiplication by the complete original factors 2a^(Emax-E_delta)t^(-e_delta) gives nonzero integral original inputs of weighted log-norm at most (37/120)log2(a)h^2+O(h). They are in the even bank class wherever the character of L10567 applies. Thus cheap nonzero input alone does not force a nonzero formal scalar output; this does not preclude selecting other cheap inputs."
status: proved
tier: 0
depends_on:
- L3693
- L10562
- L10563
- L10567
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T14:44:05Z
---

# theory/g1_tower/L10573_proportional_gap_formal_null_family

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10573_proportional_gap_formal_null_family/_proof|_proof]]: The exact four-window recurrence lifts to nonzero integral polynomial inputs of linear degree and coefficient height, with both formal scalar outputs zero.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent
verification, fixed-tape exclusion, whole-pillar result or strict-keystone
classification is asserted.

[[theory/g1_tower/L10573_proportional_gap_formal_null_family/_proof|The proof]] gives the definitions, complete prices and scope.

**Dependency roles.** [[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the exact local recurrence and endpoint nonvanishing]]; [[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|L10562 supplies the complete original-input normalization and weights]]; [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 supplies the direct polynomial sources]]; [[theory/g1_tower/L10567_proportional_gap_odd_value_class/_index|L10567 identifies the exact even bank character of source-null inputs]].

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
