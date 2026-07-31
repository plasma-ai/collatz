---
name: spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/evidence/verify/README
title: Independent verification record
desc: |
  Frozen-pin candidate verdicts, surviving fragments, exact reruns, and
  mutation inputs for the preserved disjoint verification legs.
tags: []
sources: []
created: 2026-07-31T07:15:00Z
updated: 2026-07-31T07:15:00Z
---

# Independent verification record

[[spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/evidence/verify/_index|..]]

Frozen commit:
`db7d3fb5d358295e5e49e1f8e8e678aa54331423`.  The verifier extracted every
target from that commit and did not read a working-tree target.  The preserved
legs use exact integer or `fractions.Fraction` arithmetic and do not import an
author module.

## Lot C / FLOOR2 verdict (verbatim)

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
python3 math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/evidence/verify/lot_c_disjoint.py
! python3 math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/evidence/verify/lot_c_disjoint.py --mutate-omit-negative-sheet
```

Each positive command must exit zero with its `LOT_*_DISJOINT_PASS` sentinel.
Each mutation command must exit nonzero at the named check.  These are
candidate verifier verdicts only.
