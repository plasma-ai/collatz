---
name: theory/g2_divergence/div/L534_corset_pivot_enemy_form/evidence/verify
desc: |
  Independent second-route attack on the complete L534 enemy-form row.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L534_corset_pivot_enemy_form/evidence/verify

[[theory/g2_divergence/div/L534_corset_pivot_enemy_form/evidence/_index|..]]

[[theory/g2_divergence/div/L534_corset_pivot_enemy_form/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen at commit
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.  The checker itself is unedited;
only this claim-local index and path provide its durable corpus home.  Revision
`ad19553d879e3e6fa09c922a75dd2da959ef9a69` is not in the repository's history.
The reviewed pages at it are preserved as plain files under
`../assets/frozen_subject_ad19553d/`: `_index.md.txt`, `_proof.md.txt`,
`evidence__index.md.txt` and `evidence_main.py.txt`, each mapped to its original
path in `provenance.json` there.

**Disposition.** The verifier verdict is refutation-failed and the report
passed; the consumed premises L343 and L533(a) stand at tier 1 by the same
filing's preceding grades, so the whole row holds at tier 1.

**Running it.** From this directory run `python main.py --quick` and
`python main.py`.  The script uses exact integer or rational arithmetic on
every verdict-bearing comparison, states its finite domain at runtime, and
exits nonzero on a detected falsifier.
