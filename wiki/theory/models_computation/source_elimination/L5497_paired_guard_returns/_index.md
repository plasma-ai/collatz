---
name: theory/models_computation/source_elimination/L5497_paired_guard_returns
desc: "A unit-gap triple compresses the fractional exit, admits decreasing recursive returns and supplies two unbounded early merger languages."
tags: []
sources: []
id: L5497
statement: "On the L5496 fractional exit with q>=3, put D=(9z-1)/8. The same original source and its two eligible companions reach (D+1,D,27D-1), with D positive and D=1 mod9, at clocks B+67+3q and 13+3q for each companion. The four native returns in the proof preserve this ordered triple and strictly decrease the positive integer D. Every nonempty ordered affine return of this triple has successor D=1 mod3, but D=1 mod9 is not invariant. The complete odd-source exits of the two neighboring triple states, the even folds of F_g, the F_3 and gap-three repairs, and the two parameterized merger languages in the proof hold with the original labels and clocks retained. Each merger language has infinitely many actual original lifts for every q>=3 and k>=0 and is early under B>=72*(L+1), where L is its source suffix length. These assertions do not give complete return coverage."
status: proved
tier: 0
depends_on: [L5493, L5495, L5496]
created: 2026-10-27T11:10:00Z
updated: 2026-10-27T15:07:13Z
---

# theory/models_computation/source_elimination/L5497_paired_guard_returns

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5497_paired_guard_returns/_proof|_proof]]: Native paired returns, exact successor modes, original exponent lifts and two unbounded early merger languages.

[[theory/models_computation/source_elimination/L5497_paired_guard_returns/evidence/_index|evidence/]]: Exact paired-word identities, native guards, original exponent lifts, counterexamples and a bounded word-constant test.

***

The [proof](_proof.md) is author-recorded, tier 0. It replaces an
unbounded denominator family by one paired state and gives actual
recursive returns with a decreasing integer parameter. Its remaining
guards are open; no whole-target conclusion is asserted.

**Dependency roles.** [[theory/models_computation/source_elimination/L5493_terminal_companion_switch/_index|L5493 supplies the actual original progression and unchanged rank threshold]].
[[theory/models_computation/source_elimination/L5495_signed_forward_macros/_index|L5495 supplies the maximal return and its fractional exit]].
[[theory/models_computation/source_elimination/L5496_changed_companion_exits/_index|L5496 supplies both eligible companions and the uniform early-rank estimate]].
Their author standing is retained.

The [paired recursive construction](../../../../research/models_computation/recursive_source_guards/_paired_returns.md)
states the closure problem and its place in the whole argument.

From the repository root, run:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5497_paired_guard_returns/evidence/main.py

## Roadmap

The stated identities, native guards, original lifts and restricted
parameter decreases are proved at author standing. A complete selector
for the unit-gap state, its arbitrary-exponent and gap-three successors,
the other terminal-family branches, and global fixed-original exhaustion
remain open. No keystone or independent verification standing is asserted.

[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_index|The earlier-phase certificate covers every original of the terminal family]]
under H(R), at source clock 58. The local successor questions here
remain mathematical questions, but their closure is not required
to cover those original labels. General fixed-original exhaustion
is still open.
