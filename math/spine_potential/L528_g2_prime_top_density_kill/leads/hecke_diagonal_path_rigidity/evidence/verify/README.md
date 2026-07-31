---
name: spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/verify/README
title: Independent verification record
desc: |
  Frozen-pin candidate verdict, counterexamples, and preserved disjoint Wave 5 verifier.
tags: []
sources: []
created: 2026-07-31T12:00:00Z
updated: 2026-07-31T12:00:00Z
---

# Independent verification record

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/verify/_index|..]]

## Wave 5 / DICHOTOMY frozen verdict

Frozen commit: `078a0492eb6911dc3263b4f392ff34aa1f0e526e`.
Candidate verdict: **refuted-as-stated**. The verifier found four independent
scope/fidelity defects: the unrestricted same-left-coset converse fails when
`3∈S`; the asserted G1-D refutation was vacuous without an inhabited
antecedent; L683 gave no uniform `A(n)` control for a strict `O(log n)` bound;
and the thick-phase sentinel survived an absurd displayed-prediction mutation.

The preserved harness targets the frozen bytes, not repaired author bytes:

```sh
python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/verify/wave5_lot_d_disjoint.py \
  --artifact-root "$ARTIFACT_ROOT" --output /tmp/wave5_lot_d.json
```

This is a candidate verifier record only. Later repairs do not inherit the
verifier's standing and require a new independent audit.
