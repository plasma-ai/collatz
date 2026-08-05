---
name: g0_cycles/L575_corner_deviation_gap_fence/evidence/verify
desc: |
  Pool #3 steward's independent verification instruments for L575:
  main.py (the adversarial harness; frozen-pin author re-run + planted
  controls) and statement_strength_attack.py (the statement-strength
  leg). report.md is the pooled four-claim report of record
  (pre-adjudication verdicts; adjudicated by the owning front, repairs
  recorded on the Roadmap). The pin grades the pool #3 freeze, not the
  working tree -- post-repair verification is pool #4's fresh
  instrument.
tags: []
sources: []
created: 2026-07-30T13:12:38Z
updated: 2026-08-05T02:50:54Z
---

# g0_cycles/L575_corner_deviation_gap_fence/evidence/verify

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/_index|..]]

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/README|README]]: Rerun instructions for the independent L575 verifier -- the harness audits a frozen commit, imports no author module in its independent legs, runs the real legs plus every planted negative control, exhibits the statement-strength attack, and re-runs the frozen author evidence from committed bytes.

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/_index|corner_rescope/]]: Independent harness preserved for L575 -- verify.py runs five exact-integer legs (G2 endpoints at the 138/139 threshold, the strict 4c guard, the frozen author rerun, the window-floor cap s_1 <= 72, and the core cap reproduction), each with a verdict-flipping control; reproducibility_attack.py and twin_consequence_attack.py attack the reproducibility and twin-consequence surfaces. No floating-point value enters a verdict.

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope_report|corner_rescope_report]]: Pool-4 pooled corner re-verification report; lot 1 carries the L575 verdict (refuted-as-stated; mathematical core survived).

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/main.py|main.py]]: ...

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/report|report]]: Pooled fresh-context verification report of record covering L573, L574, L575, and L618 -- pre-adjudication refuted-as-stated verdicts recording exactly which legs survived attack and which frozen assertions failed; adjudication belongs to the owning front; no tier motion is asserted.

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/statement_strength_attack.py|statement_strength_attack.py]]: ...

***

Independent verification record for L575. main.py is the adversarial
harness (frozen-pin author re-run plus planted controls) and
statement_strength_attack.py the statement-strength leg; report is the
pooled four-claim report of record. corner_rescope/ preserves the later
independent harness, with corner_rescope_report carrying its verdict —
refuted-as-stated, the mathematical core surviving.
