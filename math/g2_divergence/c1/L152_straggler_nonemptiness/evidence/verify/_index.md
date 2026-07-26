---
name: g2_divergence/c1/L152_straggler_nonemptiness/evidence/verify
desc: |
  Second-route check for L152 from the fresh-context adversarial
  round: a threshold multiplicity census over ALL (m, cut)
  instances m <= 601 without dedup (13/10 arises only from
  sel(m=3), 6/5 only from sel(m=1), closing the
  tautological-after-dedup distinctness finding), an independent
  deep-b reconstruction at b = 100/200 in the opposite realization
  convention, and an exhaustive same-stratum completeness probe
  (zero hidden cuts). Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/c1/L152_straggler_nonemptiness/evidence/verify

[[g2_divergence/c1/L152_straggler_nonemptiness/evidence/_index|..]]

[[g2_divergence/c1/L152_straggler_nonemptiness/evidence/verify/main.py|main.py]]: Clean-room
harness from the filed statement, exact arithmetic only: a threshold
multiplicity census over all (m, cut) instances m <= 601 without
deduplication, pinning 13/10 to sel(m=3) and 6/5 to sel(m=1) alone
(closing the tautological-after-dedup distinctness hole); a deep-b
reconstruction at b = 100 and b = 200 in the opposite realization
convention; and an exhaustive same-stratum sweep showing the claimed
threshold set's side-vector determines the child-data multiset (no
hidden cuts).

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the c1 MI band during L152's adversarial verification round — the
declared K(b) presentational repair got the hardest scrutiny — and
was delivered as a complete self-contained clean-room script,
committed here verbatim.

**What it closes.** The primary evidence's "distinct from all other
thresholds" checks are tautological after its set-dedup (they reduce
to membership, so a value collision between a pivot and another
(m, cut) instance would pass silently); the multiplicity census here
counts instances without dedup and pins the pivots' multiplicity
directly. The completeness probe closes the hidden-cut question the
primary cannot ask (its threshold list is an input, not a
discovery), and the deep-b leg exercises both variants at b well
beyond the filed battery in the opposite realization convention.

**Runtime.** <1 s; no quick/full split (the `--quick` flag is
accepted and ignored).
