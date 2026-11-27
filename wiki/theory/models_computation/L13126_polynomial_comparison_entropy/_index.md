---
name: theory/models_computation/L13126_polynomial_comparison_entropy
desc: "The positive, signed and affine equal-gap binary comparison domains all have entropy log of the golden ratio, without an arithmetic noncoverage consequence."
tags: []
sources: []
id: L13126
statement: |
  Fix j>=1. Let eta be a one-sided infinite binary word, and let e
  be defined by one of R_j: e_t=eta_t+eta_(t+j),
  P_j: e_t=eta_t-eta_(t+j)+eta_(t+2j), or
  T_j: e_t=eta_t+eta_(t+j)+eta_(t+2j)-1. In each case restrict eta
  to those words for which e is binary. Both the eta language and
  its e-image have entropy log(phi), phi=(1+sqrt(5))/2. The
  corresponding compact input languages are nowhere dense and have
  fair Bernoulli measure zero. Finite unions, fixed suffix-start
  pullbacks, and closed initial-state restrictions preserve the last
  two properties and the entropy upper bound. These formal-word
  properties do not assert that any ordinary eternal native source
  is outside a specified comparison bank.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:47:57Z
updated: 2026-10-30T12:47:57Z
---

# theory/models_computation/L13126_polynomial_comparison_entropy

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13126_polynomial_comparison_entropy/_proof|_proof]]: Fibonacci chain counts and finite-window maps with uniformly bounded fibers give the exact entropy and its formal scope.

***

**Standing.** Author-recorded proof, tier 0. There is no independent
verification or Lean proof. The [complete argument](_proof.md) establishes
only the stated conditional construction or obstruction; E9 and Collatz
boundedness remain open.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/_index|The source-qualified sketch identifies the missing arithmetic coverage and complete continuation inputs]].
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/_index|The exact evidence retains the finite witnesses and recomputes their obligations]].

## How to verify

Read the statement and proof, then run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/main.py
```

## Roadmap

The stated result is proved at author scope. Its application to universal
native exclusion requires the separate coverage or continuation input
identified in the research sketch.
