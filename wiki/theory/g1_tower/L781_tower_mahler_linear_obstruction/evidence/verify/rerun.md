---
name: theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/rerun
desc: "Portable standard-library L781 keeper and corrupted-seed control."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/rerun

Use Python 3.11 or later and only the standard library. From the repository
root, run:

```sh
python3 -I -S wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/independent.py
python3 -I -S -O wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/independent.py
```

Both commands must exit zero and report 5,388 predicate evaluations,
including all 18 internal negative controls. The program reconstructs its
objects afresh. The exact input is the retained witness in
`../assets/verification_2026_10_20/assets/review/assets/subject/evidence/assets/witnesses.json`.

For the separate corrupted-input control, choose a writable temporary
destination and pass it explicitly:

```sh
python3 -I -S wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/make_bad_seed.py \
  wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/assets/verification_2026_10_20/assets/review/assets/subject/evidence/assets/witnesses.json \
  tmp/l781_bad_seed.json
python3 -I -S -O wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/independent.py --witness tmp/l781_bad_seed.json
```

The mutation script changes only bit 17 of `seed_hex` and refuses to replace
its source. The final command must exit 1 with `FAIL: retained full seed`;
exit zero is a failed negative control. The temporary path is an example
output destination, not a required input or a retained mathematical asset.

The default keeper uses less than 1 GiB and normally finishes in a few
minutes. The optional producer comparison is described in the retained
README, but is not required for the independent reconstruction. Its
historical repository-runtime execution is separately bounded there.
The universal theorem relies on the retained proof and adversarial
derivations, not these finite diagnostics.
