---
name: theory/models_computation/L9893_complete_window_odd_lift
desc: "Complete binary-window histograms of ternary truncations have exact native transport; an actual odd-run lift makes any natural reserve pay every odd edge."
tags: []
sources: []
id: L9893
statement: |
  For every complete binary-window width w, the histograms N_(h,s) of ternary truncations satisfy the literal deletion/insertion identity N(n)-N(Tn)=A(n)-1_[n odd]B(Tn) on every halted shortcut source n>1. The pair moments and nonnegative-filter peaks defined in the proof are natural and nonincreasing on even edges when unguarded. Define E(n),k(n) by the actual odd-run exit, with E(1)=1,k(1)=0. For every total nonnegative rational S on the even positive integers and 1, with S(1)=0 and a fixed integral denominator, R(n)=S(E(n))+k(n) has a global lower bound, clears to a natural function, pays one at every odd edge, and pays an even edge precisely when S(n)-S(E(n/2))>k(n/2).
status: proved
tier: 0
lean: Collatz.L9893.claim
depends_on: []
created: 2026-10-28T09:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/models_computation/L9893_complete_window_odd_lift

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9893_complete_window_odd_lift/_proof|_proof]]: Author argument with literal-integer compatibility and explicit scope.

***

The [proof](_proof.md) gives the complete author argument and its scope.

**Standing: author-recorded, tier 0.** The declaration named in the
`lean:` field, `Collatz.L9893.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no other independent
examination is claimed, so the tier stays as recorded. This is not a proof
of the Collatz conjecture.

The construction supplies exact transport and an all-input class of paid
edges. It does not choose S or pay every even edge. Arbitrary q-guards may
be evaluated at the actual exit, preserving the odd-edge identity.

## Verification

The shared [[research/models_computation/nonlinear_divisibility_reserves/evidence/_index|literal certificate checker]]
recomputes the integer sources and exact rational balances from retained
inputs. From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/evidence/main.py
```

The relevant components are `transport`, `controls`. Each may also be selected with
`--part <name>`. The default runs them all. The finite fixtures exercise the definitions; the proof on this page, not
the sample, establishes the all-input identities and payment implication.

## Roadmap

The stated result has no unproved mathematical premise in its author
argument. Its scope does not settle the [[research/models_computation/nonlinear_divisibility_reserves/_index|remaining all-input reserve construction]].
