---
name: wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/evidence/verify
desc: |
  Second-route checks for L334 from the wall steward's adversarial
  adjudication: leg A re-runs the filed evidence (count pinned);
  leg B (original design) re-verifies DL-0/1/3/4/5 in exact integer
  forms at all 10,709 realized deep anchors from an independent
  engine, re-derives the all-ones threshold on both routes (17
  filed-route, 16 under DL-0), and pins the 25 realized DL-7
  equivalence-failure witnesses (first x_0 = 103) behind the
  deleted parenthetical. Exit 0 = confirmed.
tags: []
sources: []
created: 2026-07-24T07:19:39Z
updated: 2026-07-24T07:19:39Z
---

# wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/evidence/verify

[[wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/evidence/_index|..]]

[[wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/evidence/verify/leg_a_reproduction.py|leg_a_reproduction.py]]:
filed evidence re-run green with the check count pinned.

[[wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/evidence/verify/leg_b_dl_sharpening_and_dl7_equivalence.py|leg_b_dl_sharpening_and_dl7_equivalence.py]]:
original design: DL-0/1/3/4/5 exact integer forms at all 10,709 realized deep
anchors incl. the (d+1)-sharpened DL-5; all-ones threshold arithmetic on both
routes (filed-route fails at d = 16, holds at 17; DL-0 route gives 16); 25
realized DL-7 equivalence-failure witnesses.

***

**Provenance.** Both legs were written by the wall verification
steward during the adversarial adjudication that returned NOT
REFUTED on L334 with the DL-7 "equivalently" parenthetical PROVED
FALSE AS WORDED (25 realized witnesses; DL-7's conclusion intact at
every one; nothing downstream consumes DL-7) and the DL-5 L >= d
choice confirmed benign with its unpriced 17 -> 16 ripple. The
routed fixes are folded into the claim page (parenthetical deleted
and the finding recorded in the body; the threshold-exactness
remark names the L >= d choice). Committed here verbatim, runnable,
stdlib-only.

**What they check.** `leg_a_reproduction.py` -- the filed evidence
green with the check count pinned.
`leg_b_dl_sharpening_and_dl7_equivalence.py` -- DL-0/1/3/4/5
re-verified in exact integer forms at all 10,709 realized deep
minimal-K anchors from the independent engine, including the
DL-0-sharpened (d + 1) DL-5 forms; the all-ones threshold
re-derived on both routes; DL-1 escalation floor realized-sharp
(slack 0 occurs); the filed-route repulsion condition fails at
d = 16 exactly as the page states; the 25 DL-7 equivalence-failure
witnesses (family-(A) towers, v0 = 3, breaking shallow at index 9:
supremum attained ON the tower word while the word ends before the
natural majorant-determination horizon).

**Runtime.** a few seconds combined; no flags.
