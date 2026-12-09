---
name: theory/g0_cycles/L2825_native_period_certificates
desc: "Three explicit primitive native cycles admit no shorter nonconstant cycle at their forcing, with a bounded prime-power extension for the period-41 example."
tags: []
sources: []
id: L2825
statement: |
  For each (K,A) in {(41,65),(94,149),(306,485)}, the exact word
  in the proof's native_words.json determines a positive primitive
  rational unit cycle with full denominator q. There is no positive
  nonconstant 3x+q integer cycle of primitive odd period below K.
  The respective q are 44835377399, the displayed 119-bit conductor,
  and the 439-bit conductor in that exact input. Furthermore for
  p=44835377399 and every 1<=j<=446709 there is no positive
  nonconstant rational unit cycle of primitive odd period below 41
  whose reduced denominator divides p^j, equivalently no such
  3x+p^j integer cycle. No same-period maximum exclusion or
  unbounded prime-power conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:34:10Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2825_native_period_certificates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2825_native_period_certificates/_proof|_proof]]: Three explicit primitive native cycles admit no shorter nonconstant cycle at their forcing, with a bounded prime-power extension for the period-41 example.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed.

The [[theory/g0_cycles/L2825_native_period_certificates/_proof|proof gives the exact reduction and scope]].
The [[research/g0_cycles/nonaffine_words/source_constraints/evidence/_index|shared executable evidence checks its finite inputs and literal controls]].
The [[research/g0_cycles/nonaffine_words/source_constraints/_index|whole-source sketch keeps ordinary coverage open]].

## Roadmap

The stated finite native-period certificates are closed at author standing (tier 0; no independent review or Lean formalization). Establishing general ordinary-source coverage in [[research/g0_cycles/nonaffine_words/source_constraints/_index|the whole-source sketch]] remains open.
