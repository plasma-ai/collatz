---
name: theory/models_computation/L8420_negative_one_return_descent
title: "L8420: guarded negative-one return descent"
desc: "A native negative-one chart gives a closed nonterminal unit output with smaller minimum and whole maximum on an explicit cyclic block language."
tags: []
sources: []
id: L8420
statement: "Let T(x)=x/2 for even integers and (3x+1)/2 for odd integers. Suppose one traversal, or a positive number of traversals, of a positive integer T-cycle has a cyclic parity decomposition into N=1 and P=1010000001101. At every block boundary set y=(x-1)/2, replace N by N and P by U=0001110110000, and use the literal T-steps within each output block. This defines a positive integer nonterminal T-cycle, with the same total length and odd count as the chosen source traversal, whose minimum and whole maximum are both strictly smaller than those of the source cycle. All boundary values come from that one original source. Consequently a nonterminal T-cycle of least whole maximum, or of least minimum, cannot admit this cyclic decomposition."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:00:00Z
updated: 2026-10-27T23:01:52Z
---

# L8420: guarded negative-one return descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8420_negative_one_return_descent/_proof|_proof]]: Full cyclic guards and endpoint inequalities for the native negative-one return construction.

***

**Standing.** Author-recorded tier 0. The
[[theory/models_computation/L8420_negative_one_return_descent/_proof|proof]]
includes the cyclic endpoint guards, ordinary integrality, positivity,
nonterminality, and both strict inequalities. No independent verification or
universal cycle exclusion is asserted.

The construction allows arbitrarily long runs of the block N, followed by the
specified return P. Its output need not remain in the source language. The
conclusion therefore restricts an extremal counterexample; it does not by
itself exclude every cycle in that language.

The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/_index|negative-template sketch]]
uses this result for the height-capped assembly step and states the missing
source-selection theorem.

## Verification

The written proof is the warrant for the conditional infinite statement.
From the repository root, the exact finite checks run with

```sh
uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/main.py
```

That entry point checks the displayed word identities, full residue guards,
prefix inequalities and finite rational controls. Its census does not supply
the universal source-selection theorem.

## Roadmap

No mathematical obligation remains for the stated author-recorded conditional
construction. Coverage of an arbitrary ordinary unit source remains open in
the linked sketch.
