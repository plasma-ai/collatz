---
name: theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness
title: "Anchored boundary tightness"
desc: "The exact finite-domain envelopes require a pointwise upper bound; this open condition is equivalent to Collatz."
tags: []
sources: []
id: "L5001"
statement: "For S(n)=(3n+1)/2^v2(3n+1), b(n)=8 floor(log2 n), and J>=1, stop at the first hit of 1 or an integer at least 2^J, with stopping time zero for an initial exterior or terminal point. Define U_(2^J)(m)=max over stopped times t of [t+b(S^t(m))], and infinity if the stopped path never ends. For every positive odd integer m, sup_(J>=1) U_(2^J)(m) is finite."
status: "open"
depends_on: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Anchored boundary tightness

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness/evidence/_index|evidence/]]: Exact finite witnesses and checks for L5001, delegated to the self-contained annular evidence implementation.

[[theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness/finite_elimination|finite_elimination]]: Monotone finite-domain envelopes retain cycles and exact exterior addresses; their pointwise finiteness is C-equivalent.

***

## Statement and standing

For every fixed positive odd m, the exact finite-domain values U_(2^J)(m)
defined in [[theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness/finite_elimination|the finite-elimination construction]]
have a finite supremum over J. This is open and equivalent to every positive
integer reaching 1. No tier is assigned to the open statement.

The supporting page proves the equivalence and the monotonicity of the finite
envelopes, with cycles retained. These facts do not supply the pointwise bound.

## How to verify

Read the argument and run, from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness/evidence/main.py
```

The [[research/models_computation/annular_gluing/evidence/_index|shared evidence page]] states the exact coverage,
arithmetic, and limitations. A successful finite run does not promote the tier.

## Roadmap

- [ ] Bound the envelopes at one fixed arbitrary positive integer as J grows.
- [ ] Control both nontrivial cycles and escaping trajectories in that bound.

The [[research/models_computation/annular_gluing/_index|annular sketch]] supplies a non-return payment and records
the tested failures of proposed return corrections.
