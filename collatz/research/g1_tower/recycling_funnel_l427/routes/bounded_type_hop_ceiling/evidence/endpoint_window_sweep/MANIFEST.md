---
name: research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/evidence/endpoint_window_sweep/MANIFEST
title: '20.3 / src01 -- endpoint-bank window ceiling: boundary falsifier sweep'
desc: |
  The sweep pack's manifest: what each artifact is, the declared box,
  the check inventory, and the SHA-256 pins of the driver and results.
tags: []
sources: []
created: 2026-07-30T13:37:07Z
updated: 2026-07-30T13:37:07Z
---

# 20.3 / src01 -- endpoint-bank window ceiling: boundary falsifier sweep

Survey seat 01 artifacts (G1 scout, iteration 20.3). Scratch only; never
committed; TIER-0 LEAD MATERIAL. The report of record is
`../01_endpoint_census_boundary.md`.

## Contents

| file | what it is |
|---|---|
| `sweep.py` | the single-file falsifier harness (exact integer/`Fraction` arithmetic in every verdict; floats only in fields marked `display`) |
| `sweep_results.json` | the run of record (stdout of `python3 sweep.py`; exit 0 = all checks pass AND all mutations fire; VERDICT green, 18,651 windows, zero failures, runtime 6.1 s) |
| `run.err` | stderr of the run of record (empty on success) |
| `coord_check.py` | the fold verdict's coordinate identity: L592's `(O, nu)` equals the pose's `(D_0, A_W)` exactly on 500 random windows, each hop walked as `d` odd steps + `g` even steps on the raw T-orbit (exit 0 = green) |
| `SHA256SUMS.txt` | digests of the three artifacts above at the run of record |
| `MANIFEST.md` | this file |

## What the harness does

Box-complete enumeration -- every anchor pair with source
`(m_0 <= 31 odd, d_0 <= 400)` at every hop distance `W <= 64`, complete by
hop-map totality -- of low-low pair-windows (both endpoint mantissas <= 31),
with per-window exact checks T1-T7 (telescope identity, L580(b) bridge-sum
identity, carry positivity, bracket chain, (A.4)-floor consistency on the
unequal reduced face, L328 routing on the equal face, realizability floor
`A_W >= 2W`, and both derived ceilings), plus the four mutation controls:

- M1 carry-sign flip: algebraic minus-mirror must break positivity on every
  window; genuine `3x-1` twin battery must have `Lambda_W < 0` throughout
  with the `(x-1)`-anchored mirror bracket;
- M2 the L34 ghost (`E == 0`): `f == 1`, `Lambda == 0`, the strict-positivity
  gate refuses, no floor is applied -- vacuous pass (transparent evasion);
- M3 homogeneous-face routing: every `m_0 = m_W` window routes to L328,
  never into (A.4); K-dagger witnesses `x_0 in {3, 23, 39, 5631}` ride as
  test inputs only;
- M4 creature discipline (`3x+q`, `q = 2^27 - 3^17 = 5077565`, planted word
  `(m,d,g) = (1023,17,10)`): q-honest bracket holds (not excluded), naive
  `q = 1` bracket fails on it (fires), L328-face floor holds (carry-blind),
  positivity holds (carry-SIGN).

Constants block: certified rational brackets for `K = C_A ln3 ln2`
(adjudicating the route page's printed `> 2.81e12` -- refuted; certified
`(2.6168e12, 2.6169e12)`), the corrected force-region display, and
`Psi_0(31)` / L610-linear context displays.

## How to re-run

```sh
python3 sweep.py            # full box (minutes); exit 0 = green
python3 sweep.py --smoke    # small box smoke test (seconds)
```

## Consumption (tiers read live at run time)

L379 THEOREM U (tier 1, identity re-verified per hop), L591 (A.4)/(C.2)
constants as filed (tier 0, consumed as printed, never sampled), L328
EIM(14.3, 360, 1) (tier 1, consumed through the safe rational chain),
L580(b) bridge identity shape (tier 0, re-verified exactly per window),
L34 ghost (tier 1, as mutation control), L592/L610/L612/L613 statements
(tier 0, cited for the boundary adjudication in the report -- none of
their proofs is consumed by the harness).
