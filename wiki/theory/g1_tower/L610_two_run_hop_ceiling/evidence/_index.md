---
name: theory/g1_tower/L610_two_run_hop_ceiling/evidence
desc: |
  Runnable exact-arithmetic checks for the two-run hop ceiling: the
  certificate driver (envelope steps, fixpoint side conditions, the
  linear point comparison at 9.5e13, the kappa = 1 eps bound at
  d = 10^100, negative controls, realized-hop control), the
  door-battery falsifier sweep with two mutation controls, and the
  third-implementation recheck (36 certificates, among them the
  9.4e13 point and slope steps and the kappa = 1 endpoint bridge).
tags: []
sources: []
created: 2026-07-30T06:40:00Z
updated: 2026-10-07T23:42:19Z
---

# theory/g1_tower/L610_two_run_hop_ceiling/evidence

[[theory/g1_tower/L610_two_run_hop_ceiling/_index|..]]

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/resolve_recheck.py|resolve_recheck.py]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/two_run_sweep.py|two_run_sweep.py]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/_index|verify/]]: Verification records for L610: the keeper harness of the batch review
that adjudicated the pre-repair card refuted-as-stated (an upper
enclosure of c_M used for lower-bound side conditions), whose Leg A
certifies them with lower enclosures; and refutation_review/, the
record of the statement frozen on 2026-10-07 (refutation-failed; PASS,
tier 1, conditional on L591 (A.4) and (C.2)).

***

All three drivers use only Python's standard library and exact integers or
`fractions.Fraction`; no float enters any decision except `main.py`'s two
§3(c) refinement checks (finding F3 of the tier-1 record under
`verify/refutation_review/`).  The imported theorems
L591(A.4)/(C.2)/(C.3) and L328 are consumed, never verified here.  From this
directory:

```sh
python3 main.py              # 15 certificates + negative controls; exit 0 = green
python3 two_run_sweep.py     # door-battery falsifier sweep (100,554 seeds); exit 0 = green
python3 resolve_recheck.py   # third-implementation recheck, 36 certificates; exit 0 = green
```

`main.py` certifies the claim's displayed constants (the envelope steps
behind (3.1) and the fixpoint threshold inequalities, the linear point
comparison at `9.5e13` for all `M <= 10^100` — it computes the least
coefficient on a `5e11` grid, `9.4e13`, without gating it, and has no
slope step — and the `eps < 2e-8` bound at `d = 10^100` behind (5.3)) and
fires the negative controls (the `7.5e13` line fails, a `K/1000` mutation
fails, every realized bounded-bank battery hop respects the ceiling).
Certification scope, stated exactly: its `c_M >= e^11` and `v >= 21` legs
evaluate the UPPER enclosure `c_hi_at_1`, so they certify only that the
enclosure crosses those thresholds, not that the exact displayed `c_M`
does; the displayed side conditions are certified with lower enclosures by
`verify/main.py` (Leg A). Its (C.2) constant-branch leg compares
`ln(cand)` against `10 - DELTA_LO`, the upper enclosure of `10 - delta`,
so it does not certify the threshold. `two_run_sweep.py` regenerates the
rank-1 door's exact seed battery and checks the two-run displays, the bit
identity (0.3), the run bound, the gcd/carry reduction, and the three
degenerate faces on all 695,100 hops with `m' <= 31`, with carry-sign and
planted-third-run mutation controls. `resolve_recheck.py` re-certifies the
constants with independent logarithm brackets and adds the `9.4e13` point
and §3(b) slope certificates behind (3.2), the §5 endpoint bridge
(`eps <= 1.4e-8` at both endpoints of `1 <= d <= 10^100`), the correctly directed
`theta_at_least_21301` (C.2) leg, and the share-floor threshold
certificate, plus the C→T lemma's brute-force indexing leg. The
share-floor certificate holds only on `d <= 10^100`, although the script's
docstring calls it universal: it uses `eps <= 1.4e-8`, which is certified
only there, and `eps(d)` grows without bound in `log d`. Its
`fixpoint_v_at_least_21` leg shares the upper-enclosure direction
(`c1_hi`) and the same narrowed scope.

The tier-1 record under `verify/refutation_review/` confirms further
defects in these programs, none touching a claim of the statement
(`report.md`, F2 to F4, confirmed in `grade.md`):
`resolve_recheck.py`'s `env_step_ln2_times_3_minus_inv_ln3_ge_1` uses
`1/LN3HI` where a lower bound needs `1/LN3LO`; `main.py`'s
`realized_hop_control` cannot fail and its
`mutation_K_over_1000_ceiling_refuted` does not change `K`; `main.py`
brackets `sqrt 3` above by `266/153`, about 0.38% high, so its printed
crossovers sit about 0.4% above the tight values; `main.py` and
`two_run_sweep.py` share the default output path `output/results.json`;
and `resolve_recheck.py` cites a `RESOLUTION.md` that is not in the tree.
The exact certification of the §3(c) sub-claim and of the fixpoint side
conditions on the correct side rests on that record's
`independent_leg.py`, not on these programs.

Outputs land in `output/` beside each driver (zero evidentiary weight;
regenerated on every run).
