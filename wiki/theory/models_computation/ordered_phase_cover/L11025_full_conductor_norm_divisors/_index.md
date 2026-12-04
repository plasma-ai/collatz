---
name: theory/models_computation/ordered_phase_cover/L11025_full_conductor_norm_divisors
desc: "Full-conductor band and rank-field norm divisors, with the exact cyclic-boundary valuation."
tags: []
sources: []
id: L11025
statement: |
  For a coprime positive 3x+1 word with D=2^A-3^r>1, the original gcd g=gcd(D,C_0) divides the odd part of the rank-field resultant R defined in the proof. With normalized rank levels m, jump polynomial K, H=max m and corrected boundary maximum L, its exact valuation is v_2(R)=deg(K)+r(H+1)-rL and its odd part is bounded by the displayed Parseval expression. For a common-J band word, g divides the nonzero integer Res(3X^(A-r)-2,F_J), which is coprime to 6. An ordinary source therefore requires D to divide the corresponding norm. No uniform strict size inequality is asserted.
status: proved
tier: 0
depends_on: ["L10996"]
created: 2026-10-29T13:04:39Z
updated: 2026-10-29T13:17:22Z
---

# theory/models_computation/ordered_phase_cover/L11025_full_conductor_norm_divisors

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11025_full_conductor_norm_divisors/_proof|_proof]]: Full-conductor norm identities, the cyclic boundary valuation, Parseval bounds and an exact three-interval size counterexample.

***

For a coprime positive 3x+1 word with D=2^A-3^r>1, the original gcd g=gcd(D,C_0) divides the odd part of the rank-field resultant R defined in the proof. With normalized rank levels m, jump polynomial K, H=max m and corrected boundary maximum L, its exact valuation is v_2(R)=deg(K)+r(H+1)-rL and its odd part is bounded by the displayed Parseval expression. For a common-J band word, g divides the nonzero integer Res(3X^(A-r)-2,F_J), which is coprime to 6. An ordinary source therefore requires D to divide the corresponding norm. No uniform strict size inequality is asserted.

**Verification record.** Author-recorded proof and exact finite checks, tier 0. No independent examination or kernel proof is claimed. The [proof](_proof.md) states the hypotheses and limitations.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] supplies the band representation and its full-conductor gcd identity.

The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] reconstructs the declared finite tests and required exact inputs. Run:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/joint_certificates.py
```

Its quick mode omits the stated larger domains and does not warrant them.

## Roadmap

The stated proposition is closed at author standing. The [[research/models_computation/ordered_phase_cover/joint_majorants|native joint-count account]] and [[research/models_computation/ordered_phase_cover/sketch|complete exclusion sketch]] keep the uniform native estimate and all-source ordinary consumers open.
