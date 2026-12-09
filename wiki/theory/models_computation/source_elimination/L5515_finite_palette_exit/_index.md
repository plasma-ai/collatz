---
name: theory/models_computation/source_elimination/L5515_finite_palette_exit
desc: "Finite-palette exit compression retains original arithmetic and has exact noncovering branches."
tags: []
sources: []
id: L5515
statement: "On the L5511 progression, v=v2(35*3^A-363) is finite and the source Y-10 follows exactly v letters of the rational OOOOEEEE cycle through 13/35. At exit x_v=P_r+sigma with sigma=3^o_v*(35*3^A-363)/(35*2^v) and v3(sigma)=o_v+1. For original offsets d=-12,...,40, all companion shadows enter period-eight cycles with four odd letters by clock317. Beyond these entries the exact finite-palette symbolic merger decisions through ell further letters depend only on r=v mod8 and sigma mod2^ell. This does not eliminate the original arithmetic state. In each phase an explicit rational nonmerger branch has positive original lifts of every finite length, so no fixed finite binary depth covers every actual exit using this palette. Arbitrary eventual cycle entry without equal odd densities does not imply this compression."
status: proved
tier: 0
depends_on: [L5511, L5513]
created: 2026-10-28T01:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5515_finite_palette_exit

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5515_finite_palette_exit/_proof|_proof]]: Finite-palette exit compression retains original arithmetic and has exact noncovering branches.

[[theory/models_computation/source_elimination/L5515_finite_palette_exit/evidence/_index|evidence/]]: Exact rational cycles, native word identities, positive original guards and controls.

***

Dependency roles: [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the original progression]]; [[theory/models_computation/source_elimination/L5513_odd_companion_window/_index|L5513 supplies the exact rank window and even-run qualification]].

The [complete argument](_proof.md) states every guard, native word, finite
exception and scope limitation. [Exact evidence](evidence/_index.md)
reconstructs the original witnesses. Standing is author-recorded only.
The [[research/models_computation/recursive_source_guards/_nested_exits|nested-exit construction]]
keeps complete original coverage and fixed-source exhaustion open.

## Roadmap

The stated finite-palette exit compression and noncovering branches are closed at author standing (tier 0; no independent review or Lean formalization). Resolving complete original coverage and fixed-source exhaustion in [[research/models_computation/recursive_source_guards/_nested_exits|the nested-exit construction]] remains open.
