---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/README
title: M21-X independent verification harness
desc: Rerun instructions and leg inventory for the pool-4 lot-6 harness preserved for the M21-X mixed-rung door.
tags: []
sources: []
created: 2026-07-30T18:41:10Z
updated: 2026-09-05T00:54:50Z
---

# M21-X independent verification harness

All verifier-owned legs use Python's standard library and exact integer or
rational arithmetic.  Legs 1--4 do not import or execute the dossier's code.
In particular, the finite reproduction never uses the dossier's lifted
\((r,V,B)\) coordinates or its T/H frames.

From the repository root, run the complete battery with an explicit
tree-under-test:

```sh
timeout 900s env PYTHONDONTWRITEBYTECODE=1 python3 \
  collatz/research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/run_all.py \
  --repo-root .
```

The runner executes every real leg and then a planted control.  A real leg
must print `REAL LEG PASS` and exit 0.  A control must print
`CONTROL FLIPPED` and exit nonzero.

The individual commands are:

```sh
H=collatz/research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope

python3 "$H/leg1_direct_necklace.py"
python3 "$H/leg1_direct_necklace.py" --control-admit-invalid

python3 "$H/leg2_coalescence.py"
python3 "$H/leg2_coalescence.py" --control-bad-exponent

python3 "$H/leg3_wrap_transport.py"
python3 "$H/leg3_wrap_transport.py" --control-bad-sign

python3 "$H/leg4_frame_arithmetic.py"
python3 "$H/leg4_frame_arithmetic.py" --control-bad-constant

python3 "$H/leg5_author_battery.py" --repo-root .
python3 "$H/leg5_author_battery.py" --repo-root . --control-expected-count

python3 "$H/leg6_per_site_gate_attack.py" --repo-root .
python3 "$H/leg6_per_site_gate_attack.py" --repo-root . --control-repaired-gate
```

The first command in each pair must exit 0.  The second is intentionally
negative and must exit nonzero after printing `CONTROL FLIPPED`.

- `leg1_direct_necklace.py` scans every cyclic seam pair through \(j=13\).
  It constructs the perturbed local letters directly, advances exact
  numerators of successive rotations by concatenation, and tests exact
  divisibility.  Its control admits letter-zero words and must recover the
  \((j,N,r)=(3,N,3)\) hit.
- `leg2_coalescence.py` derives the two carry changes separately before
  comparing them with (M+) and (M-).  Its control shifts the claimed
  coalesced exponent.
- `leg3_wrap_transport.py` recomputes both concatenations for every split of
  \(s_j\), \(3\le j\le8\), and checks the transport identity as an exact
  integer equality.  Its control reverses the right-hand-side sign.
- `leg4_frame_arithmetic.py` checks the frame constants and implications in
  exact rationals, with exact power comparisons for the finite theta
  brackets.  Its control corrupts \(191/60\).
- `leg5_author_battery.py` extracts the pinned author files with `git
  archive`, executes all four advertised programs, and grades the printed
  counts.  Its control changes the expected census total.
- `leg6_per_site_gate_attack.py` mutates only the archived per-site checker
  so that level \(j=7\) has real analytic size failures.  The attack is
  confirmed precisely when the checker nevertheless exits 0.  Its control
  appends a conditional gate for the exact advertised totals, which must
  defeat the attack.
