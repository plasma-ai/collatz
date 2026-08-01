# Pooled docket record

Frozen pin: `d4dcc55ec53b488eb8d590eaab41c065ebfebbc7`.
Verification order is binding and verdicts move no tiers.

| Lot | Subject | Status | Verdict | Keeper leg |
|---|---|---|---|---|
| 1 | universal-prefix ladder (ANCHOR) | delivered | **refutation-failed** | `harness/lot1_universal_ladder/verify_lot1.py` |
| 2 | `padic_depth_wall`, Theorems 1–7 | delivered | **refuted-as-stated** | `harness/lot2_padic_depth_wall/verify_lot2.py` |
| 3 | `theta_phase_certificate` | pending | — | — |
| 4 | L620 survival-density law | pending | — | — |

Lot 1's author engine rerun printed 48 cells, 31,696 identity checks,
125,399 expanded-prefix values, and `UNIVERSAL_LADDER_AUDIT_OK`.  The disjoint
leg printed 105 cells, 32,752 words, 2,272 in-prefix values, exact corner
margins, and `LOT1_REFUTATION_FAILED`; all three planted controls exited 1.

Lot 2's three frozen author reruns printed respectively `19/0/pass`,
`12/0/pass`, and 15 calibration cells with `status=pass`.  The last pass line
is ungated: a planted false cycle value still exited 0.  The disjoint leg
proved the exact refutation witness `3^46 < t0 < X* < 2*3^46`, so the top 46
co-depths already pin the window although Theorem 5(iii) says the least depth
is 47.  It printed `LOT2_REFUTATION_VERIFIED`; all four planted controls exited
1, including under `python -O`.

Active-run budget reading at Lot 2 filing: `$24.4730` spent and `$225.5270`
remaining of the node cap.  These are provisional active-run figures, not a
terminal spend claim.
