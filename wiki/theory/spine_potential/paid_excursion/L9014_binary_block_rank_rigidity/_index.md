---
name: theory/spine_potential/paid_excursion/L9014_binary_block_rank_rigidity
desc: "A fixed-width additive reading of the entire binary numeral cannot exceed the 9/8 global rank-charge ceiling."
tags: []
sources: []
id: L9014
statement: |
  Let k>=0 be fixed. Read the canonical positive binary numeral
  from low to high with a k-bit shift register initially zero, arbitrary
  real transition weights, and a terminal weight depending on the final
  register; call its total G(n). If h(n)=o(log n) and
  F(n)=a0 log_2 n+G(n)+h(n) gains at least one on every edge
  2u->3u (u>=1) and 8u+7->9u+8 (u>=0), then
  F(n)=c log_2 n+o(log n) with c>=1/log_2(9/8). In particular such
  an F cannot also satisfy F(n)<=log_q n+O(1) for any q>9/8.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:08:13Z
---

# theory/spine_potential/paid_excursion/L9014_binary_block_rank_rigidity

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9014_binary_block_rank_rigidity/_proof|_proof]]: Proof of L9014.

***

The function reads every digit, with complete initial and terminal
costs. The restriction is fixed-width additive memory, rather than a fixed
number of digits. The two edges are exactly the admitted words 1 and 110
in the coordinate x=4t-1, as derived in the
[[research/spine_potential/paid_excursion/arithmetic/least_starts|least-start and two-branch discussion]].

The proof uses the complete multiplication-by-three carry graph, then a
dyadic Fourier coboundary argument. It does not assert random digits on an
orbit. The finite graph ranks and exact finite optimization certificates
are tests of the proof, not premises of its all-width conclusion.

## Verification

Author-recorded proof; no independent verification tier is asserted.
Read [the argument](_proof.md). From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/arithmetic/evidence/main.py`.
The [[research/spine_potential/paid_excursion/arithmetic/evidence/_index|exact evidence]]
states the finite coverage and retains every required witness. Computation
does not replace the general mathematical argument.

## Roadmap

Arbitrary finite automata, joint binary/ternary readings, unbounded
memory and source-dependent charges lie outside this theorem. The rank
price L9005 and the positive-integer two-branch avoidance question remain open.
The [[research/spine_potential/paid_excursion/arithmetic/_index|arithmetic supplier analysis]]
places this result in the whole-target sketch.
