---
name: theory/g0_cycles/L10593_four_phase_closed_return
desc: "Four actual phases of word (1^12,2,3,7) reconstruct a closed primitive fifteen-cycle of conductor 13 and smaller maximum."
id: L10593
statement: |
  Let x be the anchored rational 3x+1 cycle with exponent word
  (1^12,2,3,7), reduced conductor 2428309=13*186793, and indices 0..14.
  The mass-one four-phase relation
  y_0=-13561*x_7+100198*x_11-86610*x_13-26*x_14=131/13
  extends to the positive literal return with exponent word
  (1,1,1,3,1,1,1,1,1,2,1,2,1,2,5) and phases
  (131,203,311,473,179,275,419,635,959,1445,1087,1637,1231,1853,1393)/13.
  This target has primitive odd period 15 and maximum 1853/13, strictly
  below the original maximum 2188171493/2428309. Its reduced conductor is
  13, so 186793 is cancelled but the target is not ordinary. A closed
  original-exponent clock starting at the integer root 131 constructs
  every edge without a supplied target word. No ordinary-source
  coverage or new rational-cycle class is asserted.
status: proved
tier: 0
depends_on: [L10592]
created: 2026-10-28T18:42:29Z
updated: 2026-10-28T18:42:29Z
---

# theory/g0_cycles/L10593_four_phase_closed_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10593_four_phase_closed_return/_proof|_proof]]: Exact four-phase relation, closed source clock, literal target and original-maximum comparison.

***

**Standing.** Author-recorded, tier 0. The [proof and exact certificate](_proof.md)
retain every edge, the seam, the four actual phases and original rank.
The target class is among the previously retained rational p-cancelling
classes; the assertion concerns its source-conditioned construction.

**Dependency role.** [[theory/g0_cycles/L10592_closed_source_clock/_index|L10592 decodes the closed source clock]]
and proves that its target exponents are literal valuations. The remaining
calculation is finite exact arithmetic.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence/_index|portable evidence]]
recomputes the source, the certificate and the source-only root selection,
with ordinary controls. No cached success is an input.

## Roadmap

The finite assertion is complete. The
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/_index|ordinary full-determinant supplier]]
remains open; conductor 13 has not been cancelled by this return.
