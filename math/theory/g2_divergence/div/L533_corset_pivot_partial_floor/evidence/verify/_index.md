---
name: theory/g2_divergence/div/L533_corset_pivot_partial_floor/evidence/verify
desc: |
  Independent second-route attack on the complete L533 corset-pivot row.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L533_corset_pivot_partial_floor/evidence/verify

[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/evidence/_index|..]]

[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen on
2026-07-27.  The checker itself is unedited; only this claim-local index and
path provide its durable corpus home.  The source text of 2026-07-27 is not in
the repository's history.  The reviewed pages as they stood on that date are
preserved as plain files under `../assets/frozen_subject/`: `_index.md.txt`,
`_proof.md.txt`, `evidence__index.md.txt` and `evidence_main.py.txt`, each
mapped to its original path in `provenance.json` there.

**Disposition.** The verifier verdict is refutation-failed and the report
passed; the consumed premises L343(a) and L343(c) stood at tier 1 at that
filing by the same filing's preceding grade (the adopted leg independently
re-derives L343(b)'s exact constant), so the whole row held at tier 1 then;
L343, L533 and L547 read tier 0 in the live ledger.

**Running it.** From this directory run `python main.py --quick` and
`python main.py`.  The script uses exact integer or rational arithmetic on
every verdict-bearing comparison, states its finite domain at runtime, and
exits nonzero on a detected falsifier.
