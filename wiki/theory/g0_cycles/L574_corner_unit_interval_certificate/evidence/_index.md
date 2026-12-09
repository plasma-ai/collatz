---
name: theory/g0_cycles/L574_corner_unit_interval_certificate/evidence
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
updated: 2026-12-09T06:13:26Z
---

# theory/g0_cycles/L574_corner_unit_interval_certificate/evidence

[[theory/g0_cycles/L574_corner_unit_interval_certificate/_index|..]]

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/_index|verify/]]: Independent verification instruments for L574: main.py contains the
adversarial harness, frozen-pin author rerun, and planted controls;
statement_surface_attack.py tests statement strength. report.md records
the joint four-claim assessment against its frozen revision. These
instruments assess that revision; corner_rescope/ holds the separate
independent assessment of the repaired subject.

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/main.py` (optionally `--out-dir <dir>`); exit 0 = green
(both legs must pass). The depth-2 leg exits nonzero on any expected
census mismatch; its output table records the exact tested predicate
for every outer-box pair. `assets/depth2_bounds.json` retains the finite
bounds; the 10396-line `depth2.tsv` is
regenerate-on-demand and need not be committed.

`verify/main.py`'s depth-two leg reads the author table from
`assets/depth2.tsv`, which is byte-identical to `evidence/output/depth2.tsv`
as it stood on 2026-07-30, not from the history.
