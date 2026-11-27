---
name: theory/models_computation/L7701_finite_fibre_length_obstruction
title: "Finite fibres bound automatic length distortion"
desc: "The padding-tail pumping argument excludes exact automatic graphs for a repeated expanding block and a valuation-based inverse constructor."
tags: []
sources: []
id: "L7701"
statement: "For a synchronous relation R on canonical positive binary integers, finite fibres R(x,.) imply a uniform constant c with L(y)<=L(x)+c for every R(x,y). Consequently the exact positive transitive closure of Q(x)=(9x+10)/8 on x congruent to 6 modulo 8 is not synchronous automatic. Also the graph z -> p, for odd z congruent to 2 modulo 9, s=v3(4z+1), and p+1=2^(s-1)(4z+1)/3^s, is not synchronous automatic."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:49:07Z
---

# Finite fibres bound automatic length distortion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7701_finite_fibre_length_obstruction/_proof|_proof]]: Finite-fibre pumping, unbounded binary length gaps, and the distinction between exact reachability and order extension.

***

Canonical binary words may be read most-significant or least-significant
digit first, with the shorter track padded at its right end. A synchronous
relation means a regular language of these convolutions. If every fibre
\(R(x,\cdot)\) is finite, there is a constant \(c\) with
\(L(y)\le L(x)+c\) for every \(R(x,y)\). The same statement applies
after interchanging the coordinates.

Two consequences concern exact relations, not their possible order
extensions. The positive transitive closure of
\(Q(x)=(9x+10)/8\), guarded by \(x\equiv6\pmod8\), is not
synchronous automatic. Neither is the graph of the following constructor
on odd \(z\equiv2\pmod9\):

\[
 s=v_3(4z+1),\qquad p+1=2^{s-1}(4z+1)/3^s.
\]

**Standing and verification.** The [elementary proof](_proof.md) is
author-recorded, tier 0. No external automatic-structure theorem, executable
enumeration, independent review, or Lean warrant is needed or asserted.

## Roadmap

The exact representation obstruction is closed at author standing. Both
examples admit simple well-founded automatic overapproximations in the
stated directions; the result leaves the
[[research/models_computation/automatic_order_compatibility/_index|global comparison problem]]
open.
