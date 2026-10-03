---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/README
title: Independent verification record
desc: |
  Frozen-pin candidate verdicts of 2026-07-31T08:49:46Z and
  2026-07-31T20:32:28Z, counterexamples, and the preserved
  disjoint verifiers.
tags: []
sources: []
created: 2026-07-31T12:00:00Z
updated: 2026-09-05T00:54:50Z
---

# Independent verification record

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/_index|..]]

***

## DICHOTOMY frozen verdict of 2026-07-31T08:49:46Z

Frozen subject: the tree as it stood on 2026-07-31T08:49:46Z.
Candidate verdict: **refuted-as-stated**. The verifier found four independent
scope/fidelity defects: the unrestricted same-left-coset converse fails when
`3∈S`; the asserted G1-D refutation was vacuous without an inhabited
antecedent; L683 gave no uniform `A(n)` control for a strict `O(log n)` bound;
and the thick-phase sentinel survived an absurd displayed-prediction mutation.

The preserved harness targets the frozen bytes, not repaired author bytes.
`$ARTIFACT_ROOT` is a directory holding the `math/` tree as it stood on
2026-07-31T08:49:46Z (the layout the leg reads); from the repository root:

```sh
ARTIFACT_ROOT="$(mktemp -d)"
git archive <the tree as it stood on 2026-07-31T08:49:46Z> math | tar -x -C "$ARTIFACT_ROOT"
```

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/dichotomy_frozen_disjoint.py \
  --artifact-root "$ARTIFACT_ROOT" --output /tmp/dichotomy_frozen.json
```

This is a candidate verifier record only. Later repairs do not inherit the
verifier's standing and require a new independent audit.

## DICHOTOMY frozen verdict of 2026-07-31T20:32:28Z (report of 2026-08-01)

Frozen subject: the tree as it stood on 2026-07-31T20:32:28Z. Candidate package
verdict: **refuted-as-stated**. The non-author grading record concurs with this
frozen-surface verdict. The principal Theorems A–C, live-L683 Corollary D,
pointwise thick phase, and corrected-module consequences were refutation-failed.
The repaired bytes inherit neither candidate verdict and make no tier claim.

The preserved structurally disjoint verifier was copied into the in-tree
keeper as `verify_dichotomy.py` from verifier report of 2026-08-01:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/verify_dichotomy.py --steps 24
! PYTHONDONTWRITEBYTECODE=1 python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/verify_dichotomy.py --steps 24 --pretend-r6-is-contentful
```

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check;
their printed sentinels and docstrings name the subject rather than the batch
label they were frozen with, and no check, datum or verdict was edited.
