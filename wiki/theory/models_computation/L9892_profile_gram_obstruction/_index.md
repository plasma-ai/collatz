---
name: theory/models_computation/L9892_profile_gram_obstruction
desc: "One literal same-boundary segment has positive definite Gram increases through width twelve for both height weights, excluding all matched-local PSD kernels."
tags: []
sources: []
id: L9892
statement: |
  Use the signed profile P, unsigned profile C, local data lambda and Gram matrices G_(w,p) defined in the proof, with q from L9883 and p in {0,1}. For every 1<=w<=12, no function Phi(lambda,C)+sum_p tr(K_(lambda,C,p)G_(w,p)), with arbitrary real Phi and arbitrary real positive-semidefinite matrices K on each local fiber, strictly decreases on all halted shortcut edges with positive ternary-unit source. No lower bound is required, and the same exclusion holds for fixed finite lexicographic tuples. A literal 1054-step unit path has equal lambda and C at its endpoints and positive definite target-minus-source Gram differences at width twelve for both powers.
status: proved
tier: 0
depends_on: [L9883]
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:27:23Z
---

# theory/models_computation/L9892_profile_gram_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9892_profile_gram_obstruction/_proof|_proof]]: Author argument with literal-integer compatibility and explicit scope.

***

The [proof](_proof.md) gives the complete author argument and its scope.

**Standing: author-recorded, tier 0.** No independent examination or Lean
warrant is claimed. This is not a proof of the Collatz conjecture.

The witness allows arbitrary dependence on the matched local data and the
entire unsigned profile. It does not allow the matrices to depend on the
signed profile itself. Larger widths and other height weights remain outside
this exact witness theorem.

## Verification

The shared [[research/models_computation/nonlinear_divisibility_reserves/evidence/_index|literal certificate checker]]
recomputes the integer sources and exact rational balances from retained
inputs. From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/evidence/main.py
```

The relevant components are `gram`. Each may also be selected with
`--part <name>`. The default runs them all. The finite certificate implies
the universal exclusion only by the proof on this page.

## Roadmap

The stated result has no unproved mathematical premise in its author
argument. Its scope does not settle the [[research/models_computation/nonlinear_divisibility_reserves/_index|remaining all-input reserve construction]].
