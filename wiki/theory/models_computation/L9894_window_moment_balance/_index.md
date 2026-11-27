---
name: theory/models_computation/L9894_window_moment_balance
desc: "Twenty-one literal paths balance every q-guarded additive width-one/two window moment, while a nonadditive peak escapes that balance."
tags: []
sources: []
id: L9894
statement: |
  With the moments and odd-run exit of L9893 and local machine data from L9883, no scalar R(n)=Phi(lambda(E(n)),k(n))+sum_{w=1,2;s<=t;p=0,1} a_{q(E(n)),w,s,t,p} M_{w,s,t,p}(E(n)), with arbitrary real Phi and coefficients a, strictly decreases on all positive ternary-unit shortcut edges. Here lambda=(f,ternary length,six leading ternary digits,transient entry path). The exclusion also holds for fixed finite lexicographic tuples and needs no lower bound. A positive rational balance on 21 native paths proves it. The q=33 guarded peak with filter (0,0,0,1) and p=0 has positive weighted drop on this same balance.
status: proved
tier: 0
depends_on: [L9883, L9893]
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:27:23Z
---

# theory/models_computation/L9894_window_moment_balance

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9894_window_moment_balance/_proof|_proof]]: Author argument with literal-integer compatibility and explicit scope.

***

The [proof](_proof.md) gives the complete author argument and its scope.

**Standing: author-recorded, tier 0.** No independent examination or Lean
warrant is claimed. This is not a proof of the Collatz conjecture.

The moment coefficients may depend on q only. Matched data such as height
and valuations can enter the arbitrary local correction, but the witness
does not balance moment coefficients indexed by those data across paths.

## Verification

The shared [[research/models_computation/nonlinear_divisibility_reserves/evidence/_index|literal certificate checker]]
recomputes the integer sources and exact rational balances from retained
inputs. From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/evidence/main.py
```

The relevant components are `moments`. Each may also be selected with
`--part <name>`. The default runs them all. The finite certificate implies
the universal exclusion only by the proof on this page.

## Roadmap

The stated result has no unproved mathematical premise in its author
argument. Its scope does not settle the [[research/models_computation/nonlinear_divisibility_reserves/_index|remaining all-input reserve construction]].
