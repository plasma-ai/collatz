---
name: theory/models_computation/sparse_transport/L5191_low_center_terminal_mergers
title: "L5191: A terminal merger after a low-center exit"
desc: "A literal fifteen-letter terminal family gives a smaller-companion certificate beyond a previously closed return chart."
tags: []
sources: []
id: L5191
statement: "For Y=499+65536u, u>=0, the literal words U=OOEOOOEEEEEEOEO and V=OOEEOEOOEEOOOEE send 3Y+2 and Y to the same odd integer. Under L5181 original-entry hypotheses with j>=2, append this terminal family at Z=507 modulo 65536 after t>=1 closed C_k blocks, with h<=t-1 intervening nonempty common odd runs. The actual Q clocks are 6t+3 and 4t+5+h, the same companion has rank R/2, and g<=11t+7. Thus t<=3 satisfies the eighth-power payment. Repeated C_k, k>=19, have g<2 ln R+26; changing blocks with at most four effective large exponents have g<22528 ln R+33843. Terminal and block guards remain hypotheses."
status: proved
tier: 0
depends_on: ["L5181", "L5182", "L5167"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T07:59:04Z
---

# L5191: A terminal merger after a low-center exit

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5191_low_center_terminal_mergers/_proof|_proof]]: A literal fifteen-letter terminal family gives a smaller-companion certificate beyond a previously closed return chart.

***

For Y=499+65536u, u>=0, the literal words U=OOEOOOEEEEEEOEO and V=OOEEOEOOEEOOOEE send 3Y+2 and Y to the same odd integer. Under L5181 original-entry hypotheses with j>=2, append this terminal family at Z=507 modulo 65536 after t>=1 closed C_k blocks, with h<=t-1 intervening nonempty common odd runs. The actual Q clocks are 6t+3 and 4t+5+h, the same companion has rank R/2, and g<=11t+7. Thus t<=3 satisfies the eighth-power payment. Repeated C_k, k>=19, have g<2 ln R+26; changing blocks with at most four effective large exponents have g<22528 ln R+33843. Terminal and block guards remain hypotheses.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5181_guarded_companion_mergers/_index|L5181 supplies the original half-rank pair and literal closed blocks]]; [[theory/models_computation/sparse_transport/L5182_logarithmic_guarded_mergers/_index|L5182 supplies the guarded height bounds, whose terminal cost increases by four]]; [[theory/models_computation/sparse_transport/L5167_logarithmic_cost_transport/_index|L5167 sums the logarithmic-cost rank-reducing corrections]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/_index|exact exit and boundary evidence]] reconstructs the stated finite certificates;
the universal conclusions use the written reductions, not sampling.

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its application
to every original remains open in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/sparse_boundaries|the positive boundary transport sketch]].
