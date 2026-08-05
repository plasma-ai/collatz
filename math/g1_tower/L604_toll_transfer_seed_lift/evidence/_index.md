---
name: g1_tower/L604_toll_transfer_seed_lift/evidence
desc: |
  Two exact-integer legs: four explicit schedule words (ATS0/ATS2
  with 16 runs from d_0 = 24, a rent-style schedule w_R, a rebuilt
  tower prefix w*) with the hit recurrence, least-toll-residue
  identity, whole-prefix seed lift, and floor checked on every
  complete run pair; and a raw-orbit audit of every odd seed <= 2001
  (28-step prefixes, brute residues) — the cylinder identity at every
  step, the lift dichotomy on all four of its faces, and the
  generalized boundary-word form K0(v) on two-hop windows. Three
  mutation controls must exit nonzero.
tags: []
sources: []
created: 2026-07-31T23:20:00Z
updated: 2026-08-04T23:34:06Z
---

# g1_tower/L604_toll_transfer_seed_lift/evidence

[[g1_tower/L604_toll_transfer_seed_lift/_index|..]]

[[g1_tower/L604_toll_transfer_seed_lift/evidence/main.py|main.py]]: The entry point: the schedule leg (hit recurrence, residue identity,
binary-block repeat equivalence, exact whole-prefix seed lift, floor
on every complete run pair of four explicit words) and the raw-orbit
leg (real shortcut-T orbits of every odd seed <= 2001, brute
small-modulus residues, cylinder identity at every step, lift
dichotomy on all four faces, generalized K0(v) form on two-hop
windows), then the JSON report under output/. Exit 0 = green.

[[g1_tower/L604_toll_transfer_seed_lift/evidence/verify/_index|verify/]]: The independent verify steward's instruments, adopted unchanged as
keeper legs beside the card's verification_record: the exact
independent reproduction of the seed-lift law, lift dichotomy,
adjacent-gap lemma, and generalized odd-K_0(v) form (green on the
live tree, named red control), and the pinned-defect gating
reproducer for the three ungated computed results.

***

Run `python3 main.py` from this directory (exact Python integers
only, no floating point; about a minute). The run writes its JSON
report under `output/` and closes with the leg counts on its PASS
line; any failed identity aborts the run nonzero.

The mutation contract: each of

```sh
python3 main.py --mutation drop_sign_site
python3 main.py --mutation inverse_direction
python3 main.py --mutation modulus_plus_one
```

corrupts one load-bearing piece of the claimed residue law — deleting
the map's `+1` (the sign-site: the even-step carry `2^g − 1`
disappears), replacing `3^{-d}` by `3^d`, and demanding one excess
modulus bit — and must make the run exit nonzero, each writing its
firing record under `output/`. The finite runs are evidence for the
law's identities, never the law.
