---
name: theory/models_computation/L9898_separable_energy_hinge_obstruction
desc: "Two exact native balances exclude every separable energy threshold and its fixed centroid enlargement, with an explicit lookup cutoff."
tags: []
sources: []
id: L9898
statement: |
  Let P_h=N^1_(h,0)-N^1_(h,1), Q_p=sum_(h>=2) h^p P_h^2 for p=0,1,
  and H be binary length. No raw S consisting of nonnegative finite real
  combinations of H, q-guarded H^(p+2), and q-guarded hinges
  [sigma*(Q_p-t H^(p+2))]_+ for arbitrary real t and sigma=+-1, plus an
  arbitrary local correction supported on H<=64, can have its halted odd-run
  lift strictly decrease on all unit edges. A second exact certificate gives
  the same exclusion after adding q-guarded [2Q1-HQ0]_+ terms. The first and
  second certificates have 18 and 17 positive literal sources respectively.
  The q=41 direction (4,-3,-1) and q=123 direction (-5,6,1) in
  [v0 HQ0+v1 Q1+v2 H^3]_+ each have positive weighted drop against BOTH
  certificates, so neither certificate excludes the general mixed family.
status: proved
tier: 0
depends_on: [L9883, L9893]
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T17:00:15Z
---

# theory/models_computation/L9898_separable_energy_hinge_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9898_separable_energy_hinge_obstruction/_proof|_proof]]: Author proof with exact integer compatibility and explicit scope.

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

The relevant components are `hinges`; `--part` selects one component.
The default and `--quick` both perform the full check. The verification
record is author-only: the mathematical reductions are in the proof,
and successful execution does not constitute independent review.

## Roadmap

[[theory/models_computation/L9904_two_energy_information_return/_index|L9904 separately excludes every recovery of (f,Q0,Q1)]].
The scope qualification in this statement concerns only its two retained
balances, not the existence of a global rank.

No mathematical gap is asserted in this scoped result. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/_index|construction with additional profile information and all-input payment]]
remain open.
