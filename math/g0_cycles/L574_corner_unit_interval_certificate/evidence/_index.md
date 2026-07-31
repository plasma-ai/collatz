---
name: g0_cycles/L574_corner_unit_interval_certificate/evidence
desc: |
  Machine evidence for L574, two legs: Theorem G (certified 1200-bit
  T sandwich validated by exponentiating back, the 25 base floors,
  the P_2 = 150..P_91 = 302 staircase, saturation by exact identity,
  the exhaustive 2014585-word small-cell control with zero false
  kills, SC-tail subsumption, the coverage lower bound) and
  Corollary G2 (the 10395-pair outer-box census: every base decided
  off Z, 9654 live-tested pairs, 741 nonlive-tested pairs, and the
  (28,400) predecessor witness).
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-07-30T13:12:38Z
---

# g0_cycles/L574_corner_unit_interval_certificate/evidence

[[g0_cycles/L574_corner_unit_interval_certificate/_index|..]]

[[g0_cycles/L574_corner_unit_interval_certificate/evidence/main.py|main.py]]:
entry point; exit 0 = green. Runtime ~5 s; runs util/theorem_g.py
(24 checks) then util/depth2.py (the failing depth-2 census).

[[g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/_index|verify/]]: Pool #3 steward's independent verification instruments for L574:
main.py (the adversarial harness; frozen-pin author re-run + planted
controls; run from the repo root with --repo-root .) and statement_surface_attack.py (the statement-strength leg). report.md is the pooled four-claim report of
record (pre-adjudication verdicts; adjudicated by the owning front,
repairs recorded on the Roadmap). The pin grades the pool #3 freeze,
not the working tree -- post-repair verification is pool #4's fresh
instrument.

***

Run `python3 main.py` (optionally `--out-dir <dir>`); exit 0 = green
(both legs must pass). The depth-2 leg exits nonzero on any expected
census mismatch; its output table records the exact tested predicate
for every outer-box pair. `output/depth2_summary.txt` is the compact
recorded snapshot; the 10396-line `depth2.tsv` is
regenerate-on-demand and need not be committed.
