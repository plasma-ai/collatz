---
name: theory/models_computation/L7702_exact_carry_phase_language
title: "The exact reachable carry-phase language"
desc: "A native residue condition characterizes every one-foreign-digit normalization state, including the signed and quinary controls."
tags: []
sources: []
id: "L7702"
statement: "Let a>=3 be odd and 0<=c<a. A word U d V with binary words U,V and one base-a digit 0<=d<a is interpreted from an initial value 1 by binary affine maps x->2x+e and the base-a map x->ax+d. It is reachable after t->c from the canonical word of some positive odd integer greater than 1, by value-preserving adjacent binary/base-a carry swaps before the left boundary conversion, if and only if its value n is congruent to c modulo a. Specifically, if U represents prefix value P, V has j bits and value v, then n=(aP+d)2^j+v, u=(n-c)/a=P2^j+(d2^j+v-c)/a is a positive integer, and the source 2u+1 reaches U d V after that dynamic step and exactly j swaps. The language is regular."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:49:07Z
---

# The exact reachable carry-phase language

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7702_exact_carry_phase_language/_proof|_proof]]: The exact guard reconstructs one positive source, instead of merely accepting a locally compatible residue.

***

Fix an odd integer \(a\ge3\) and an integer \(c\) with \(0\le c<a\).
Use a marker with value one, binary symbols \(f,t\) acting by
\(2x,2x+1\), and base-\(a\) symbols \(d\in\{0,\ldots,a-1\}\)
acting by \(ax+d\). After the odd dynamic rule \(t\to c\), commute
the new base-\(a\) digit to the left using the value-preserving rules

\[
 e d\ \longrightarrow\ d'e',\qquad
 d'=\lfloor(ae+d)/2\rfloor,\quad e'=(ae+d)\bmod2,
\]

where \(e,e'\) denote binary bits. Stop before converting the leftmost
base-\(a\) digit at the marker. A word \(U d V\), with \(U,V\)
binary, occurs in this phase from a positive canonical odd source greater
than one if and only if its represented integer is \(c\pmod a\).

The corresponding native shortcut map has odd branch
\((an+b)/2\), where \(b=2c-a\). The cases \((a,b,c)\) equal to
\((3,1,2),(3,-1,1),(5,1,3)\) are all covered. The phase language is
regular, but its regularity does not imply termination of the whole map.

**Standing and verification.** The [quotient-and-remainder proof](_proof.md)
is author-recorded, tier 0. The
[[research/models_computation/automatic_order_compatibility/evidence/_index|rewrite evidence]]
also reconstructs the actual source and carry path for the finite native
test domain. No independent review or Lean warrant is asserted.

## Roadmap

The exact phase characterization is closed at author standing. It supplies
the guard used by the
[[research/models_computation/automatic_order_compatibility/guarded_cones|finite cone construction]],
whose all-edge well-founded measure remains open.
