---
name: theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/evidence/verify
desc: |
  Adopted independent keeper legs from the fresh-context whole-row
  verification of L558: affine-fold family reproduction, empirical
  extraction of the JUMP_X1 fibers, and hostile-candidate attacks on
  every cone row. The report verdict is refutation-failed, but its
  current dependency reading fails on tier-0 L198; tier stays 0.
tags: []
sources: []
created: 2026-07-27T19:29:21Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/evidence/verify

[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/evidence/_index|..]]

[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/evidence/verify/common.py|common.py]]: ...

[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/evidence/verify/l558_leg_a_families.py|l558_leg_a_families.py]]: ...

[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/evidence/verify/l558_leg_b_fibers.py|l558_leg_b_fibers.py]]: ...

[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/evidence/verify/l558_leg_c_cone.py|l558_leg_c_cone.py]]: ...

[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/evidence/verify/run_all.sh|run_all.sh]]: ...

***

**Provenance.** The Python legs are adopted byte-for-byte from the isolated
fresh-context verify channel `presail.collatz.wallb.verify_l558_l559`, which
was commissioned to refute the whole displayed L558 row frozen at pin
`01b669694c250c06132d1b711d38ec3e5dae0a18` and read committed bytes only. The runner is adapted only to execute
the adopted legs from this corpus home. Revision
`01b669694c250c06132d1b711d38ec3e5dae0a18` is not in the repository's history.
The reviewed pages at it are preserved as plain files under
`../assets/frozen_subject_01b66969/`: `_index.md.txt`, `_proof.md.txt`,
`evidence__index.md.txt`, `evidence_main.py.txt` and the committed evidence
output `evidence_output_l558_evidence.json.txt`, each mapped to its original
path in `provenance.json` there.

**Disposition.** The whole-statement verdict is **refutation-failed**. The
report's dependency clause is dual: parts (i)--(ii) are self-contained, while
part (iii) consumes L199 (tier 1) and L198 (tier 0). The live reading therefore
fails clause (e) and warrants no tier lift; the pending reading would pass only
if L198 reached tier 1 with its statement unchanged. This directory records
the attacks, not a promotion.

**Why this is a second route.** The author evidence forward-simulates the
shared shortcut map while generating members by parameter. Leg A instead
extracts words by residue tracking, folds the endpoint in one exact affine
division, and also enumerates raw starts in the opposite direction. Leg B
groups observed vectors before comparing them with the claimed classes. Leg C
uses exact rational brackets and hostile coefficient choices to try to violate
each necessary row, including the essential `B1 = 0` condition.

**Running it.** From the repository root:

```sh
bash collatz/theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/evidence/verify/run_all.sh
```

All verdict-bearing arithmetic is integer or `Fraction`; the fixed finite
ranges are printed by the legs. Exit 0 means those finite attacks passed. It
does not prove the universal clauses, which rest on `../../_proof.md`, and it
does not alter the dependency grade.
