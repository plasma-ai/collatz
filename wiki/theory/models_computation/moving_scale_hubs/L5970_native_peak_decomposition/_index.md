---
name: theory/models_computation/moving_scale_hubs/L5970_native_peak_decomposition
title: "Complete source peaks have an exact native first-dip decomposition"
desc: "A capped peak moment bounds every actual cut and decomposes into the lower cohort, pre-dip price and joint future excess."
id: "L5970"
statement: "For ordinary 3x+1, integer H>=R>=2 and M_H(n)=min(H,sup_t T^t(n)), set C(R,H)=sum_{1<=n<R} M_H(n)^(1/4). Then H^(1/4)N(R,H)<=C(R,H), every stopped source-cohort quarter-potential cut is at most C(R,H), and C(R,H)=(R-1)+sum_{h=2}^H (h^(1/4)-(h-1)^(1/4))N(R,h). For dyadic 2<=L<R, stop each source n in [L,R) on first entry below L, first upper hit, or first repeat, and let a_n be its capped pre-stop maximum. A dipping source has entry L/2<=v_n<L. With P=sum_{L<=n<R} a_n^(1/4) and J=sum_dipping (M_H(v_n)^(1/4)-a_n^(1/4))_+, one has C(R,H)=C(L,H)+P+J. Consequently cofinal C(R,R^3)=o(R^(45/32)) implies boundedness."
status: "proved"
tier: 0
depends_on: ["L5440"]
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T09:15:07Z
---

# Complete source peaks have an exact native first-dip decomposition

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5970_native_peak_decomposition/_proof|_proof]]: A capped peak moment bounds every actual cut and decomposes into the lower cohort, pre-dip price and joint future excess.

***

Every summand belongs to one original ordinary integer. A repeated-state
stop retains the maximum of the whole internal cycle. Upper exits are capped
at \(H\). In a stopped cohort, each source is either live, frozen at an
upper exit, or killed; its individual cut contribution is bounded by its
full capped peak. This includes the adaptive schedule but requires no cell
averaging or source independence.

**Dependency role.** [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|The fixed-root lower count]]
consumes a subcritical complete peak moment. The exact decomposition itself
is elementary.

The [[research/models_computation/moving_scale_hubs/peak_recursion|native peak sketch]]
retains the joint entry/previous-peak data. Its proposed
[[theory/models_computation/moving_scale_hubs/L5971_native_quarter_transfer/_index|integrated quarter-power upper bound]]
remains open and by itself would not settle the common-ceiling induction.


The complete argument is in [[theory/models_computation/moving_scale_hubs/L5970_native_peak_decomposition/_proof|the retained proof]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
reconstructs the declared finite witnesses and exact enclosures. Run:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --maximal-only
~~~

The infinite implication is a prose argument. Finite tests establish no
asymptotic upper estimate.

## Roadmap

Author-recorded at tier 0; no independent verification or proof of boundedness
is claimed. The associated upper suppliers remain open.
