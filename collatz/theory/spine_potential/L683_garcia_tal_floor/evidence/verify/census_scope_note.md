---
name: theory/spine_potential/L683_garcia_tal_floor/evidence/verify/census_scope_note
title: Census scope note — the conditional two-point cap (kernel-checked)
desc: |
  Kernel-checked scope fact locating the census bound's content: every
  synchronized-collision-free set of integers that reach 1 has at most
  two elements, so under the Collatz conjecture GT6Census holds
  trivially with C = 2, r = 1/2, J = 0 — hence finite computation can
  neither corroborate nor refute the census bound, whose entire
  content sits on sets disjoint from the reachers-of-1. Tier-0 author
  record; refutes nothing; L683's tier cell is untouched.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# Census scope note — the conditional two-point cap (kernel-checked)

***

**Ladder label:** author-recorded scope instrument (tier 0 as a record),
kernel-checked. It moves no tier cell — the ledger row stays
`proved | 2 | Collatz.L683.claim` — and it refutes nothing: `GT6Census` is
proved unconditionally in the landed L683 package, and the cap below cannot
be used to prove it, because the cap is conditional on the elements reaching
`1`, which is the open conjecture.

## The scope theorem

Kept runnable beside this note as
[[theory/spine_potential/L683_garcia_tal_floor/evidence/verify/CVG892ScopeNote.lean|CVG892ScopeNote.lean]]
(sorry-free; every declaration inside `[propext, Classical.choice,
Quot.sound]`):

- `Collatz.cvg892_card_le_two` — **every synchronized-collision-free finite
  set of integers that reach `1` has at most 2 elements.** Mechanism: `1`
  sits on a 2-cycle of `T` (`T(1) = 2`, `T(2) = 1`), so every even iterate
  fixes `1` (`cvg892_iterate_even_one`); if `a` reaches `1` at time `r_a`
  and `b` at time `r_b` with `r_a ≡ r_b (mod 2)`, the single time
  `r_a + 2 r_b` sends both to `1`
  (`cvg892_synchronouslyCollides_of_parity`); three members give three
  stopping times in two parity classes, so some pair collides.
- `Collatz.cvg892_gt6Census_of_reachesOne` — **the conditional
  triviality**: if every positive integer reaches `1` — the Collatz
  conjecture — then `GT6Census` holds with the explicit witness `C = 2`,
  `r = 1/2`, `J = 0`, at every dyadic scale.

## What the cap locates

Finite computation can neither corroborate nor refute the census bound:
every configuration a computation can ever exhibit is capped at 2 points —
astronomically below the bound at any scale — and under the conjecture the
census target is trivially true. The bound's entire content therefore sits
on sets **disjoint** from the reachers-of-1: exactly the hypothetical
divergent configurations the L683 reduction feeds it. (Secondary numeric
fact, recorded beside the cap: the compiled witness constants make the
unconditional bound non-trivial, `C·rʲ < 1`, first at `j = 8209`.)

This is a different fact from the unconditional trivially-true region the
landed package itself records (`29 ≤ j ≤ 4032` via `gtMajorant ≥ 1` in
`lean/Collatz/SpinePotential/L683_GarciaTalFloor/QualitativeTarget.lean`):
that region is scale-local and unconditional; the cap here is scale-global
and conditional on the conjecture.

## Rerun

The note imports only the landed qualitative-target module. From `lean/`
with the corpus built (`lake build`):

```sh
lake env lean -DautoImplicit=false \
  ../collatz/theory/spine_potential/L683_garcia_tal_floor/evidence/verify/CVG892ScopeNote.lean
```

Exit 0 with exactly four printed axiom lines, each inside
`[propext, Classical.choice, Quot.sound]`. The `-DautoImplicit=false` flag
is load-bearing: `lake env lean` does not apply the lakefile's
`autoImplicit = false` option on its own. The file's body is the author
record unchanged apart from path-law repairs: its import line names the
tracked module `Collatz.SpinePotential.L683_GarciaTalFloor.QualitativeTarget`
in place of the authoring run's scratch module name, and the header
comment's dead scratch-artifact pointer and scratch-status phrasing are
repaired to record status. The theorems and proofs are byte-unchanged.
