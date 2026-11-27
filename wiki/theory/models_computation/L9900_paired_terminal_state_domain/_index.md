---
name: theory/models_computation/L9900_paired_terminal_state_domain
desc: "Exact ternary long division gives the complete finite relation of source and target terminal states for native unit edges."
tags: []
sources: []
id: L9900
statement: |
  For the retained 20916-state ternary machine, the complete relation
  (q(n),q(T(n))) on ordinary positive ternary units n>1 has 213810 distinct
  pairs for even n and 182305 for odd n. A finite long-division construction
  closes at 717067 reachable states, with an actual canonical integer witness
  for each state and accepted pair. The relation is exact for q pairs only;
  it does not permit independent choices of heights, valuations or energies.
status: proved
tier: 0
depends_on: [L9883]
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T16:52:31Z
---

# theory/models_computation/L9900_paired_terminal_state_domain

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9900_paired_terminal_state_domain/_proof|_proof]]: Author proof with exact integer compatibility and explicit scope.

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

The relevant components are `paired`; `--part` selects one component.
The default and `--quick` both perform the full check. The verification
record is author-only: the mathematical reductions are in the proof,
and successful execution does not constitute independent review.

## Roadmap

No mathematical gap is asserted in this scoped result. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/_index|construction with additional profile information and all-input payment]]
remain open.
