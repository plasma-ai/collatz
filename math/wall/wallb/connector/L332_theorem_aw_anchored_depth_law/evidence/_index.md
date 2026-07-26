---
name: wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence
desc: |
  Machine evidence for L332: certificates, exhaustive AW-1/AW-2
  sweeps on both signs (climb-point exception census exactly
  {3, 7, 11}), the AW-3 biconditional on battery mid-climb slots,
  the four theorem clauses at realized K-local window anchors, the
  backward D3 recurrence identity, and the twin pole/cycle legs.
  Exact integer arithmetic; ~0.1 s --quick, ~0.3 s full; exit 0 =
  green.
tags: []
sources: []
created: 2026-07-23T22:43:30Z
updated: 2026-07-24T07:22:13Z
---

# wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence

[[wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|..]]

[[wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/main.py|main.py]]:
Exact-integer verifier (every verdict an integer compare, exit 0 =
green, ~0.3 s full / ~0.1 s --quick): the descent and attainment
certificates, AW-1 climb mechanics exhaustive on odd x < 2^16 plus a
~2^180 germ grid both signs, AW-2's plus-side exception census
exactly {3, 7, 11} with the thresholdless twin inequality, the AW-3
biconditional at every battery mid-climb slot, the four THEOREM AW
clauses at realized K-local window anchors, and the backward D3
recurrence identity with the twin pole orbits at D3 = +infinity
against the finite-D3 5- and 17-cycles.

[[wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/verify/_index|verify/]]:
Second-route checks for L332 from the wall steward's adversarial adjudication:
leg A re-runs the filed evidence and re-derives AW-1 exhaustively below 2^17 and
the AW-2 exception census to 2e5 (exactly {3, 7, 11}; twin census empty); leg B
(original design) harvests 10,709 realized deep minimal-K anchors from an
independent anchor engine and verifies clauses (i)-(iii) at every one, with the
(iv) bound p + d + 1 realized sharp 5,223 times. Exit 0 = confirmed.

***

One leg, `main.py`, self-contained on the shared harness; the battery,
window convention, and evaluator protocol are documented in its docstring
and restated in the claim's Scope prose.

`verify/` preserves, verbatim and runnable, the adversarial legs of the
wall steward adjudication of this claim (see the claim's standing and the
verify card).
