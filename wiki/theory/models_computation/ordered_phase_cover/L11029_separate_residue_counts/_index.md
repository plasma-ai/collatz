---
name: theory/models_computation/ordered_phase_cover/L11029_separate_residue_counts
desc: "Separate binary and ternary residue counts admit clusters larger than every fixed multiple of B to the one-sixteenth."
tags: []
sources: []
id: L11029
statement: |
  There are finite integer sets S_k in [0,B_k), B_k=6^(3k), of size 2^k such that for every M,n>=1 their residue counts modulo 2^M and 3^n are at most 2^ceil(M/3) and 2^ceil(n/3), respectively. Nevertheless |S_k|/B_k^(1/16) tends to infinity. Thus those separate count hypotheses do not imply a uniform O(B^(1/16)) joint integer-window bound. No native-unit or cyclic-source realization is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:04:39Z
updated: 2026-10-29T13:17:22Z
---

# theory/models_computation/ordered_phase_cover/L11029_separate_residue_counts

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11029_separate_residue_counts/_proof|_proof]]: A base-216 digit set with small separate residue counts and too many joint integer points.

***

There are finite integer sets S_k in [0,B_k), B_k=6^(3k), of size 2^k such that for every M,n>=1 their residue counts modulo 2^M and 3^n are at most 2^ceil(M/3) and 2^ceil(n/3), respectively. Nevertheless |S_k|/B_k^(1/16) tends to infinity. Thus those separate count hypotheses do not imply a uniform O(B^(1/16)) joint integer-window bound. No native-unit or cyclic-source realization is asserted.

**Verification record.** Author-recorded proof and exact finite checks, tier 0. No independent examination or kernel proof is claimed. The [proof](_proof.md) states the hypotheses and limitations.

The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] reconstructs the declared finite tests and required exact inputs. Run:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/joint_certificates.py
```

Its quick mode omits the stated larger domains and does not warrant them.

## Roadmap

The stated proposition is closed at author standing. The [[research/models_computation/ordered_phase_cover/joint_majorants|native joint-count account]] and [[research/models_computation/ordered_phase_cover/sketch|complete exclusion sketch]] keep the uniform native estimate and all-source ordinary consumers open.
