---
name: theory/models_computation/unit_return_trace/L8120_native_height_complex
title: "Literal unit addition on the native height complex"
desc: "An integral native-fiber chain map has a lattice-derived monomial trace and an explicit vanishing finite-height trace."
id: "L8120"
statement: "For odd m>=3 and integers Q_i>=2 with gcd(m,prod Q_i)=1 and D=prod Q_i-m^r>0, the weighted native-fiber path complex defined below has H_1=0 and H_0 free of rank D over Z[t_0,...,t_(r-1)]. Literal unit addition has a boundary-compatible lift, and its homological trace is D*t^x if x=L^(-1)1 is integral and zero otherwise. After the quotient t_i^(H+1)=0 its ordinary integer trace is zero for every finite H; the exact face exits of each cleared return are the displayed product formula."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# Literal unit addition on the native height complex

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8120_native_height_complex/_proof|_proof]]: An integral native-fiber chain map has a lattice-derived monomial trace and an explicit vanishing finite-height trace.

[[theory/models_computation/unit_return_trace/L8120_native_height_complex/evidence/_index|evidence/]]: Exact construction checks and retained inputs for the stated clauses.

***

The formal trace and the ordinary trace after bounding every firing count are different invariants. The construction retains whole nonnegative integer exponents, including every binary phase. Its height boundary is explicitly nonzero on actual unit-return controls.

The calibration unit fixed-state counts are \(1,0,0,3,3,797\), in the order terminal, rational \(19/5\), rational \(5/7\), the two production-five cycles, and threshold 10. The formal trace is derived by integral homology before those counts are used to check it.

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

## How to verify

Read _proof.md. The [executable evidence](evidence/_index.md) gives the exact finite scope and runs from an ordinary clone.

## Roadmap

The stated construction or obstruction is complete at author-recorded standing. It does not exclude nonterminal Collatz cycles. The [[research/models_computation/unit_return_trace/_index|research argument]] gives the consumer, controls and remaining gap.
