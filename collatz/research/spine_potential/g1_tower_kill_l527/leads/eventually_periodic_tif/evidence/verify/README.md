---
name: research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence/verify/README
title: Independent verification record
desc: |
  Candidate refutation-failed verdict, surviving-fragment inventory, exact rerun,
  and exhibited failing inputs for the frozen package.
tags: []
sources: []
created: 2026-07-31T06:06:58Z
updated: 2026-09-05T00:54:50Z
---

# Independent verification record

**Candidate verdict: refutation-failed.**  The verifier worked from a frozen commit,
used a structurally disjoint exact-arithmetic leg, and exhibited inputs that
make the leg fail.  This page records that result at tier 0; it makes no tier
promotion.

The independent affine-composition route retained all three theorem parts,
the eventual-periodic TIF* theorem, the aperiodicity consequence, the
`-19/11` witness, and the conditional structured-numerator consequence with
the Periodicity Conjecture still explicit.  No batch-internal premise was
used.

Negative control:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence/verify/pertif_disjoint.py --expect-period 5
```

Run from the repository root:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence/verify/pertif_disjoint.py
```

Exit 0 with `RESULT PASS` is the positive control.  The negative-control
commands above must exit nonzero at the named check.  The optional first
positional argument is an output directory; it defaults to `output/` beside
the verifier.

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check:
`lot_b_disjoint.py` as `pertif_disjoint.py`. This is path maintenance only,
recorded in Git; no check, datum or verdict was edited.
