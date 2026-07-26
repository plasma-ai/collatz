---
name: wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/verify
desc: |
  Second-route checks for L332 from the wall steward's adversarial
  adjudication: leg A re-runs the filed evidence and re-derives
  AW-1 exhaustively below 2^17 and the AW-2 exception census to
  2e5 (exactly {3, 7, 11}; twin census empty); leg B (original
  design) harvests 10,709 realized deep minimal-K anchors from an
  independent anchor engine and verifies clauses (i)-(iii) at every
  one, with the (iv) bound p + d + 1 realized sharp 5,223 times.
  Exit 0 = confirmed.
tags: []
sources: []
created: 2026-07-24T07:19:39Z
updated: 2026-07-24T07:19:39Z
---

# wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/verify

[[wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/_index|..]]

[[wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/verify/leg_a_reproduction_and_wider_census.py|leg_a_reproduction_and_wider_census.py]]:
filed evidence re-run green plus wider censuses: AW-1 exhaustive below 2^17 both
signs, AW-2 plus-side exceptions to 2e5 exactly {3, 7, 11}, twin census empty to
2e5.

[[wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/verify/leg_b_anchor_gap_engine.py|leg_b_anchor_gap_engine.py]]:
original design: independent anchor engine (backward-recurrence D3
cross-validated against a forward bit-length-majorant evaluator), 10,709
realized deep minimal-K anchors, clauses (i)-(iii) at every one, mutations bite
(C_p = 3d - 4 realized; first-pd and k* at p + d + 1 realized).

***

**Provenance.** Both legs were written by the wall verification
steward during the adversarial adjudication that returned NOT
REFUTED on L332 with three concerns confirmed and dispositioned:
the cofinality sourcing defect (fix folded: depends_on += L265, the
premise chain named and the two-line Phi -> infinity argument
inlined in the dichotomy paragraph and _proof.md), the two undefined
lane terms (fix folded: germ discount defined in-statement,
entry-read floor tied to L316's vocabulary), and the clause (iv)
off-by-one (benign, consumer-safe; the sharper p + d + 1 the proof
warrants is now filed). Committed here verbatim, runnable,
stdlib-only.

**What they check.** `leg_a_reproduction_and_wider_census.py` --
the filed evidence green, AW-1 re-derived exhaustively below 2^17
both signs (filed 2^16), the AW-2 plus-side exception census
re-derived to 2e5 (filed 1e5), twin census empty to 2e5.
`leg_b_anchor_gap_engine.py` -- an independent anchor engine
sharing nothing with the filed code: backward-recurrence D3
cross-validated against a forward bit-length-majorant evaluator,
exact integer Phi compares; 10,709 realized deep minimal-K anchors
from odd starts in [13, 20000]; clauses (i)-(iii) verified at every
anchor; window lower fence sharp (C_p = 3d - 4 realized); the first
pd after every anchor is >= p + d + 1 with equality realized 5,223
times (the filed (iv) bound sharp).

**Runtime.** a few seconds combined; no flags.
