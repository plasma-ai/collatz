---
name: theory/models_computation/source_elimination/L5516_nested_original_guards
desc: "Uniform original-source mergers through nested exits and an expanding adjacent return."
tags: []
sources: []
id: L5516
statement: "For the L5511 original progression, the exact guard tables and modular pullbacks in the proof give the following infinite subfamilies. At v>=46, v=6 mod8, the pair with original b_1 is (X,X-1); if h=v2(X+1), Z=3^(h-1)*(X+1)/2^h and Z=7 mod8, it merges at terminal head clock f=v+h+2. Its complementary state (9U+2,U) has the native return U'= (81U+146)/4096<U on U=2830 mod4096. At v>=190 in phase6 and L=v2(X+7)>=173, one explicit guard in each L mod3 phase merges with original b_23 after a further14,17,13 letters. At v>=318 in phase6 and L>=258 divisible by3, a guarded13-letter return leaves source X' and original b_31 head (X'-38)/9; at K=v2(X'+7)>=1, one guard in each K mod3 phase merges after a further6,9,9 letters. For each paying guard and N>70*(f+1), the original clocks are N+36+f and f+1, the companion has rank below the unchanged R, and no source rank decrease occurs through the odd meeting endpoint. Its original atom4/R^2 has boundary delta_n-delta_b and cost below256*(N+37+2f)*4^-N. The intervening adjacent return has unbounded multiplier (3/8192)*(9/8)^(L/3), refuting uniform decrease of any fixed positive label-weighted checkpoint height. These are guard subfamilies, not complete coverage or extinction."
status: proved
tier: 0
depends_on: [L5511, L5513, L5515]
created: 2026-10-28T01:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5516_nested_original_guards

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5516_nested_original_guards/_proof|_proof]]: Uniform original-source mergers through nested exits and an expanding adjacent return.

[[theory/models_computation/source_elimination/L5516_nested_original_guards/evidence/_index|evidence/]]: Exact rational cycles, native word identities, positive original guards and controls.

***

Dependency roles: [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the original progression]]; [[theory/models_computation/source_elimination/L5513_odd_companion_window/_index|L5513 supplies the exact rank window and even-run qualification]]; [[theory/models_computation/source_elimination/L5515_finite_palette_exit/_index|L5515 supplies the original periodic exit state]].

The [complete argument](_proof.md) states every guard, native word, finite
exception and scope limitation. [Exact evidence](evidence/_index.md)
reconstructs the original witnesses. Standing is author-recorded only.
The [[research/models_computation/recursive_source_guards/_nested_exits|nested-exit construction]]
keeps complete original coverage and fixed-source exhaustion open.

## Roadmap

The stated nested-exit original-source mergers and expanding return are closed at author standing (tier 0; no independent review or Lean formalization). Resolving complete original coverage and fixed-source exhaustion in [[research/models_computation/recursive_source_guards/_nested_exits|the nested-exit construction]] remains open.
