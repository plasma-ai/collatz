---
name: theory/g2_divergence/L557_any_defect_pointwise_identity/evidence/verify
desc: |
  Independent second-route attack on the complete L557 any-defect identity row.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-10-07T22:41:10Z
---

# theory/g2_divergence/L557_any_defect_pointwise_identity/evidence/verify

[[theory/g2_divergence/L557_any_defect_pointwise_identity/evidence/_index|..]]

[[theory/g2_divergence/L557_any_defect_pointwise_identity/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen as it stood
on 2026-07-27.  The checker itself is unedited; only this claim-local index and
path provide its durable corpus home.  The text of that date is not in the
repository's history.  The reviewed pages of that date are preserved as plain
files under `../assets/frozen_subject/`: `_index.md.txt`, `_proof.md.txt`,
`evidence__index.md.txt` and `evidence_main.py.txt`, each mapped to its original
path in `provenance.json` there.

**Disposition.** The verifier verdict is refutation-failed; after L548 is
promoted first, the report passes clause (e) and the commissioning filing
promotes L557 to tier 1.  That promotion is not in force: the reviewer's
report and a separate grader's record are not retained, and L548 itself
reads tier 0, so L557 reads tier 0 in the live ledger (see the claim card's
standing paragraph).

**Running it.** From this directory run `python main.py --quick`,
`python main.py`, and `python main.py --quick --selftest`.  The script uses
exact integer or rational arithmetic on every verdict-bearing comparison,
states its finite domain at runtime, and exits nonzero on a detected
falsifier.
