---
name: theory/g1_tower/L594_exit_regime_r1_r2/evidence
desc: |
  The witness family and the exit census, carried from the rank-1
  door: bar_currency_witness.py (the near-critical family's exact
  bracket and pd flags) and exit_price_probe.py (THEOREM U and the
  cofactor identity on every census anchor hop, the regime/exit
  classification, schedules, mutations), with the entry point pinning
  R-1's full-corpus census counts.
tags: []
sources: []
created: 2026-07-30T02:55:00Z
updated: 2026-10-07T21:39:09Z
---

# theory/g1_tower/L594_exit_regime_r1_r2/evidence

[[theory/g1_tower/L594_exit_regime_r1_r2/_index|..]]

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/bar_currency_witness.py|bar_currency_witness.py]]: ...

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/exit_price_probe.py|exit_price_probe.py]]: ...

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/_index|verify/]]: Independent verification records for L594: refutation_review_cycle1/
and refutation_review_cycle2/ review the statement as of 2026-09-17
(the first WITHHELD, no tier; the second PASS, tier 1 for that text);
refutation_review_cycle3/ is the blind review of the statement as
corrected on 2026-10-07, verdict refutation-failed, grade PASS
asserting tier 1, and the record of standing for the current text.

***

Both probes are carried from the rank-1 door
(wiki/research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/,
their home of origin, where the door's census block still runs them
together with its independent re-implementations); this claim's copies are
the claim's own runnable record, and `main.py` is the claim's gate. The
statement's census clause asserts exactly what `main.py` regenerates at
its default census bounds — the pinned full-corpus counts — and nothing
beyond it. Expected runtime: minutes, dominated by the census sweep.

`main.py` regenerates `output/exit_price_results.json` on every run and
retains no copy; the file records every exact rational as a numerator and
denominator pair. An integer beyond 2048 bits is written compactly as its
bit length, its first and last twelve bytes in hex, and the SHA-256 of its
big-endian bytes — a digest of the computed integer, not of any file.
