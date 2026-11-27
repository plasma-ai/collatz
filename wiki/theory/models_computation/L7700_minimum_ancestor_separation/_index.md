---
name: theory/models_computation/L7700_minimum_ancestor_separation
title: "An exact minimum-ancestor separation at precision one"
desc: "A common positive incoming tree has two canonical heads congruent modulo three whose minimum ancestor ranks are in the opposite order, even allowing every inverse continuation."
tags: []
sources: []
id: "L7700"
statement: "For the halted shortcut Collatz map, define rho(h)=2^v3(h+1)(h+1)/3^v3(h+1) on positive odd integers and m(a) as the minimum rho(h) over all positive odd ancestors of the odd integer a, including a itself. Let z=59273317, x=79031089, y=5057989717, and p=15400959. Then x=I_2(z)<y=I_8(z), where I_j(z)=(2^j z-1)/3; x and y are canonical odd heads with v3(x+1)=v3(y+1)=0 and v3(y-x)=1. Moreover m(x)=79031090 and m(y)<=15400960, witnessed by T^17(p)=y. Every positive integer below x reaches 1 without hitting x."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:49:07Z
---

# An exact minimum-ancestor separation at precision one

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7700_minimum_ancestor_separation/_proof|_proof]]: Canonical predecessors reduce the universal inverse-continuation question to a complete finite forward exclusion.

[[theory/models_computation/L7700_minimum_ancestor_separation/evidence/_index|evidence/]]: A fresh checked C++ enumeration and literal inverse-word replay establish the finite exclusion needed by L7700.

***

Use the shortcut map \(T(n)=n/2\) on even inputs and
\(T(n)=(3n+1)/2\) on odd inputs, halted at one. An ancestor of \(a\)
reaches \(a\) in finitely many legal steps; the empty path is allowed.
For a positive odd integer \(h\), put

\[
 \rho(h)=2^{v_3(h+1)}\frac{h+1}{3^{v_3(h+1)}},\qquad
 m(a)=\min\{\rho(h):h\text{ is a positive odd ancestor of }a\}.
\]

The minimum is defined for odd \(a\), since the set is a nonempty subset
of the positive integers. No global termination premise is involved.
Let \(I_j(z)=(2^jz-1)/3\), used only when it is a legal odd predecessor.
The exact witness is

\[
 z=59273317,\quad x=79031089=I_2(z),\quad
 y=5057989717=I_8(z),\quad p=15400959.
\]

Here \(x<y\), \(v_3(y-x)=1\), and \(v_3(x+1)=v_3(y+1)=0\), but

\[
 m(x)=79031090>15400960\ge m(y).
\]

Thus retaining the smaller head in one residue class modulo three does
not preserve the best possible canonical ancestor rank, even after every
alternative continuation is allowed. Both heads reach the same positive
integer \(z\). This is a counterexample at precision one only: it says
nothing universal about another precision, adaptive precision, later
meetings, or payment relative to a specified earlier source.

**Standing and verification.** Proved at author standing, tier 0, by the
[finite reduction and exhaustive computation](_proof.md). There is no
independent review or Lean warrant. From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L7700_minimum_ancestor_separation/evidence/main.py`.
The checker compiles its retained C++ source and recomputes the exclusion;
it never consumes a cached success record.

## Roadmap

The stated instance is closed at author standing. The
[[research/models_computation/automatic_order_compatibility/_index|comparison construction]]
still needs a source-dependent invariant or a way to use alternative meetings.
