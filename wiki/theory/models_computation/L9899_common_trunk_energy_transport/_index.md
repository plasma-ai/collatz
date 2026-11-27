---
name: theory/models_computation/L9899_common_trunk_energy_transport
desc: "Every even exit has a literal shared-truncation formula; long odd runs reset the target state, while source energy alone does not determine deletion flux."
tags: []
sources: []
id: L9899
statement: |
  For every even n>2, write n=2^(k+1)u-2 with k=v2(n+2)-1 and u odd.
  Then e=E(n/2)=3^k u-1. With P_h the signed width-one profile, C_h=P_h(u-1),
  D_h=P_h(n)-C_h, and I_h=sum_(j=1..k) sigma_h(3^j u-1), where sigma is the
  signed binary word and P(0)=0, one has P(n)=C+D and P(e)=C+I. Hence
  Q_p(n)-Q_p(e)=sum_(h>=2) h^p(2C_h(D_h-I_h)+D_h^2-I_h^2), p=0,1.
  The target state is delta(q(u-1),2^k), interpreting q(0) as the initial
  state; it equals 41 for k>=8 in the retained machine. The datum
  (q,H,b0,b1,b10,Q0,Q1) does not determine (Q0(n/2),Q1(n/2)), as witnessed
  by 5684 and 6452. No payment inequality follows from these identities alone.
status: proved
tier: 0
depends_on: [L9883, L9893]
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T17:00:15Z
---

# theory/models_computation/L9899_common_trunk_energy_transport

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9899_common_trunk_energy_transport/_proof|_proof]]: Author proof with exact integer compatibility and explicit scope.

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

The relevant components are `transport`, `mixed`; `--part` selects one component.
The default and `--quick` both perform the full check. The verification
record is author-only: the mathematical reductions are in the proof,
and successful execution does not constitute independent review.

## Roadmap

No mathematical gap is asserted in this scoped result. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/_index|construction with additional profile information and all-input payment]]
remain open.
