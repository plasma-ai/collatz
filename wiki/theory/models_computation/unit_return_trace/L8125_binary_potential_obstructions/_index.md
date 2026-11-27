---
name: theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions
title: "Obstructions to fixed binary-window and moment potentials"
desc: "Exact cyclic-word ranks and a positive rational dependence rule out the specified globally monotone potentials."
id: "L8125"
statement: "Let F_h(n) count nonzero length-h windows in the finite binary expansion padded with zeros in both directions. For 1<=h<=10, if W(n)=w dot F_h(n), with real w, satisfies W(3n+1)<=W(n) for every positive odd n, then W is identically zero; the same holds for the reversed inequality. The same conclusion holds for every linear combination of F_4 and the four occupied-bit moments (maximum position, sum of positions, sum of squared positions, sum of pair distances), evaluated on the odd part of n."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# Obstructions to fixed binary-window and moment potentials

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/_proof|_proof]]: Exact cyclic-word ranks and a positive rational dependence rule out the specified globally monotone potentials.

[[theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/evidence/_index|evidence/]]: Exact construction checks and retained inputs for the stated clauses.

***

This obstruction concerns the specified finite-dimensional classes of scalar functions. Full dyadic thresholds are used because \(F_h(2^a n)=F_h(n)\). Threshold 10 breaks that identity at its odd factor, whereas both production-five and both minus-sign cycle balances remain zero for their own maps.

The window theorem is proved only for \(1\le h\le10\). The moment theorem uses an exact positive dependence on all 2,047 odd integers from 3 through 4095, together with a rank-12 certificate and a matching function-space bound. Neither result covers profile-dependent weights, nonlinear functions, or height-dependent corrections.

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

## How to verify

Read _proof.md. The [executable evidence](evidence/_index.md) gives the exact finite scope and runs from an ordinary clone.

## Roadmap

The stated construction or obstruction is complete at author-recorded standing. It does not exclude nonterminal Collatz cycles. The [[research/models_computation/unit_return_trace/_index|research argument]] gives the consumer, controls and remaining gap.
