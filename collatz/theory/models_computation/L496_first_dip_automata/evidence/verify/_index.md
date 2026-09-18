---
name: theory/models_computation/L496_first_dip_automata/evidence/verify
desc: |
  Independent verification records for L496: refutation_review_4b32b39b7/,
  the record of the graded fresh-context refutation-charge review at
  4b32b39b7 (verdict refutation-failed; grade PASS, tier 1 in force),
  which the claim's tier 1 cites; and the second-route checker of an
  earlier fresh-context pass (aut.py, l436.py, run.py, with its provenance
  below), a leg without a report or grade, outside the graded subject,
  which confers no tier.
tags: []
sources: []
created: 2026-07-23T22:35:47Z
updated: 2026-09-18T21:05:00Z
---

# theory/models_computation/L496_first_dip_automata/evidence/verify

[[theory/models_computation/L496_first_dip_automata/evidence/_index|..]]

[[theory/models_computation/L496_first_dip_automata/evidence/verify/aut.py|aut.py]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/l436.py|l436.py]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review_4b32b39b7/_index|refutation_review_4b32b39b7/]]: Refutation-charge whole-claim review of L496 at 4b32b39b7: the reviewer's
report (verdict refutation-failed; seven low-severity findings, none
load-bearing) with five runnable legs and seven planted controls, and the
separate grader's grade (PASS; the tier-1 acceptance, conditional on L21,
L497 and L498 standing at tier 1 at filing) with the grader's own
derivations, both by fresh-context sessions identified by role and model;
the record L496's tier 1 cites.

[[theory/models_computation/L496_first_dip_automata/evidence/verify/run.py|run.py]]: ...

***

**Standing of this folder.** `refutation_review_4b32b39b7/` is the record of
the graded fresh-context refutation-charge review of the whole statement,
proof and author evidence as they stood at `4b32b39b7`: the reviewer's report
(verdict refutation-failed; seven low-severity findings, none load-bearing),
the separate grader's grade (PASS; tier 1 asserted for L496 at that revision,
conditional on L21, L497 and L498 standing at tier 1 without a stale mark at
filing, which they do), the reviewer's five runnable legs with their outputs,
and seven planted controls filed as diffs with their outputs. Its filing page
names the subject revision and paths, quotes the verdict and the grade with
its conditions, identifies the reviewer and the grader by role and model,
records the dependency rows as read and as live, gives the rerun line and exit
code of each leg and the controls' reconstruction line, and states the filing
edits. The claim's tier 1 cites that record. `aut.py`, `l436.py` and `run.py`
are the second-route checker of an earlier fresh-context pass of which no
report and no grade are retained: a leg without a report, outside the graded
subject, which confers no tier.

**Provenance.** `l436.py` was written by the fresh-context verifier
of the spectral band from the L496 statement and _proof.md prose alone,
preserved
before the author evidence code or outputs were opened, and is
committed here verbatim, together with the same verifier's automaton
toolkit `aut.py`. Its three
construction routes never share the author pipeline's product
order: route D builds one lazy trie/derivative automaton per
(rig, j) from per-class interval rows with the subtraction done at
the arithmetic level, route B intersects its own dip-within
automata, route E takes a running-union event difference — and the
three minimal automata are checked pairwise isomorphic before any
size is compared to the statement tables. The Myhill-Nerode leg
(full mode) certifies minimality algorithm-independently:
per-state representative words plus distinguishing extensions,
verified pairwise against a pure orbit-simulation oracle
(160,461 + 5,886 + 5,151 pairs at 567/109/102 states).

**Preserved labels.** The preserved checker's internal `L436` labels
are the ledger id this claim carried when the checker was written
(now `L496`); its docstring's statement path
`L436_first_dip_automata/` is that era's directory name for what is
now `L496_first_dip_automata/`. The labels, the path, and the
checker filenames are preserved as written and explained here
rather than rewritten; provenance is the origin commit and the
diff history against it — no hashes, no seals.

**Running it.** `python3 run.py` (~5 minutes; exact integer
arithmetic throughout): runs the preserved checker with `--quick`,
which still builds the FULL statement range (j <= 18, 18, 12) plus
the push levels (19, 20 at m = 3; 13, 14 at m = 5), and gates on
every boolean flag with the horizon-push pattern and the
member-level h reading asserted false by whitelist. Running
`python3 l436.py` bare in a scratch directory adds the
Myhill-Nerode certificate leg (substantially longer).
