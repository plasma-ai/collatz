---
name: theory/models_computation/L5874_rotation_concatenation_compression
title: "L5874 \u2014 rotation-concatenation cycle compression"
desc: "A unit sum of rotation slopes transfers integrality from a concatenation to its shorter template, with integer terminal recovery."
tags: []
sources: []
id: L5874
statement: |
  Let u be a binary word of length m with j>=1 ones and D0=2^m-3^j>0.
  Let w be a concatenation of r>=2 cyclic left rotations rot^(t_i)(u).
  For a_t the number of ones in the first t letters of u, put
  S=sum_i 3^(a_(t_i))/2^(t_i), viewed modulo the odd integer D0.
  If the periodic point of w for shortcut 3x+1 is a positive integer
  and S is a unit modulo D0, then the periodic point of u is a
  positive integer. If u is terminal, w is terminal. In particular
  no least-period nonterminal positive integer cycle has such a
  representation by a template shorter than its least period.
  For D0=1 the unit condition means gcd(numerator(S),1)=1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:17:11Z
---

# L5874 — rotation-concatenation cycle compression

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5874_rotation_concatenation_compression/_proof|_proof]]: A unit sum of rotation slopes transfers integrality from a concatenation to its shorter template, with integer terminal recovery.

***

This is an actual conditional compression theorem on a restricted cyclic language. It gives no theorem that every integer cycle belongs to that language.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or formal verification is asserted. The
[[theory/models_computation/L5874_rotation_concatenation_compression/_proof|proof gives the complete argument and its scope]].

**Evidence.** The shared
[[research/models_computation/integer_geometry_transfers/cycle_compression/evidence/_index|exact checks reconstruct the witnesses and test the stated finite obligations]].
Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/integer_geometry_transfers/cycle_compression/evidence/main.py
~~~

## Roadmap

The stated result is complete at author standing. It supplies no universal
integer-cycle selector. The
[[research/models_computation/integer_geometry_transfers/cycle_compression/_index|compression sketch identifies the remaining selection obligation]].
