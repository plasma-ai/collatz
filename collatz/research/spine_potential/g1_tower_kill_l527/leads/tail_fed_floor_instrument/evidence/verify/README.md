---
name: research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/evidence/verify/README
title: Independent verification record
desc: |
  Frozen-pin candidate verdicts, surviving fragments, exact reruns, and
  mutation inputs for the preserved disjoint verification legs.
tags: []
sources: []
created: 2026-07-31T07:15:00Z
updated: 2026-09-05T00:54:50Z
---

# Independent verification record

[[research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/evidence/verify/_index|..]]

Frozen commit:
`db7d3fb5d358295e5e49e1f8e8e678aa54331423`.  The verifier extracted every
target from that commit and did not read a working-tree target.  The preserved
legs use exact integer or `fractions.Fraction` arithmetic and do not import an
author module.

## FLOOR2 verdict (verbatim, the pooled report's Lot C)

- Classical/Archimedean interface, conditional Abel–Dini bound, critical pair,
  washout and two censuses, conditional F-TIF, repaired VII/VII′ scopes, and
  sparse Liouville witness: **refutation-failed** as mathematical fragments.
- Unqualified under-ten-seconds / under-one-minute reproducibility sentences:
  **refuted-as-stated**.
- Candidate verdict on FLOOR2 as one filed package:
  **refuted-as-stated**. No tier action is asserted.

The frozen-byte author run printed the advertised coverage
but `/usr/bin/time -p` reported `real 171.56`, refuting both unqualified
runtime notes. The disjoint verifier reproduced the two closed sheet counts,
the sparse witness checks, and the natural-partial invariants.

Run from the repository root:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/evidence/verify/lot_c_disjoint.py
! python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/evidence/verify/lot_c_disjoint.py --mutate-omit-negative-sheet
```

Each positive command must exit zero with its `LOT_*_DISJOINT_PASS` sentinel.
Each mutation command must exit nonzero at the named check.  These are
candidate verifier verdicts only.

## KAPPA frozen verdict at pin 078a0492

Frozen commit: `078a0492eb6911dc3263b4f392ff34aa1f0e526e`.
Candidate verdict: **refuted-as-stated**. The plateau and cross-place
mathematics survived, but three verdict predicates used binary floats and N5b
was decorative: mutating its asserted delta set from `{1,2}` to `{7,8}` still
returned success. Separately, the page proved only the conditional `B=n =>`
unbounded-carry statement and exhibited no critical-band `B=n` object.

The preserved verifier targets the frozen bytes, not the later repairs:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/evidence/verify/wave5_lot_a_disjoint.py \
  --artifact-root "$ARTIFACT_ROOT" --output /tmp/wave5_lot_a.json
```

This candidate frozen-pin verdict makes no tier promotion; repaired author
bytes do not inherit its standing.

## KAPPA frozen verdict at pin 27137c35

Frozen commit: `27137c35e2cb7dfd60c4ffee7f9b9add303ec276`. Candidate package
verdict: **refuted-as-stated**. The non-author grading record concurs with this
frozen-surface verdict. The (I)–(V), (VII), sparse/periodization, (VIII), and
scoped compression core was refutation-failed; (VI) remained explicitly
L601-conditional. The repaired bytes inherit neither candidate verdict and make
no tier claim.

The preserved structurally disjoint verifier was copied into the in-tree
keeper as `wave7_verify_kappa.py` from verifier report commit `61bdc604`:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/evidence/verify/wave7_verify_kappa.py --depth 12
! PYTHONDONTWRITEBYTECODE=1 python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/evidence/verify/wave7_verify_kappa.py --depth 12 --expect-page-sign
```
