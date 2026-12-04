---
name: theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant
desc: "A positive joint CRT kernel and an exact dyadic shell upper certificate for the native common-class join."
tags: []
sources: []
id: L11027
statement: |
  For the native common-rank and common-level residue cubes of L11020 at the first moduli above B, with nonempty phase window [h_lo,B] of width W>0, define E and the dyadic shell sum U as in the proof. Then |J(r,A)|<=E<=U, and every primitive ordinary band source has r<=E. In particular U<r excludes that cell. No uniform bound on E or U is asserted.
status: proved
tier: 0
depends_on: ["L11020"]
created: 2026-10-29T13:04:39Z
updated: 2026-10-29T13:17:22Z
---

# theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_proof|_proof]]: Positive majorization of the correlated native join and exact shell-count certificates.

***

For the native common-rank and common-level residue cubes of L11020 at the first moduli above B, with nonempty phase window [h_lo,B] of width W>0, define E and the dyadic shell sum U as in the proof. Then |J(r,A)|<=E<=U, and every primitive ordinary band source has r<=E. In particular U<r excludes that cell. No uniform bound on E or U is asserted.

**Verification record.** Author-recorded proof and exact finite checks, tier 0. No independent examination or kernel proof is claimed. The [proof](_proof.md) states the hypotheses and limitations.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]] supplies the native cubes, one common rank and level, and the ordinary-source inclusion.

The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] reconstructs the declared finite tests and required exact inputs. Run:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/joint_certificates.py
```

Its quick mode omits the stated larger domains and does not warrant them.

## Roadmap

The stated proposition is closed at author standing. The [[research/models_computation/ordered_phase_cover/joint_majorants|native joint-count account]] and [[research/models_computation/ordered_phase_cover/sketch|complete exclusion sketch]] keep the uniform native estimate and all-source ordinary consumers open.
