---
name: wall/wallb/connector/L336_theorem_uc_undercut_ledger/evidence/verify
desc: |
  Second-route checks for L336's y/x BRIDGE from the wall steward's
  adversarial adjudication, sharing no code with the primary: leg A
  reproduces the refutation of the unrestricted clause (own forward
  D3 scan; x = 27 witness; odd sweep [13, 1e5]: all 43,359 pd hold,
  all 6635 non-pd fail); leg B (original design) proves the pd
  dichotomy and the fence ([13, 2e5] both parities: pd -> clause
  holds, non-pd -> 4 Phi_y < Phi; probes at x = 11/13; first kills
  14 and 27). Exit 0 = confirmed.
tags: []
sources: []
created: 2026-07-24T06:20:00Z
updated: 2026-07-24T06:18:09Z
---

# wall/wallb/connector/L336_theorem_uc_undercut_ledger/evidence/verify

[[wall/wallb/connector/L336_theorem_uc_undercut_ledger/evidence/_index|..]]

[[wall/wallb/connector/L336_theorem_uc_undercut_ledger/evidence/verify/leg_a_bridge_sweep.py|leg_a_bridge_sweep.py]]:
independent reproduction of the bridge-clause kill, with D3
evaluated by a forward scan under a bit-length majorant stopping
rule proved in-line rather than the evidence's cube-certificate
rule: the x = 27 spot witness reproduces, the odd sweep of [13, 1e5]
confirms the clause holds at every pd point and fails at every
non-pd point with the counts pinned, and the failing side is shown
to be exactly the lower bound; deterministic exact integers, stdlib
only.

[[wall/wallb/connector/L336_theorem_uc_undercut_ledger/evidence/verify/leg_b_clause_dichotomy.py|leg_b_clause_dichotomy.py]]:
an original structural adjudication rather than a reproduction of
any sweep: D3 comes from the backward recurrence
D3(x) = max(3 v(x), D3(T x) - 2) propagated from the absorber and
cross-validated against a literal bounded scan on x <= 4096, and the
dichotomy is proved on [13, 2e5] over both parities -- pd points
satisfy the repaired clause, non-pd points reverse it by more than
two bits via the integer gap D3 - 3v >= 1. It also places the
x >= 13 fence exactly (pd x = 11 breaks the upper bound as integers,
x = 13 holds) and pins the filed wording's first counterexamples at
x = 14 and odd x = 27.

***

**Provenance.** Both legs were written by the wall verification
steward during the adversarial adjudication that refuted L336's y/x
BRIDGE clause as worded and confirmed the pd-restricted restatement
as what the proof warrants; they are committed here verbatim,
runnable, stdlib-only (no flags parsed). They share no code with the
primary: leg A evaluates D3 by a forward scan with a bit-length
majorant stopping rule proved in-line; leg B by the backward
recurrence D3(x) = max(3 v(x), D3(T x) - 2) from the absorber,
cross-validated against a literal bounded scan on x <= 4096.

**What they check.** `leg_a_bridge_sweep.py` — the refutation of the
unrestricted clause reproduces exactly: the x = 27 spot witness; the
odd sweep [13, 1e5] (clause holds at all 43,359 pd points, fails at
all 6635 non-pd points, count pinned); the failing side is exactly
the lower bound (the upper bound Phi_y < 8 Phi never fails).
`leg_b_clause_dichotomy.py` — the structural dichotomy on [13, 2e5]
BOTH parities: pd -> Phi < Phi_y < 8 Phi (the repaired form true on
the whole sweep) and non-pd -> 4 Phi_y < Phi (reversed by more than
two bits, via the integer gap D3 - 3v >= 1 and UCc4); the x >= 13
fence exactly placed (pd x = 11 breaks the upper bound as integers,
x = 13 holds); mutation sensitivity (the filed wording's first
counterexamples pinned at x = 14 and odd x = 27). Both legs
implement the filed and repaired clauses side by side and exit
nonzero if either side flips, so a statement edit in either
direction re-adjudicates rather than rubber-stamps.

**Runtime.** ~0.3 s (leg A) + ~0.2 s (leg B); no quick/full split.
