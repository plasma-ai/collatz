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
updated: 2026-11-11T03:04:35Z
---

# theory/g1_tower/L610_two_run_hop_ceiling/evidence

[[theory/g1_tower/L610_two_run_hop_ceiling/_index|..]]

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/resolve_recheck.py|resolve_recheck.py]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/two_run_sweep.py|two_run_sweep.py]]: ...

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/_index|verify/]]: Verification records for L610: the keeper harness of the batch review
that adjudicated the pre-repair card refuted-as-stated (an upper
enclosure of c_M used for lower-bound side conditions), whose Leg A
certifies them with lower enclosures; refutation_review/, the record of
the statement frozen on 2026-10-07 (refutation-failed; PASS, tier 1 for
that text only, conditional on L591 (A.4) and (C.2)); and
refutation_review_2/, the record of the statement frozen at
2026-11-11T00:20:14Z (refutation-failed; PASS, the tier-1 acceptance:
outright for (0.1)-(0.3), (1.2), (2.3) and the C->T lemma, otherwise
only an implication from L591 (A.4), (C.2) and (C.3), with L591 at
tier 0 and that antecedent unresolved).

***

All three drivers use only Python's standard library and exact integers or
`fractions.Fraction`; no float enters any decision.  The imported theorems
L591(A.4)/(C.2)/(C.3) and L328 are consumed, never verified here.  From this
directory:

```sh
python3 main.py              # 17 checks, certificates and negative controls; exit 0 = green
python3 two_run_sweep.py     # door-battery falsifier sweep (100,554 seeds); exit 0 = green
python3 resolve_recheck.py   # third-implementation recheck, 36 certificates; exit 0 = green
```

`main.py` certifies the claim's displayed constants (the `sqrt 3` bracket
by exact squaring, the envelope steps behind (3.1) and the fixpoint
threshold inequalities, the linear point comparison at `9.5e13` for all
`M <= 10^100` — it computes the least coefficient on a `5e11` grid, `9.4e13`,
without gating it, and has no slope step — and the `eps < 2e-8` bound at
`d = 10^100` behind (5.3)) and fires the negative controls, each with a
named failing input (the `7.5e13` line fails; the envelope's lower bracket
exceeds `t log 3` just above that line at `M = 3`; the crossover of the
envelope with `K/1000` is refuted by the unmutated envelope, a test that
fails with `K` unchanged; every realized bounded-bank battery hop respects
the ceiling, and a ceiling one below the largest realized `d` is reported as
violated). Its fixpoint side conditions `c_M >= e^11` and `v >= 21` are
decided on lower enclosures, and its §3(c) refinement checks in
`fractions.Fraction`. `main.py`'s factor-2 gate for §3(c) compares with an
upper bound on the crossover, so it does not certify that sentence; the
legs under `verify/refutation_review_2/` certify it against a certified
lower crossover. Its (C.2) constant-branch leg compares `ln(cand)`
against `10 - DELTA_LO`, the upper enclosure of `10 - delta`, so it does
not certify the threshold. `two_run_sweep.py` regenerates the
rank-1 door's exact seed battery and checks the two-run displays, the bit
identity (0.3), the run bound, the gcd/carry reduction, and the three
degenerate faces on all 695,100 hops with `m' <= 31` (695,100 occurrences
of 860 distinct hops), with carry-sign and
planted-third-run mutation controls. `resolve_recheck.py` re-certifies the
constants with independent logarithm brackets and adds the `9.4e13` point
and §3(b) slope certificates behind (3.2), the §5 endpoint bridge
(`eps <= 1.4e-8` at both endpoints of `1 <= d <= 10^100`), the correctly directed
`theta_at_least_21301` (C.2) leg, and the share-floor threshold
certificate, plus the C→T lemma's brute-force indexing leg. The
share-floor certificate holds only on `d <= 10^100`, although the script's
docstring calls it universal: it uses `eps <= 1.4e-8`, which is certified
only there, and `eps(d)` grows without bound in `log d`. Its comments write
out the reduction of the share floor to the one inequality it checks, and
its fixpoint and elementary-step legs are decided on lower brackets.

These programs differ from the text that the record under
`verify/refutation_review/` examined on 2026-10-07: they carry the repairs
that its grade lists in section 9, item 5, for the defects its report names
F2 to F4 (`report.md`, confirmed in `grade.md`). That record's certification
of the §3(c) sub-claim and of the fixpoint side conditions rests on its
`independent_leg.py`. The programs are the text that the record under
`verify/refutation_review_2/` examined as frozen at 2026-11-11T00:20:14Z.
Of the text that record examined, this page changes only by the two
insertions that its grade's section 7, item 4 gives in exact words (the
count of 860 distinct hops and the sentence on `main.py`'s factor-2 gate)
and by its `updated:` stamp; the `verify/` entry and this paragraph lie
outside the examined text.

Each driver writes its results under the ignored `output/` beside it, to
`main_results.json`, `two_run_sweep_results.json` and
`resolve_recheck_results.json`; these files carry no evidentiary weight and
are regenerated on every run.
