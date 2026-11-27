---
name: theory/models_computation/L9901_mixed_piece_finite_construction
desc: "Exact finite mixed-piece synthesis escapes the hinge balances but fails natively; a three-source balance excludes two fixed repairs."
tags: []
sources: []
id: L9901
statement: |
  The retained 384-term nonnegative rational raw reserve, using q-guarded
  [v0 HQ0+v1 Q1+v2 H^3]_+, the declared separable hinges and H<=64 local
  lookups, has a total lower bound and its odd-run lift strictly pays all
  6428 retained native sources, including the 191 packet edges and sources
  514,560,517,523. It fails at 644->322. Adding H/2^20 preserves all those
  finite payments but fails at (7*2^64-2)->(7*2^63-1). No nonnegative
  combination a*S_fit+b*H+c*[3HQ0-H^3]_+ has global lifted payment: a
  retained three-source exact balance has weighted drop zero in all three
  raw columns and positive clock. This three-source certificate alone does
  not exclude the general mixed family. A finite central-plane arrangement spans all its directions on
  any fixed finite endpoint set.
status: proved
tier: 0
depends_on: [L9883, L9893, L9897]
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T16:52:31Z
---

# theory/models_computation/L9901_mixed_piece_finite_construction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9901_mixed_piece_finite_construction/_proof|_proof]]: Author proof with exact integer compatibility and explicit scope.

***

The [proof](_proof.md) gives the complete author argument and its
exact scope.

**Standing: author-recorded, tier 0.** No independent examination or Lean
warrant is claimed. The result does not prove the Collatz conjecture.

## Verification

The [[research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/_index|shared exact evidence]]
recomputes the actual integer inputs and every required certificate.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/main.py
```

The relevant components are `mixed`; `--part` selects one component.
The default and `--quick` both perform the full check. The verification
record is author-only: the mathematical reductions are in the proof,
and successful execution does not constitute independent review.

## Roadmap

[[theory/models_computation/L9904_two_energy_information_return/_index|L9904 separately excludes every recovery of (f,Q0,Q1)]].
The three-source certificate here alone has the narrower scope stated
above; its exact finite construction remains valid.

No mathematical gap is asserted in this scoped result. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/_index|construction with additional profile information and all-input payment]]
remain open.
