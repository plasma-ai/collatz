---
name: theory/spine_potential/paid_excursion/L11385_survivor_stopping_map_ladder/_proof
title: "Argument for L11385"
desc: "At the survivor coefficient limit, future primitive boundaries are the first surviving states after finite stopping-map iterations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Argument for L11385

***

By [[theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound/_index|L8999]],
lambda_t tends to infinity on a positive survivor, with that claim's
premises unchanged. Thus each future coefficient tail has an attained
minimum, unique because coefficients at distinct times differ.
Starting at a tail-minimum time tau_j, let tau_(j+1) be the minimum
on the tail t>tau_j. All intermediate coefficients exceed its final
coefficient and all later coefficients exceed lambda_(tau_j).
The intervening word is therefore primitive. Each tail-minimum state
has infinite coefficient stopping relative to itself; it is odd,
since an even first step would immediately halve its coefficient.

After its leading odd step to U(s_j), successive finite stopping
excursions search exactly through the subsequent strict new lows.
They cannot continue forever: their absolute coefficients would all
stay at most (3/2)lambda_(tau_j), contradicting lambda_t->infinity.
The first state with infinite relative stopping has no smaller
coefficient later and is exactly the unique minimum on t>tau_j.
This proves the formula, including k=0.

These are local new lows after U(s_j), not coefficients below the
original coefficient one. Ordinary source and actual orbit remain
unchanged throughout. The representation supplies no decision test
for sigma=infinity and no arithmetic price. Bounded excursion lengths
or carries do not close that gap: the fully guarded GE language in
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/carry_charges|the carry analysis]]
already has only excursions of length two. Its infinite ordinary
admission remains open.
