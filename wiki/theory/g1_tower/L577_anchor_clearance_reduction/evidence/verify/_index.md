---
name: theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify
desc: |
  L577's verification lane: refutation_review/ holds the retained
  record of the independent pass on the repaired statement (report with
  verdict refutation-failed, the reviewer's disjoint leg, the independent
  grade of 2026-12-05, which is void, the countersign, the void
  author-node grade and the read-set ruling); main.py with its README is
  the keeper harness of the earlier pre-repair pass, whose verdict on the
  then-statement was refuted-as-stated, and not this row's record.
tags: []
sources: []
created: 2026-07-29T23:30:00Z
updated: 2026-12-05T03:46:38Z
---

# theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/_index|..]]

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/README|README]]: Run sheet for the independent L577 attack harness: the exact rerun
command, the harness's structural disjointness from the author's
route (anchor-to-anchor batch map, direct all-pairs future maxima,
explicit 1 <-> 2 tail), the mandatory saturation skeletons, and the
per-leg mutation and quantifier controls with their failing inputs.

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/main.py|main.py]]: ...

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review/_index|refutation_review/]]: The retained record of L577's independent review as of
2026-07-30T09:20:52Z: the reviewer's report on the five-row batch
(L577 first; verdict refutation-failed), its disjoint leg and run
sheet; the independent grade of 2026-12-05, void, with the grader's
program; the countersign (ASSERTED), no grade under the tier law; the
author's node's grade, void; the pre-repair report; and an earlier
ruling that the read-set exposure was immaterial, which the grade
contradicts. No tier is warranted.

***

The verification lane for L577. `refutation_review/` is the
record of the independent pass on the repaired statement as of 2026-07-30;
its filing page names the paths read, quotes the verdict, the grade of
2026-12-05 and the earlier judgments, identifies the reviewer and the graders
by role, gives the rerun lines of the reviewer's leg `l577_disjoint.py` and of
the grader's program, and records the dependency rows as the report read them
and as the live ledger reads them now. The grade is void and the record
warrants no tier. `main.py` and
`README.md` beside it are the keeper harness delivered by the earlier pass on
the PRE-repair statement (pinned on 2026-07-29; its report is
filed as `refutation_review/pre_repair_report.md`), whose verdict on
the then-statement was refuted-as-stated on the exclusive carry/reset clause;
the pass of record also reran this keeper at the pin with its advertised
counts. It checks the same finite identities on an anchor-jump route and
warrants nothing by itself for the current row.

Exact rerun of the keeper from the repository root:

```sh
python3 wiki/theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/main.py \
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
