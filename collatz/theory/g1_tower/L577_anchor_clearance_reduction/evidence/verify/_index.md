---
name: theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify
desc: |
  L577's verification lane: refutation_review_3b0c8dd0/ holds the
  retained record of the independent pass on the repaired statement
  (report with verdict refutation-failed, the reviewer's disjoint leg,
  the parent node's non-author grader's countersign as the grade, the
  void author-node grade); main.py with its README is the keeper harness
  of the earlier pre-repair pass, whose verdict on the then-statement was
  refuted-as-stated, and not this row's record.
tags: []
sources: []
created: 2026-07-29T23:30:00Z
updated: 2026-09-19T01:07:53Z
---

# theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/_index|..]]

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/README|README]]: Run sheet for the independent L577 attack harness: the exact rerun
command, the harness's structural disjointness from the author's
route (anchor-to-anchor batch map, direct all-pairs future maxima,
explicit 1 <-> 2 tail), the mandatory saturation skeletons, and the
per-leg mutation and quantifier controls with their failing inputs.

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/main.py|main.py]]: ...

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review_3b0c8dd0/_index|refutation_review_3b0c8dd0/]]: The retained record of L577's independent verification at subject
revision 3b0c8dd0, from git history: the reviewer's report on the
five-row batch (L577 first; verdict refutation-failed, no tier asserted)
with its disjoint L577 leg and run sheet, the parent node's non-author
grader's countersign as the grade (ASSERTED), the author's node's own
grade recorded as void, the pre-repair report beside the keeper harness,
and a fresh-context grader's ruling that the read-set exposure was
immaterial.

***

The verification lane for L577. `refutation_review_3b0c8dd0/` is the
record of the independent pass on the repaired statement at subject
revision `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`; its filing page names
the paths read, quotes the verdict and the countersign, identifies the
reviewer and the grader by role, gives the rerun line of the reviewer's leg
`l577_disjoint.py`, and records the dependency rows as the report read them
and as the live ledger reads them now. `main.py` and `README.md` beside it
are the keeper harness delivered by the earlier pass on the PRE-repair
statement (pin `a5e5451d0d6605183beb2ce10b43ca6afa5ae0de`; its report is
filed as `refutation_review_3b0c8dd0/pre_repair_report.md`), whose verdict on
the then-statement was refuted-as-stated on the exclusive carry/reset clause;
the pass of record also reran this keeper at the pin with its advertised
counts. It checks the same finite identities on an anchor-jump route and
warrants nothing by itself for the current row.

Exact rerun of the keeper from the repository root:

```sh
python3 collatz/theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/main.py \
  --seed-limit 1500 \
  --hop-cap 20000 \
  --max-threshold 64 \
  --output /tmp/L577_verify_results.json
```

GREEN prints `seeds=1512 times=82378 anchors=22677`, lists all twelve
saturation skeletons 2^N-1, 2^N-3, 2^N-5 for N in {32, 64, 128, 256},
prints every mutation/boundary witness, and ends

```text
PASS all L577 finite identities and fixed-threshold quantifier checks
```

with exit code 0.
