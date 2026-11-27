---
name: theory/models_computation/L9891_finite_lattice_obstructions
desc: "Pure finite-support additive lattice ranks are impossible; a literal native return also excludes all functions of 256 lattice counts and the specified local data."
tags: []
sources: []
id: L9891
statement: |
  For R_delta(n)=sum_{a,b>=0} delta(floor(n/(2^a3^b))) with delta(0)=0 and delta supported on finitely many positive integers, no real delta makes R_delta strictly decrease on every halted shortcut edge with positive ternary-unit source. Separately, for q and f of L9883, no scalar or finite lexicographic tuple of arbitrary functions of f, ternary length, six leading ternary digits, transient entry path and R_1,...,R_256 can strictly decrease on every such edge, where R_j counts floor values equal to j. The latter exclusion is witnessed by one 1054-step literal return of the complete stated data.
status: proved
tier: 0
depends_on: [L9883]
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:27:23Z
---

# theory/models_computation/L9891_finite_lattice_obstructions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9891_finite_lattice_obstructions/_proof|_proof]]: Author argument with literal-integer compatibility and explicit scope.

***

The [proof](_proof.md) gives the complete author argument and its scope.

**Standing: author-recorded, tier 0.** No independent examination or Lean
warrant is claimed. This is not a proof of the Collatz conjecture.

The two clauses have different scopes: the additive theorem has arbitrary
finite support and no local correction; the nonlinear theorem allows
arbitrary functions but only of the data returned by its literal witness.

## Verification

The shared [[research/models_computation/nonlinear_divisibility_reserves/evidence/_index|literal certificate checker]]
recomputes the integer sources and exact rational balances from retained
inputs. From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/evidence/main.py
```

The relevant components are `lattice`. Each may also be selected with
`--part <name>`. The default runs them all. The finite certificate implies
the universal exclusion only by the proof on this page.

## Roadmap

The stated result has no unproved mathematical premise in its author
argument. Its scope does not settle the [[research/models_computation/nonlinear_divisibility_reserves/_index|remaining all-input reserve construction]].
