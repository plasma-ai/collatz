---
name: theory/models_computation/unit_return_trace/L8123_integral_cartier_adjoint
title: "An integral Cartier adjoint for the firing quotient"
desc: "Odd-coefficient extraction with the exact binomial multiplier descends integrally and is adjoint to squaring."
id: "L8123"
statement: "Under the hypotheses of L8120 with even Q_i, define A, lambda, Psi, E_2 and B as below. The map C(g)=E_2(Bg) descends to A, satisfies C Psi=M_(z^((m-1)1/2)), and is adjoint to Psi under the unimodular pairing lambda(gh). Consequently trace(C^j)=trace(Psi^j)=1+gcd(2^j-1,D) for j>=1."
status: "proved"
depends_on: ["L8120"]
tier: 0
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# An integral Cartier adjoint for the firing quotient

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8123_integral_cartier_adjoint/_proof|_proof]]: Odd-coefficient extraction with the exact binomial multiplier descends integrally and is adjoint to squaring.

[[theory/models_computation/unit_return_trace/L8123_integral_cartier_adjoint/evidence/_index|evidence/]]: Exact construction checks and retained inputs for the stated clauses.

***

Plain even-coefficient extraction fails to preserve the relations. Multiplication by the full product \(B\) repairs the defect over \(\mathbb Z\). The resulting operator retains the raw binary phase before normal form, but its power traces still have the stated lattice expression.

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]] supplies integral normal forms, the ordered stable fibers and their recurrent representatives used in the pairing and trace splitting.

## How to verify

Read _proof.md. The [executable evidence](evidence/_index.md) gives the exact finite scope and runs from an ordinary clone.

## Roadmap

The stated construction or obstruction is complete at author-recorded standing. It does not exclude nonterminal Collatz cycles. The [[research/models_computation/unit_return_trace/_index|research argument]] gives the consumer, controls and remaining gap.
