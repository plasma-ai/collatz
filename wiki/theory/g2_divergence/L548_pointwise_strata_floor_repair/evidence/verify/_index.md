---
name: theory/g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify
desc: |
  Independent second-route attack on the complete L548 NPT/BTF/K-TAIL/DIV/F1 package.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-10-07T22:39:47Z
---

# theory/g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify

[[theory/g2_divergence/L548_pointwise_strata_floor_repair/evidence/_index|..]]

[[theory/g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen as it stood
on 2026-07-27.  The checker itself is unedited; only this claim-local index and
path provide its durable corpus home.  The text of that date is not in the
repository's history.  The reviewed pages of that date are preserved as plain
files under `../assets/frozen_subject/`: `_index.md.txt`, `_proof.md.txt`,
`evidence__index.md.txt` and `evidence_main.py.txt`, each mapped to its original
path in `provenance.json` there.

**Disposition.** The verifier verdict is refutation-failed and the report found
no consumed premises.  The commissioning filing described a promotion of L548
to tier 1, but neither the verifier's report nor a grade by a separate grader
is retained in this tree, so the promotion is not retained and the row stands
at tier 0.

**Running it.** From this directory run `python main.py --quick`,
`python main.py`, and the mutation demonstration `python main.py --falsify`.
The script uses exact integer or rational arithmetic on every verdict-bearing
comparison, states its finite domain at runtime, and exits nonzero on a
detected falsifier.
