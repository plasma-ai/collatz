---
name: theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted
desc: |
  The twelve planted controls of the L259 review (report attack 9): one-line
  edits of the frozen evidence/main.py at 4b32b39b7, each filed as the
  reviewer's full copy with its recorded quick-mode transcript -- kill,
  bracket, schedule, cadence, aggregate, exhibit and sweep edits; nine exit
  1 on the check the report names and three stay green by design (Findings
  4 and 7 and the direction probe).
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T22:10:39Z
---

# theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/_index|..]]

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p10_dir.out|p10_dir.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p10_dir.py|p10_dir.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p11_exhibit.out|p11_exhibit.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p11_exhibit.py|p11_exhibit.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p12_full_sweep.out|p12_full_sweep.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p12_full_sweep.py|p12_full_sweep.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p1_pstar74.out|p1_pstar74.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p1_pstar74.py|p1_pstar74.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p2_446.out|p2_446.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p2_446.py|p2_446.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p3_q0.out|p3_q0.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p3_q0.py|p3_q0.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p4_c.out|p4_c.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p4_c.py|p4_c.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p5_ahead.out|p5_ahead.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p5_ahead.py|p5_ahead.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p6_br.out|p6_br.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p6_br.py|p6_br.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p7_226.out|p7_226.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p7_226.py|p7_226.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p8_le226.out|p8_le226.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p8_le226.py|p8_le226.py]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p9_mstar.out|p9_mstar.out]]: ...

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted/p9_mstar.py|p9_mstar.py]]: ...

***

The twelve planted controls are the reviewer's (report attack 9; grade
section 3): one-line edits of the author evidence `evidence/main.py` as
frozen at `4b32b39b7`, each run in quick mode. Each `.py` is the reviewer's
full copy of the frozen file with its one line changed, filed unchanged,
and the `.out` beside it is the reviewer's recorded quick-mode transcript.
The frozen `evidence/main.py` is unchanged at this filing
(`git diff 4b32b39b7 -- <path>` empty), so the plant is reconstructed by
`diff` of the control against the committed file three folders up, each
diff being one changed line. To rerun one control, from the repository
root (the harness imports the shared `tools` package, which the
repository's environment supplies):

```sh
W=collatz/theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/planted
diff collatz/theory/wall/drift/L259_packing_consumption_cadence/evidence/main.py $W/p1_pstar74.py
uv run --no-sync python $W/p1_pstar74.py --quick; echo "exit $?"
```

At this filing each of the twelve ran this way and printed its `.out` byte
for byte, with the exit codes below. The edit and the check each control
makes fail, with the line changed in the frozen `main.py`:

- `p1_pstar74`: the A = 9/10, j_0 = 1 kill asserted at p* = 74 in place
  of 73 (line 236); the (ii) kill check fails (1 of 20), exit 1.
- `p2_446`: the asymptotic margin bracket 445 raised to 446 (line 253);
  the two-marks-ahead check fails (1 of 20), exit 1, since 6^{5/6} is
  below 446/100.
- `p3_q0`: the stated q_0 raised by one to 78007953753 (line 70); the
  schedule base check fails (1 of 20), exit 1.
- `p4_c`: c changed to 4948/1000 (line 64); the schedule base check
  fails (1 of 20), exit 1.
- `p5_ahead`: the two-marks-ahead sweep run one mark ahead, its `ahead`
  argument 1 changed to 0 (line 252); the two-marks-ahead check fails
  (1 of 20), exit 1.
- `p6_br`: the lower bracket 74 raised to 75 (line 278); the overshoot
  brackets check fails (1 of 20), exit 1.
- `p7_226`: the aggregate `< 245` tightened to `< 226` (line 259); the
  two-marks-ahead check fails (1 of 20), exit 1, because the sum is
  exactly 226 (Finding 7).
- `p8_le226`: the aggregate `< 245` replaced by `<= 226` (line 259);
  `ALL CHECKS PASS (20 checks)`, exit 0, the certificate the report says
  the check should carry (Finding 7).
- `p9_mstar`: M* asserted 3 in place of 2 (line 251); the one-mark-ahead
  band check fails (1 of 20), exit 1.
- `p10_dir`: the band budget enclosure flipped from the upper to the lower
  bracket of e^{1/2} (line 153); `ALL CHECKS PASS (20 checks)`, exit 0,
  the direction probe against a weaker budget, which still fires.
- `p11_exhibit`: the 703 dwell-set exhibit asserted at 13 steps in place
  of 12 (line 321); the exhibit check fails (1 of 20), exit 1.
- `p12_full_sweep`: the band scan loop extended over every depth,
  `range(1, len(depths) - ahead)` to `range(1, len(depths))` (line 156);
  `ALL CHECKS PASS (20 checks)`, exit 0, so M = 60 is verified not to
  fire two marks ahead (Finding 4).
