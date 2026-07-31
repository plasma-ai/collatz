---
name: g1_tower/L610_two_run_hop_ceiling/evidence
desc: |
  Runnable exact-arithmetic checks for the two-run hop ceiling: the
  certificate driver (envelope steps, fixpoint side conditions, linear
  form + slope, kappa = 1 endpoint bridge, negative controls, realized-hop
  control), the door-battery falsifier sweep with two mutation controls,
  and the RESOLVE-pass third-implementation recheck (36 certificates).
tags: []
sources: []
created: 2026-07-30T06:40:00Z
updated: 2026-07-30T06:43:40Z
---

# g1_tower/L610_two_run_hop_ceiling/evidence

[[g1_tower/L610_two_run_hop_ceiling/_index|..]]

[[g1_tower/L610_two_run_hop_ceiling/evidence/main.py|main.py]]: ...

[[g1_tower/L610_two_run_hop_ceiling/evidence/resolve_recheck.py|resolve_recheck.py]]: ...

[[g1_tower/L610_two_run_hop_ceiling/evidence/two_run_sweep.py|two_run_sweep.py]]: ...

[[g1_tower/L610_two_run_hop_ceiling/evidence/verify/_index|verify/]]: The keeper harness of the pooled independent docket pass whose
adversarial audit adjudicated the pre-repair card refuted-as-stated
-- the author drivers' fixpoint side-condition legs use an upper
enclosure of c_M, which cannot certify the displayed lower-bound side
conditions -- while the two-run ceiling, corrected sign, orbit count,
C-to-T bridge, and first-power-log floor survived conditional on
repaired L591(A.4)/(C.2)/(C.3); its Leg A certifies the side
conditions with lower enclosures, and the repaired card consumed
those findings.

***

All three drivers use only Python's standard library and exact integers or
`fractions.Fraction`; no float enters any decision.  The imported theorems
L591(A.4)/(C.2)/(C.3) and L328 are consumed, never verified here.  From this
directory:

```sh
python3 main.py              # 15 certificates + negative controls; exit 0 = green
python3 two_run_sweep.py     # door-battery falsifier sweep (100,554 seeds); exit 0 = green
python3 resolve_recheck.py   # third-implementation recheck, 36 certificates; exit 0 = green
```

`main.py` certifies the claim's displayed constants (the envelope steps
behind (3.1) and the fixpoint threshold inequalities, the linear
certificate behind (3.2) with its slope step, the `eps` endpoint bridge
behind (5.3), the (C.2) constant-branch threshold) and fires the negative
controls (the `7.5e13` line fails, a `K/1000` mutation fails, every
realized bounded-bank battery hop respects the ceiling). Certification
scope, stated exactly: its `c_M >= e^11` and `v >= 21` legs evaluate the
UPPER enclosure `c_hi_at_1`, so they certify only that the enclosure
crosses those thresholds, not that the exact displayed `c_M` does; the
displayed side conditions are certified with lower enclosures by
`verify/main.py` (Leg A).  `two_run_sweep.py` regenerates the rank-1 door's
exact seed battery and checks the two-run displays, the bit identity (0.3),
the run bound, the gcd/carry reduction, and the three degenerate faces on
all 695,100 hops with `m' <= 31`, with carry-sign and planted-third-run
mutation controls.  `resolve_recheck.py` re-certifies the constants with
independent logarithm brackets and adds the §3(b) slope, §5 endpoint-bridge,
and share-floor universal-threshold certificates, plus the C→T lemma's
brute-force indexing leg; its `fixpoint_v_at_least_21` leg shares the
upper-enclosure direction (`c1_hi`) and the same narrowed scope.

Outputs land in `output/` beside each driver (zero evidentiary weight;
regenerated on every run).
