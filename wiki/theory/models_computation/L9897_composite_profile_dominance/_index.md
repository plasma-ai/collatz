---
name: theory/models_computation/L9897_composite_profile_dominance
desc: "Literal composite paths exclude specified height-monotone profile ranks; arbitrary finite height exceptions remain outside a uniform exclusion."
tags: []
sources: []
id: L9897
statement: |
  For each retained row in the proof's witness table, the literal positive
  unit endpoints have matched local data and increasing height, complete-window
  counts and the listed PSD energies; the strong row also has symmetric-hull
  certificates for all signed peak filters at the stated widths and powers.
  Therefore no function nondecreasing in those certified profile coordinates
  and height, with arbitrary dependence on the SAME matched local datum, can
  strictly decrease on all unit edges. This also excludes fixed finite
  lexicographic tuples of such functions. A finite exceptional correction is
  covered only when it vanishes at both endpoints. No uniform exclusion for
  arbitrarily placed finite height exceptions, widths or bands is asserted.
status: proved
tier: 0
depends_on: [L9883, L9893]
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T17:00:15Z
---

# theory/models_computation/L9897_composite_profile_dominance

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9897_composite_profile_dominance/_proof|_proof]]: Author proof with exact integer compatibility and explicit scope.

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

The relevant components are `dominance`, `hinges`, `mixed`; `--part` selects one component.
The default and `--quick` both perform the full check. The verification
record is author-only: the mathematical reductions are in the proof,
and successful execution does not constitute independent review.

## Roadmap

No mathematical gap is asserted in this scoped result. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/_index|construction with additional profile information and all-input payment]]
remain open.
