---
name: theory/models_computation/source_elimination/L5498_shadow_phase_switch
desc: "One eligible companion compresses arbitrarily long negative-cycle shadows into bounded affine exits and supplies an unbounded early merger language."
tags: []
sources: []
id: L5498
statement: "At an actual L5497 G(D) entry with q>=3, retain the original n,R,A,B and select m_(A+2)=2*3^(A+1)-1, whose rank is below R. Write D+6=2^(3r+s)M with M positive odd and 0<=s<3. For r>=11 when q=3, r>=5 when q=4, and r>=14 when q>=5, the source and selected companion reach the three phase relations and nine complete immediate exits stated in the proof, independently of r. All actual clocks and original labels are retained. The gap-twelve exit has a strictly decreasing eight-letter return on P=95 mod256, with the exact maximal repeat count in the proof. For q=3, every r>=11 and h>=0 has the stated binary guard on M yielding an odd merger at original clocks B+3r+h+88 and 3r+h+34. Every parameter pair has infinitely many actual original lifts, and the merger precedes original-rank payment under B>=72*(3r+h+34). The finite smaller-height exceptions are retained. No complete selector or global extinction assertion is made."
status: proved
tier: 0
depends_on: [L5493, L5496, L5497]
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T15:07:13Z
---

# theory/models_computation/source_elimination/L5498_shadow_phase_switch

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5498_shadow_phase_switch/_proof|_proof]]: A native phase-matched prefix, a complete shadow compression and a two-parameter early merger with original exponent lifts.

[[theory/models_computation/source_elimination/L5498_shadow_phase_switch/evidence/_index|evidence/]]: Exact native phase words, bounded exit relations, positive merger calibrations, actual original congruences and complete control cycles.

***

The [proof](_proof.md) is author-recorded, tier 0. A changed companion
follows the source's negative-cycle phase closely enough to remove the
unbounded relation exponents at an entire family of shadow exits. Its
bounded successor relations still require a complete selector.

**Dependency roles.** [[theory/models_computation/source_elimination/L5493_terminal_companion_switch/_index|L5493 supplies the original progression and rank threshold]].
[[theory/models_computation/source_elimination/L5496_changed_companion_exits/_index|L5496 supplies the general early-rank estimate for native suffixes]].
[[theory/models_computation/source_elimination/L5497_paired_guard_returns/_index|L5497 supplies the G entry, its original equation and clocks]].
All these premises retain their author standing.

The [shadow selector research](../../../../research/models_computation/recursive_source_guards/_shadow_phase.md)
states which coverage gap this construction repairs and which remains.

From the repository root, run:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5498_shadow_phase_switch/evidence/main.py

## Roadmap

The phase compression, complete stated exits and terminal language are
proved at author standing. The complementary guards of the nine exits,
shorter shadows, other control centers, a general eligible supplier and
fixed-original exhaustion remain open. No independent review or keystone
standing is asserted.

[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_index|The earlier-phase certificate covers every original of the terminal family]]
under H(R), at source clock 58. The local successor questions here
remain mathematical questions, but their closure is not required
to cover those original labels. General fixed-original exhaustion
is still open.
