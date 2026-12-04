---
name: theory/models_computation/ordered_phase_cover/L11026_affine_return_monodromy
desc: "Exact native returns preserve the conductor and cannot intertwine affinely with fewer ordinary odd steps."
tags: []
sources: []
id: L11026
statement: |
  Partition a complete cyclic 3x+1 exponent word of length r and sum A into k nonempty consecutive return arcs. Their composed affine equation has the original multiplier 3^r/2^A, conductor D=2^A-3^r and cyclic numerator at the selected cut. If invertible affine changes at the selected phases intertwine all return maps with k ordinary maps z -> (3z+1)/2^b, then k=r and sum b=A. Thus selecting fewer phases cannot give such an affinely conjugate smaller ordinary cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:04:39Z
updated: 2026-10-29T13:17:22Z
---

# theory/models_computation/ordered_phase_cover/L11026_affine_return_monodromy

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11026_affine_return_monodromy/_proof|_proof]]: Full-word return composition and the invariant slope product obstructing affine descent in odd period.

***

Partition a complete cyclic 3x+1 exponent word of length r and sum A into k nonempty consecutive return arcs. Their composed affine equation has the original multiplier 3^r/2^A, conductor D=2^A-3^r and cyclic numerator at the selected cut. If invertible affine changes at the selected phases intertwine all return maps with k ordinary maps z -> (3z+1)/2^b, then k=r and sum b=A. Thus selecting fewer phases cannot give such an affinely conjugate smaller ordinary cycle.

**Verification record.** Author-recorded proof and exact finite checks, tier 0. No independent examination or kernel proof is claimed. The [proof](_proof.md) states the hypotheses and limitations.

The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] reconstructs the declared finite tests and required exact inputs. Run:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/joint_certificates.py
```

Its quick mode omits the stated larger domains and does not warrant them.

## Roadmap

The stated proposition is closed at author standing. The [[research/models_computation/ordered_phase_cover/joint_majorants|native joint-count account]] and [[research/models_computation/ordered_phase_cover/sketch|complete exclusion sketch]] keep the uniform native estimate and all-source ordinary consumers open.
