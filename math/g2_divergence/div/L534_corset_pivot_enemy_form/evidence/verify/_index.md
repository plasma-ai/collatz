---
name: g2_divergence/div/L534_corset_pivot_enemy_form/evidence/verify
desc: |
  Independent second-route attack on the complete L534 enemy-form row.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-07-27T15:17:25Z
---

# g2_divergence/div/L534_corset_pivot_enemy_form/evidence/verify

[[g2_divergence/div/L534_corset_pivot_enemy_form/evidence/_index|..]]

[[g2_divergence/div/L534_corset_pivot_enemy_form/evidence/verify/main.py|main.py]]:
The exact hover constant, threshold formula, every-fixed-slope partition,
contrapositive cap, closing comparison, and capacity-fence identity, with
live negative controls.

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen at commit
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.  The checker itself is unedited;
only this claim-local index and path provide its durable corpus home.

**Disposition.** The verifier verdict is refutation-failed and the report
passed; the consumed premises L343 and L533(a) stand at tier 1 by the same
filing's preceding grades, so the whole row holds at tier 1.

**Running it.** From this directory run `python main.py --quick` and
`python main.py`.  The script uses exact integer or rational arithmetic on
every verdict-bearing comparison, states its finite domain at runtime, and
exits nonzero on a detected falsifier.
