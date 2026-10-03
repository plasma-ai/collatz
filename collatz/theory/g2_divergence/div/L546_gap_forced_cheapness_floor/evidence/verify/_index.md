---
name: theory/g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/verify
desc: |
  Independent second-route attack on the complete L546 returned-window row.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/verify

[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/_index|..]]

[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen on
2026-07-27.  The checker itself is unedited; only this claim-local index and
path provide its durable corpus home.  The source text of 2026-07-27 is not in
the repository's history.  The reviewed pages as they stood on that date are
preserved as plain files under `../assets/frozen_subject/`: `_index.md.txt`,
`_proof.md.txt`, `evidence__index.md.txt`, `evidence_main.py.txt` and the
evidence helper `evidence_util_excess_identity.py.txt`, each mapped to its
original path in `provenance.json` there.

**Disposition.** The verifier verdict is refutation-failed and the report
passed; L546 remains tier 0 because clause (c) consumes tier-0 L341(iv)/(vi).

**Running it.** From this directory run `python main.py --quick`,
`python main.py`, and the level-23 census `python main.py --full`.  The
script uses exact integer or rational arithmetic on every verdict-bearing
comparison, states its finite domain at runtime, and exits nonzero on a
detected falsifier.
