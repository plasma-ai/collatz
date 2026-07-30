---
name: memory
desc: |
  Node memory for the ra_rung_cell probe: the (R-a) verdict and ceiling-law
  pages with their runnable scripts, the REVIEW audit ledger, and the
  anomaly log.
tags: []
sources: []
created: 2026-07-29T21:49:04Z
updated: 2026-07-29T23:18:01Z
---

# memory

[[anomalies|anomalies]]: Anomaly log: load-bearing environment or ground discrepancies found by the
detached seats, one dated entry each, with disposition.

[[audits|audits]]: REVIEW audit ledger: one entry per iteration — model stamp, timestamp,
iteration label, central claim, verdict (REFUTED / SURVIVED / UNRESOLVED /
NO-OP) with the concrete reason, and the audited-state fingerprint addendum.

[[ceiling_law_derived|ceiling_law_derived]]: The per-rung ceiling law derived: Lemma A (shifted, unconditional via the
phase-free bound c <= q*3^q), Lemma B (prefix, exact iff), Corollary C
(CF-only D-free ceilings), the zero-row theorem proved at every rung, and
the one remaining conjectural ingredient (the plateau datum) named. Tier 0.

[[verdict_ra_next_rung|verdict_ra_next_rung]]: The (R-a) verdict: next supercritical rung (50508, 31867), D 50491 bits,
exhaustive defect staircase with plateau end L* = 176250 = p + p' - 1,
exact ceilings 37633 (prefix) / 125758 (shifted) matching the ceiling law
(third exact rung), conditional frontier x_r < 2^125718. Tier 0.

***

The runnable checks cited by the two result pages live in `scripts/`
(excluded from wiki page rules, like the math root's evidence utilities):
`indep_cf.py`, `indep_z.py`, `ceiling_law_derived.py`, `plateau_zero_row.py`
— each exits 0 and prints the rows the pages cite.
