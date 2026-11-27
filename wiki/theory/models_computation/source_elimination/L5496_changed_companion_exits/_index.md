---
name: theory/models_computation/source_elimination/L5496_changed_companion_exits
desc: "An eligible changed companion repairs every fractional return exit and supplies exact synchronized successors and unbounded early mergers."
tags: []
sources: []
id: L5496
statement: "For the L5493 original family on A=187 mod256, let Z=(3^(A+3)+199)/512, q=floor((v2(5Z-1)-1)/3), and z=1/5+(3/8)^q*(Z-1/5). The eligible companion m_(A+4) has rank2^(A+4)<R and reaches c_q*z+b_q at clock3q+8, where (c_q,b_q)=(36,-14),(108,-28),(36,-8),(36,-7) for q=0,1,2,>=3. On v2(5z-1)=2, source OE reaches odd U=(3z+1)/4 and this companion reaches respectively the odd values24U-13,9U-4,12U-5,18U-7, all at least U. For q>=3, putting3U-1=2^r*C gives simultaneous old and new companion values C and3^(r+2)*C-1 and source3^d*C+1 for r=2d+1 or3^d*C+2 for r=2d. The two unbounded merger languages and their guards stated in the proof hold on infinitely many actual originals for every allowed parameter pair; they precede all forward original-rank reduction under B>=72*(L+1), where L is their source suffix length. The source/companion clocks, original atom and unresolved complementary guards are retained."
status: proved
tier: 0
depends_on: [L5493, L5495]
created: 2026-10-27T10:20:00Z
updated: 2026-10-27T15:07:13Z
---

# theory/models_computation/source_elimination/L5496_changed_companion_exits

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5496_changed_companion_exits/_proof|_proof]]: Exact changed-companion prefixes, two unbounded merger languages, actual exponent guards and a uniform early-rank bound.

[[theory/models_computation/source_elimination/L5496_changed_companion_exits/evidence/_index|evidence/]]: Exact finite regressions of affine prefixes, native guards, original exponent lifts, terminal words and control cycles.

***

The [proof](_proof.md) is author-recorded, tier 0. It gives a complete
replacement interface for a fractional exit and two guarded unbounded
merger languages. It does not prove global source coverage, closure of
all successor modes, or permanent companion domination.

**Dependency roles.** [[theory/models_computation/source_elimination/L5493_terminal_companion_switch/_index|L5493 supplies the actual original progression, rank threshold and terminal source]].
[[theory/models_computation/source_elimination/L5495_signed_forward_macros/_index|L5495 supplies the A=187 mod256 checkpoint and its maximal odd-source return]].
The proof preserves both inputs at their author standing.

The [[research/models_computation/recursive_source_guards/_changed_companions|changed-companion construction]] explains the use of the three simultaneous
values in the whole guard catalogue and the remaining cross-mode gap.

From the repository root, run:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5496_changed_companion_exits/evidence/main.py

The evidence checks exact affine maps, native words, actual exponent
congruences, the finite domination counterexample and native control
cycles. The universal assertions rest on the mathematical argument.

## Roadmap

The stated guarded identities and successor formulas are proved at author
standing. Recursive closure of the three-value state, the other terminal
branches and global fixed-original exhaustion remain open in the linked
research. No independent verification is asserted.

[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_index|The earlier-phase certificate covers every original of the terminal family]]
under H(R), at source clock 58. The local successor questions here
remain mathematical questions, but their closure is not required
to cover those original labels. General fixed-original exhaustion
is still open.
