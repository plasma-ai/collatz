---
name: theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence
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
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence

[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|..]]

[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/main.py|main.py]]: ...

[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/verify/_index|verify/]]: Second-route checks for L332 from the independent reviewer's adversarial
adjudication: leg A re-runs the filed evidence and re-derives
AW-1 exhaustively below 2^17 and the AW-2 exception census to
2e5 (exactly {3, 7, 11}; twin census empty); leg B (original
design) harvests 10,709 realized deep minimal-K anchors from an
independent anchor engine and verifies clauses (i)-(iii) at every
one, with the (iv) bound p + d + 1 realized sharp 5,223 times.
Exit 0 = confirmed.

***

One leg, `main.py`, self-contained on the shared harness; the battery,
window convention, and evaluator protocol are documented in its docstring
and restated in the claim's Scope prose.

`verify/` preserves, verbatim and runnable, the adversarial legs of the
independent adjudication of this claim (see the claim's standing and the
verify card).
