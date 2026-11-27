---
name: theory/models_computation/L9905_separable_profile_obstruction
desc: "An exact positive integer balance excludes arbitrary local corrections plus arbitrary separate height-profile readouts."
tags: []
sources: []
id: L9905
statement: |
  With f, P_h and E defined by L9883 and L9893, no function
  S(n)=A(f(n))+sum_(h=2..H(n)) g(H(n),h,P_h(n)), where A and g
  are arbitrary real functions, strictly decreases on every compressed
  even-unit edge n -> E(n/2). The same holds for fixed finite
  lexicographic tuples whose coordinates each have this form. A retained
  positive integer balance on 2713 distinct even-unit sources cancels
  all 3433 local and profile-indicator coordinates exactly; its edges
  expand into 6300 native shortcut steps. The result requires neither
  finite support nor a lower bound on A or g and does not cover joint
  readouts of adjacent profile coordinates or nonlinear mixing of energies.
status: proved
tier: 0
depends_on: [L9883, L9893]
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:52:31Z
---

# theory/models_computation/L9905_separable_profile_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9905_separable_profile_obstruction/_proof|_proof]]: A positive integer cancellation of indicator coordinates obstructs all separable profile functions.

***

The [proof](_proof.md) reduces the arbitrary-function statement to an
exact finite cancellation certificate. The functions may depend on
height, position and signed profile value without any regularity.

**Standing: author-recorded, tier 0.** The certificate and reduction have
no independent examination or Lean warrant. This is a class exclusion,
not a refutation of the target conjecture.

## Verification

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/main.py --part separable
```

The retained input `separable_integer_groups.json` supplies 1640 positive
integer weight groups and their actual source integers. The checker
rebuilds all native paths and profile coordinates, checks positive weights,
and verifies each exact balance. It uses no optimizer or cached success.
The [[research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/_index|shared evidence contract]]
states its arithmetic and coverage.

## Roadmap

No gap is asserted in the scoped author argument. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/information_refinements|adjacent-profile repair]]
escapes this balance, has an exact finite prototype, and lacks a global
construction and payment proof.
