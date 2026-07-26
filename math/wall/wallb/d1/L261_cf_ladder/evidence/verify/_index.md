---
name: wall/wallb/d1/L261_cf_ladder/evidence/verify
desc: |
  Second-route checks for L261 from the adversarial adjudication:
  leg A re-runs the filed evidence in both modes with measured
  wall times; leg B (original design) adjudicates the D bit-length
  display by half-power square compare (2^1039.5 < D < 2^1040),
  runs a STRICT factor-2 three-distance test at all five filed
  lengths, and widens Theorem B to the full p <= 12 census (1,767
  supercritical words; 268 floor witnesses). Exit 0 = confirmed.
tags: []
sources: []
created: 2026-07-24T07:19:39Z
updated: 2026-07-24T07:19:39Z
---

# wall/wallb/d1/L261_cf_ladder/evidence/verify

[[wall/wallb/d1/L261_cf_ladder/evidence/_index|..]]

[[wall/wallb/d1/L261_cf_ladder/evidence/verify/leg_a_reproduction_and_runtime_pins.py|leg_a_reproduction_and_runtime_pins.py]]:
filed evidence green in both modes with measured wall times; the repaired
docstring/page agreement stays auditable; runtime = both filed runs.

[[wall/wallb/d1/L261_cf_ladder/evidence/verify/leg_b_bitlength_tolerance_and_wider_floor.py|leg_b_bitlength_tolerance_and_wider_floor.py]]:
original design: exact D bit-length adjudication (half-power square compare),
strict factor-2 three-distance at all five filed lengths incl. the two the filed
tracker skips, Theorem B widened to the p <= 12 census and 268 floor witnesses;
mutation bites.

***

**Provenance.** Both legs were written by the wall verification
steward during the adversarial adjudication that returned NOT
REFUTED on L261 with all three concerns confirmed as display/
fidelity defects (stale docstring runtime pins; mixed bit-length
vs nearest-power display conventions for D(1054,665); the dormant
+4 tolerance slop). The routed fixes are folded in: the docstring
carries the page's figures, both D glosses use the bit-length
convention, and the three-distance check is the strict factor-2
compare in exact rationals. Leg A's narration was re-adjudicated to
the repaired state. Committed here otherwise verbatim, runnable,
stdlib-only.

**What they check.** `leg_a_reproduction_and_runtime_pins.py` --
both modes green (27 checks), measured wall times printed, mode
ordering asserted. `leg_b_bitlength_tolerance_and_wider_floor.py`
-- bit_length(D) = 1040 AND D^2 > 2^2079 (so 2^1039.5 < D <
2^1040: the statement's nearest-power gloss and the evidence's
floor gloss were both right, one convention now used); an
independent mechanical-word recompute with a STRICT factor-2
three-distance test at all five filed lengths including full-mode
18000/26000; Theorem B's sign law on the full p <= 12 census
(1,767 supercritical words vs filed 411) and floor + tightness-iff
at 268 minimal witnesses on p <= 7, pR <= 28 (filed 114);
factor-1.05 mutation fails (ratio 1.088).

**Runtime.** leg A = both filed runs (~1 s); leg B ~ a few
seconds; no flags.
