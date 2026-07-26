---
name: wall/wallb/d1/L296_recert_quantum/evidence
desc: |
  Machine evidence for L296: the pd-cone ledger (902 pd times,
  apparatus-labeled) with the hop quantum and exact 2N telescope
  (509 hops, 121 segments), the ramp DP with the constructed
  extremal word and a brute-force cross-check over all interior
  words N <= 14, the in-vivo cone-head facts (221 run entries, 36
  M_seg <= 2 segments), the full RC2 certificate arithmetic, and
  the constant-3 exactness probe. 13 checks, exact integers; quick
  ~0.3 s, full ~0.4 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T02:20:39Z
updated: 2026-07-24T02:20:39Z
---

# wall/wallb/d1/L296_recert_quantum/evidence

[[wall/wallb/d1/L296_recert_quantum/_index|..]]

[[wall/wallb/d1/L296_recert_quantum/evidence/main.py|main.py]]: Thirteen
exact-integer legs: the RC0 cone and hop-quantum telescope on the
re-derived battery, the RC1 ramp DP against the closed form with
constructed extremal words, the RC2 kill-table certificates with first
survivor (17, 27) and the survivor ladder, a brute-force probe over all
interior words, and a planted-ramp control.

***

Self-contained driver on the shared tools harness (`--quick` ~0.3 s
truncates DEEPTOP to 120 letters, relaxes count guards to floors,
and caps the brute force at N = 12; full mode ~0.4 s pins the
committed author-battery figures exactly: 902 pd times / 509 hops /
121 segments / 221 run entries / 36 M_seg <= 2 segments). All
verdict arithmetic is integer. Thirteen strict-PASS legs: the two
RC0 ledger legs (the pd cone labeled as an apparatus cross-check),
the four RC1 ramp legs (DP, construction, cone head in vivo, the
M_seg <= 2 ramp), the five RC2 certificate legs (kill table, first
cell, near-miss margins, O-floor, survivor ladder), and two
independent probes — the brute-force DP cross-check over all
2^(N-1) interior words and the planted-ramp exactness of the
constant 3.
