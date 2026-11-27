---
name: theory/models_computation/source_elimination/L5500_preterminal_phase_merger
desc: "A seven-letter companion closes a full original-source progression, including the entire unpaid terminal family, at source clock 58."
tags: []
sources: []
id: L5500
statement: "For every integer j>=0 put K=7096631+12582912*j, X=(3^32*K+117065)/2^19, n=2^36*K-5, m=16X-5 and R=n+1. Then X is a positive multiple of eight, rho(n)=R, rho(m)=(32X-8)/3<3R/5, and T^58(n)=T^7(m)=243X/8-7. The native source word is (OOE)^12 EOEO O^6 EOEOEOEEO OEE and the companion word is OOEOOEO. Here T is the shortcut 3x+1 map and rho is the canonical rank defined in the proof. Every original of L5493 belongs to this progression, with X=2^B; for those originals the merger occurs before any forward source rank below R. Consequently H(R), termination of every positive integer of rank below R, resolves every original in the progression."
status: proved
tier: 0
depends_on: [L5493]
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:07:13Z
---

# theory/models_computation/source_elimination/L5500_preterminal_phase_merger

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_proof|_proof]]: Native earlier-phase words, a uniform original-rank contraction, and inclusion of every giant terminal-family original.

[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/evidence/_index|evidence/]]: Exact words, rank arithmetic, the giant-family guard, signed source reassignment and native control cycles for the earlier-phase merger.

***

The [proof](_proof.md) is author-recorded, tier 0. This is a complete
rank-decreasing certificate for the stated progression. Termination is
conditional on the original rank induction hypothesis H(R); it is not
an unconditional solution of Collatz.

**Dependency role.**
[[theory/models_computation/source_elimination/L5493_terminal_companion_switch/_index|L5493 supplies the integral terminal family and its absence of earlier forward rank payment]].
Its giant exponents need not be materialized. The new merger occurs at
source clock 58, before the long tail leading to the ternary-power endpoint.

The [research account](../../../../research/models_computation/recursive_source_guards/_preterminal_phase.md)
explains the earlier-phase supplier and the remaining global selector.
The [evidence](evidence/_index.md) checks the native words, affine
identities, rank inequality, original family inclusion, signed boundary
and four complete control cycles.

## Roadmap

The whole stated progression has a literal merger below its original
rank. All terminal-family descendant guards are therefore covered under
H(R), regardless of their later paired-state behavior. General original
coverage and fixed-source exhaustion remain open in the research account.
