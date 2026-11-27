---
name: theory/models_computation/moving_scale_hubs/L5425_tree_minimum_group_bound
title: "Tree minima do not bound exit groups by a fixed power"
desc: "Complete inverse components with arbitrarily many actual lower entrances remain above one fixed fraction of their upper boundary."
id: "L5425"
statement: "There exist epsilon>=0, C>0 and A0 such that, for every dyadic A>=A0 and every nonempty complete upper-exit group of the actual support S_A^- in L5416, its size g_a is at most C(A/mu_a)^(1+epsilon), where mu_a is the least odd vertex on all paths of that group."
status: "refuted"
tier: 0
depends_on: ["L5416"]
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# Tree minima do not bound exit groups by a fixed power

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5425_tree_minimum_group_bound/_refutation|_refutation]]: Complete inverse components with arbitrarily many actual lower entrances remain above one fixed fraction of their upper boundary.

***

The [[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|actual unit support]]
is essential: constructing a large subfamily alone would not control the minimum
of its full group. The counterexample exhausts the entire inverse component.

For every positive integer \(N\), there are arbitrarily large dyadic
\(H=2A\) and a complete group with

\[
g_a\ge\lfloor N/4\rfloor,\qquad \mu_a>H/16,\qquad A/\mu_a<8.
\]

These refute every fixed constant and exponent in the statement. They do not
refute the masked distance bound. In this family all occupied source parts
lie on one spine, so its genuine branching contribution is zero.

The evidence replays eight complete components with
\(N=1,2,4,8,16,32,64,128\). The last has \(H=2^{1061}\),
658 inverse steps, 877 odd vertices and 181 actual lower entrances.
It also replays nine finished congruences with several occupied branches;
the single-spine property is specific to the counterfamily.

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared executable evidence]]
reconstructs the finite integer witnesses and identities. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite tests do not prove an eventual upper estimate or award an independent tier.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5425_tree_minimum_group_bound/_refutation|_refutation.md]].

## Roadmap

The stated assertion is refuted at author-recorded tier 0. The refutation does not settle the boundedness target or stronger repairs outside its quantifiers.
