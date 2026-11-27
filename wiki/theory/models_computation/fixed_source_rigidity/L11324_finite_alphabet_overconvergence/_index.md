---
name: theory/models_computation/fixed_source_rigidity/L11324_finite_alphabet_overconvergence
title: "L11324: Finite-alphabet polynomial-cleared overconvergence"
desc: "A finite alphabet forces eventual periodicity whenever a nonzero polynomial clears the series to radius greater than one."
tags: []
sources: []
id: "L11324"
statement: "Let K be a complete valued field, A a finite subset of K, and f(X)=sum_(n>=0)e_n X^n with e_n in A. There exists a nonzero h in K[X] such that the formal product h f has radius of convergence greater than 1 if and only if the sequence e_n is eventually periodic. In the forward implication h need not have integral coefficients. The assertion concerns polynomial-cleared overconvergence at zero, not arbitrary local continuations on disconnected domains."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T03:38:30Z"
updated: 2026-10-30T03:49:24Z
---

# L11324: Finite-alphabet polynomial-cleared overconvergence

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11324_finite_alphabet_overconvergence/_proof|_proof]]: A finite alphabet forces eventual periodicity whenever a nonzero polynomial clears the series to radius greater than one.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is claimed.

Let K be a complete valued field, A a finite subset of K, and f(X)=sum_(n>=0)e_n X^n with e_n in A. There exists a nonzero h in K[X] such that the formal product h f has radius of convergence greater than 1 if and only if the sequence e_n is eventually periodic. In the forward implication h need not have integral coefficients. The assertion concerns polynomial-cleared overconvergence at zero, not arbitrary local continuations on disconnected domains.

Read [_proof.md](_proof.md) for the complete argument.



## Roadmap

The stated result is complete at author scope. The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/_index|joint-refinement sketch]] keeps the uniform useful-height supplier and its native transfers open.

The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/evidence/_index|exact evidence]] retains the finite tests and their scope. From the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/type_refinements/evidence/main.py
