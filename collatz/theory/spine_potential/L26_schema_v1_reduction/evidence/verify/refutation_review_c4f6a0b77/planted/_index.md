---
name: theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/planted
desc: |
  The seven planted controls of the L26 review (report attack A15), each
  a one-line edit of the frozen evidence/main.py at c4f6a0b77 filed as a
  unified diff: the (B2) offset exponent off by one, the (B1) boundary
  moved, the +1 dropped from the stall-guard leg and from the checker's
  N** guard, floor for ceil in N_c, the (C3) endpoint check removed, and
  the coefficient sign flipped; five exit 1, the boundary mutation hangs,
  and the checker-guard mutation passes, the witness for Finding 3.
tags: []
sources: []
created: 2026-09-18T13:40:00Z
updated: 2026-09-18T13:40:00Z
---

# theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/planted

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/_index|..]]

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/planted/checker_guard_no_plus1.patch|checker_guard_no_plus1.patch]]: ...

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/planted/coeff_sign.patch|coeff_sign.patch]]: ...

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/planted/drop_c3_end.patch|drop_c3_end.patch]]: ...

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/planted/floor_threshold.patch|floor_threshold.patch]]: ...

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/planted/leg_guard_no_plus1.patch|leg_guard_no_plus1.patch]]: ...

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/planted/rho_offbyone.patch|rho_offbyone.patch]]: ...

[[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/planted/window_boundary.patch|window_boundary.patch]]: ...

***

The seven planted controls are the reviewer's (report attack A15 and
Finding 3; grade section 3, "Reviewer legs rerun"): one-line `sed` edits of
the author evidence `evidence/main.py` as frozen at `c4f6a0b77`, generated
by `planted_controls.sh` in the parent folder and run without arguments,
which is the harness's full mode. Each `.patch` is the unified diff of the
reviewer's mutated copy against the frozen file, so that the control is
reconstructed rather than stored as a second copy of the harness; the
reviewer retained no run logs, and the failing legs and exit codes are
recorded in the report and the grade. The frozen `evidence/main.py` is
unchanged at this filing (`git diff c4f6a0b77 -- <path>` empty), so a
patch applies to the current file as well. The harness imports only the
standard library, so no `PYTHONPATH` is needed. To reconstruct and run one
control, from a scratch directory with the repository root as `$ROOT`:

```sh
git -C "$ROOT" show c4f6a0b77:collatz/theory/spine_potential/L26_schema_v1_reduction/evidence/main.py > main.py
patch main.py < "$ROOT"/collatz/theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/planted/coeff_sign.patch
timeout 20 python3 main.py
```

The timeout matters for `window_boundary`, which hangs by design of the
defect it plants. Running `sh planted_controls.sh` from the parent folder
regenerates all seven copies from the frozen file into a scratch folder and
runs them in order, but stops at the hanging second mutation unless each
run is wrapped in a timeout; the lines above are the complete rerun. The
edit and the outcome of each control, with `main.py` line numbers at
`c4f6a0b77`:

- `rho_offbyone`: in `affine_data` (line 87) the (B2) offset term uses
  2^{s_i} in place of 2^{s_{i-1}}; the B2 leg fails at once
  (`B2 FAIL ab=(3, 1) n=1 L=1`) and the harness then crashes with a
  `KeyError` in the threshold grid before printing its verdict line, so the
  exit 1 comes from the crash (the grade's precision note); exit 1.
- `window_boundary`: in `class_window` (line 74) the determination test
  `v >= d` becomes `v > d`, so the window loop never stops once the
  remaining depth reaches 0; the run hangs (exit 124 under `timeout 20`;
  the reviewer recorded exit 143 under kill). Finding 5 notes that
  `class_window` has no depth guard beyond that test.
- `leg_guard_no_plus1`: in `check_stall_guard` (line 327) the leg's local
  guard drops the +1; the leg fails at both spreads, at
  n = floor(gmax/gmin) (`stall guard FAIL: Phi(1000000) <= gmax at spread
  1000000` and `stall guard FAIL: Phi(142857142) <= gmax at spread
  1000000000/7`); exit 1. The script's expectation line anticipated a
  failure only when gmax/gmin is integral; the mutated guard is
  floor(gmax/gmin) itself, whose Phi never exceeds gmax, so the observed
  outcome is a failure at both spreads, the second not integral.
- `checker_guard_no_plus1`: in `check_certificate` (line 174) the checker's
  own N** stall guard drops the +1; the whole harness passes
  (`L26 evidence: PASS`), exit 0. This is the exact witness for Finding 3:
  no leg exercises the accepted-certificate path where N** is assembled,
  and by Finding 1 that path is unreachable for any certificate on any of
  the three maps.
- `floor_threshold`: in `check_class` (line 129) N_c takes the floor in
  place of the ceiling; the exactness leg fails
  (`exactness FAIL: violated at n=1 >= N_c=1` for the class (1 mod 64,
  L = 1)); exit 1.
- `drop_c3_end`: in `check_class` (line 118) the (C3) endpoint legibility
  test is disabled; the exactness leg fails at n = 81 for the class
  (17 mod 64, L = 2), whose endpoint residue is shallower than the gauge
  depth; exit 1. The script's expectation line anticipated a coverage gap
  here; the report records the observed outcome, caught.
- `coeff_sign`: in `check_class` (line 125) the leading coefficient's sign
  is flipped; the exactness leg fails (`exactness FAIL: violated at n=1 >=
  N_c=1` for the class (1 mod 64, L = 1)), and the checker leg's rejection
  of the all-ones class fails with it; exit 1.

At this filing each control was reconstructed by the lines above from the
frozen file, compared byte for byte with the reviewer's copy (identical in
all seven), and run once with Python 3.13 under a 20-second timeout with
the outcome listed; `planted_controls.sh` in its filed form, with each run
wrapped in the same timeout, regenerated the same seven copies byte for
byte. The diffs were produced at filing from the reviewer's copies against
`git show c4f6a0b77:<path>`, each a one-line change.
