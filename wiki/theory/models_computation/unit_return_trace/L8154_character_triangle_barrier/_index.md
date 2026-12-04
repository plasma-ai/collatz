---
name: theory/models_computation/unit_return_trace/L8154_character_triangle_barrier
title: "The character triangle bound cannot certify an empty zero fiber"
desc: "The character triangle bound cannot certify an empty zero fiber."
id: "L8154"
statement: "Let W be a nonempty finite multiset of M residues modulo D>=1 and S(t)=sum_(c in W)exp(2*pi*i*t*c/D). The triangle upper bound (M+sum_(t=1)^(D-1)abs(S(t)))/D for the multiplicity of zero is always at least one. Also the residue sets {0,25,50,75,100} and {1,26,51,76,101} modulo 125 have identical Fourier moments at frequencies -4 through 4 but zero multiplicities one and zero respectively."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# The character triangle bound cannot certify an empty zero fiber

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8154_character_triangle_barrier/_proof|_proof]]: Exact argument, hypotheses, and limitations.

***

Let W be a nonempty finite multiset of M residues modulo D>=1 and S(t)=sum_(c in W)exp(2*pi*i*t*c/D). The triangle upper bound (M+sum_(t=1)^(D-1)abs(S(t)))/D for the multiplicity of zero is always at least one. Also the residue sets {0,25,50,75,100} and {1,26,51,76,101} modulo 125 have identical Fourier moments at frequencies -4 through 4 but zero multiplicities one and zero respectively.

The first clause concerns this particular absolute-value bound. The
second concerns abstract residue measures, not asserted numerator sets
of actual Collatz words. Neither refutes a signed arithmetic estimate
using the full word law and height restrictions.

## Evidence and standing

Author-recorded tier 0. [_proof.md](_proof.md) gives the argument
and its scope; no independent review or Lean warrant is asserted.
[[research/models_computation/unit_return_trace/word_boundaries/evidence/_index|The shared executable evidence reconstructs the exact inputs and states the finite coverage]].

## Roadmap

The stated argument is complete at author level.
[[research/models_computation/unit_return_trace/word_boundaries/_index|The complete cycle-exclusion sketch keeps the remaining lattice and literal-height compatibility gaps explicit]].
