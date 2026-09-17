---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/README
title: Independent verification record
desc: |
  Frozen-pin candidate verdicts at pins 078a0492 and 27137c35,
  counterexamples, and the preserved disjoint verifiers.
tags: []
sources: []
created: 2026-07-31T12:00:00Z
updated: 2026-09-05T00:54:50Z
---

# Independent verification record

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/_index|..]]

## DICHOTOMY frozen verdict at pin 078a0492

Frozen commit: `078a0492eb6911dc3263b4f392ff34aa1f0e526e`.
Candidate verdict: **refuted-as-stated**. The verifier found four independent
scope/fidelity defects: the unrestricted same-left-coset converse fails when
`3∈S`; the asserted G1-D refutation was vacuous without an inhabited
antecedent; L683 gave no uniform `A(n)` control for a strict `O(log n)` bound;
and the thick-phase sentinel survived an absurd displayed-prediction mutation.

The preserved harness targets the frozen bytes, not repaired author bytes:

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/wave5_lot_d_disjoint.py \
  --artifact-root "$ARTIFACT_ROOT" --output /tmp/wave5_lot_d.json
```

This is a candidate verifier record only. Later repairs do not inherit the
verifier's standing and require a new independent audit.

## DICHOTOMY frozen verdict at pin 27137c35 (report commit 61bdc604)

Frozen commit: `27137c35e2cb7dfd60c4ffee7f9b9add303ec276`. Candidate package
verdict: **refuted-as-stated**. The non-author grading record concurs with this
frozen-surface verdict. The principal Theorems A–C, live-L683 Corollary D,
pointwise thick phase, and corrected-module consequences were refutation-failed.
The repaired bytes inherit neither candidate verdict and make no tier claim.

The preserved structurally disjoint verifier was copied into the in-tree
keeper as `wave7_verify_dichotomy.py` from verifier report commit `61bdc604`:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/wave7_verify_dichotomy.py --steps 24
! PYTHONDONTWRITEBYTECODE=1 python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/wave7_verify_dichotomy.py --steps 24 --pretend-r6-is-contentful
```
