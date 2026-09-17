---
name: theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/verify
desc: |
  Adopted independent keeper legs from the fresh-context whole-row
  verification of L559: raw-chain forward re-verification with an
  affine-fold hop engine, exact threshold/minimum recomputation, and
  a separate algebra plus non-fixture DFS attack. The clean report
  verdict is refutation-failed and warrants tier 1.
tags: []
sources: []
created: 2026-07-27T19:29:21Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/verify

[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/_index|..]]

[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/verify/common.py|common.py]]: ...

[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/verify/l559_dump_chains.py|l559_dump_chains.py]]: ...

[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/verify/l559_leg_b_forward.py|l559_leg_b_forward.py]]: ...

[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/verify/l559_leg_c_algebra.py|l559_leg_c_algebra.py]]: ...

[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/verify/run_all.sh|run_all.sh]]: ...

***

**Provenance.** The verifier legs and `common.py` are adopted byte-for-byte
from the isolated fresh-context verify channel
`presail.collatz.wallb.verify_l558_l559`, which was commissioned to refute the
whole displayed L559 row frozen at pin `01b669694c250c06132d1b711d38ec3e5dae0a18` and read committed bytes only.
The labeled author-route dump has only its input path adapted from the frozen
artifact tree to this claim's local `../main.py`; the runner is adapted to the
corpus home and clears generated data before every run. Revision
`01b669694c250c06132d1b711d38ec3e5dae0a18` is not in the repository's history.
The reviewed pages at it are preserved as plain files under
`../assets/frozen_subject_01b66969/`: `_index.md.txt`, `_proof.md.txt`,
`evidence__index.md.txt`, `evidence_main.py.txt`, `leads__index.md.txt` and
`leads_fixed_threshold_r_extension__index.md.txt`, each mapped to its original
path in `provenance.json` there.

**Disposition.** The whole-statement verdict is **refutation-failed** and the
report contract was graded complete. `depends_on` is empty, so clause (e)
passes. The filing promotes L559 to tier 1.

**Why this is a second route.** The author evidence constructs chains
backwards with mod-9 steering and X4 bumps and then checks them by direct
iteration. The labeled dump exposes only the resulting integers. Leg B treats
those integers as raw data, folds each horizon hop in one affine division, and
recomputes every validity minimum without constructor logic. Leg C attacks the
endpoint algebra on arbitrary exact-rational samples and builds independent
non-fixture shallow chains with a plain randomized DFS that uses neither the
author's steering nor bump schedule.

**Running it.** From the repository root:

```sh
bash collatz/theory/wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/verify/run_all.sh
```

The RNG seed is fixed and selects test points only; verdict arithmetic is
integer or `Fraction`. Exit 0 means the finite keeper legs passed. It does not
prove any all-threshold chain supply, which the statement explicitly disclaims.
