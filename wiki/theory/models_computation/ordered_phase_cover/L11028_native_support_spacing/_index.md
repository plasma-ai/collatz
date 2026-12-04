---
name: theory/models_computation/ordered_phase_cover/L11028_native_support_spacing
desc: "Exact pure-prime single-bit and full-support spacing inequalities for native CRT candidates."
tags: []
sources: []
id: L11028
statement: |
  Let a nonzero integer difference Delta obey the two native congruences modulo Q2=2^M and Q3=3^n. For one differing bit at each end, with absolute coefficients u=2^p/3^i and v=3^q/2^s, p<M,q<n and i,s>0, Q2*Q3<=d(d/u+1)(d/v+1), d=abs(Delta). For nonempty signed supports with strictly increasing native exponents, define g,I,T,R_U,R_V as in the proof. Then Q2*Q3<=(IT/g)d(d+R_U)(d+R_V). The factor IT/g is not uniformly bounded here, and no cluster-count conclusion is asserted.
status: proved
tier: 0
depends_on: ["L11020"]
created: 2026-10-29T13:04:39Z
updated: 2026-10-29T13:17:22Z
---

# theory/models_computation/ordered_phase_cover/L11028_native_support_spacing

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11028_native_support_spacing/_proof|_proof]]: Pure-prime separation, exact support denominators and the unresolved span loss.

***

Let a nonzero integer difference Delta obey the two native congruences modulo Q2=2^M and Q3=3^n. For one differing bit at each end, with absolute coefficients u=2^p/3^i and v=3^q/2^s, p<M,q<n and i,s>0, Q2*Q3<=d(d/u+1)(d/v+1), d=abs(Delta). For nonempty signed supports with strictly increasing native exponents, define g,I,T,R_U,R_V as in the proof. Then Q2*Q3<=(IT/g)d(d+R_U)(d+R_V). The factor IT/g is not uniformly bounded here, and no cluster-count conclusion is asserted.

**Verification record.** Author-recorded proof and exact finite checks, tier 0. No independent examination or kernel proof is claimed. The [proof](_proof.md) states the hypotheses and limitations.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]] identifies the pure-prime coefficients to which the elementary inequalities apply.

The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] reconstructs the declared finite tests and required exact inputs. Run:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/joint_certificates.py
```

Its quick mode omits the stated larger domains and does not warrant them.

## Roadmap

The stated proposition is closed at author standing. The [[research/models_computation/ordered_phase_cover/joint_majorants|native joint-count account]] and [[research/models_computation/ordered_phase_cover/sketch|complete exclusion sketch]] keep the uniform native estimate and all-source ordinary consumers open.
