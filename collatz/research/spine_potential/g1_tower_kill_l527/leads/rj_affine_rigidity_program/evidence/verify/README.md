---
name: research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence/verify/README
title: Later-cycle independent verification record
desc: |
  Candidate verdict on the frozen WSTAR package, surviving mathematical core,
  two-surface boundary, and preserved exact reruns.
tags: []
sources: []
created: 2026-08-01T02:30:00Z
updated: 2026-09-05T00:54:50Z
---

# Later-cycle independent verification record

[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence/verify/_index|..]]

At frozen commit `27137c35e2cb7dfd60c4ffee7f9b9add303ec276`, the candidate
package verdict is **refutation-failed**. The non-author grading record concurs
with that frozen-surface verdict. This is a tier-0 candidate record and makes no
promotion.

## Surface 1: frozen package

WSTAR at the frozen pin received the candidate verdict **refutation-failed**. The
verdict is on those authenticated bytes, not on later author repairs.

## Surface 2: mathematical core at the same pin

The complete frozen package was refutation-failed; the integer-restricted successor remained explicitly open. This core reading does not upgrade the whole package and does not
attach to later author repairs.

The preserved exact leg is `verify_wstar.py`, copied into this in-tree keeper
from the verifier report commit `61bdc604`. Representative reruns from the
repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence/verify/verify_wstar.py --passes 6 --cylinder-depth 9
! PYTHONDONTWRITEBYTECODE=1 python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/evidence/verify/verify_wstar.py --passes 6 --cylinder-depth 9 --mutate-short-guard
```

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check:
`wave7_verify_wstar.py` as `verify_wstar.py`. This is path maintenance only,
recorded in Git; no check, datum or verdict was edited.
