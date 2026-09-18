---
name: theory/models_computation/L497_m3_survival_growth_floor/evidence/verify
desc: |
  Independent verification records for L497: refutation_review_c031baa02/
  holds the graded fresh-context refutation-charge review of the whole
  claim at c031baa02 (verdict refutation-failed; grade PASS, tier 1 in
  force in the order L47, L48, L498, L497), the record L497's tier 1
  cites; beside it, the earlier second-route checker iv_l437.py with
  iv_survival.py and N_counts.json, a leg without a report or grade
  (run.py; exit 0 = all legs pass, ~5 s).
tags: []
sources: []
created: 2026-07-23T18:20:00Z
updated: 2026-09-18T08:06:15Z
---

# theory/models_computation/L497_m3_survival_growth_floor/evidence/verify

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/_index|..]]

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/N_counts.json|N_counts.json]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/iv_l437.py|iv_l437.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/iv_survival.py|iv_survival.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/_index|refutation_review_c031baa02/]]: Independent refutation-charge whole-claim review of L497 at c031baa02
from a frozen extraction: the reviewer's report (verdict
refutation-failed; five findings, none a counterexample or an unproved
load-bearing step) with eight scripts, a planted-controls runner and
eighteen mutants (fifteen trip the author evidence, three equivalent
edits stay green), and the separate grader's grade (PASS; tier 1 once
L47 and L498 stand at tier 1, met at this landing in the order L47, L48,
L498, L497).

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/run.py|run.py]]: ...

***

**Records.** `refutation_review_c031baa02/` is the record of the graded
fresh-context refutation-charge review of the whole statement, proof and
author evidence as they stood at `c031baa02`: verdict refutation-failed,
grade PASS with tier 1 asserted on the condition that L47 and L498 stand
at tier 1 first, met at its landing in the order L47, L48, L498, L497.
Its filing page names the subject revision and paths, quotes the verdict
and the grade, identifies the reviewer and the grader by role and model,
records the extraction's exposure of card-body sections and the grader's
ruling that it was immaterial, the dependency rows as the report read
them and as the live ledger reads them at filing, the rerun line and exit
code of each leg, and the eighteen planted mutants filed as diffs with
their reconstruction. The reviewed text is the current text of the
statement field, `_proof.md` and `evidence/main.py`, and of
`evidence/_index.md` apart from its `verify/` row, regenerated at that
landing from this page's desc. The files beside it (`iv_l437.py`,
`iv_survival.py`, `N_counts.json`, `run.py`) are the earlier second-route
checker described below, which that review's read set excluded; it is a
leg without a report or grade and confers no tier.

**Provenance.** `iv_l437.py` was written by the fresh-context
verifier of the survival family from the L497 statement text alone
and is committed here with two filing-time repairs required by the
self-containment law -- the verifier's machine-local staging path
replaced by `tempfile.gettempdir()` (in both committed scripts) and
a runtime-memory reference dropped from `iv_survival.py`'s
docstring; the verification logic is byte-untouched. Frozen as
repaired before any author surface was opened. Its legs:
window-equals-block with interiority and the
superset claim for m in {3, 5} at L in {3, 5, 8, 13} to j <= 1500
plus spot checks at the certificate lengths L = 512/256; colsum
monotonicity in the excess (including a naive-recomputation diff);
the small-L floor formula against cached counts; the from-scratch
recomputation of B(3,512) and B(5,256) with the threshold
inequalities B(3,512) 10^512 > 19^512 and B(5,256) 50^256 > 99^256;
the final floors at every k <= 600/700; the exponent algebra; and a
planted-mutation leg (a lax excess floor must be caught).

**Inputs.** `N_counts.json` is the verifier's own DP survival counts
N3, N5 for k <= 700,
produced by the also-committed `iv_survival.py` (its `dp_N`; the
file is the verifier's word-side implementation)
-- so the floor comparison is against counts the page's author never
touched. `run.py` regenerates the cache from `iv_survival.dp_N` if
it is ever missing.

**Preserved labels.** The preserved checker's internal `L437` labels are the
ledger id this claim carried when the checker was written (now `L497`), and
the `L432`/`L433`/`L438` labels in the preserved `iv_survival.py` header are
the ids its statement sources then carried (now `L492`/`L493`/`L498`); the
checks themselves are never edited under the verify-leg law of
`wiki/anatomy.md`, so the labels and the checker filenames are preserved
rather than rewritten.

**Running it.** `python3 run.py` (~5 s; exact bigint arithmetic;
exit 0 = green). The runner stages the cache into a temporary
directory so the checker's `B_values.json` byproduct never lands in
the tree.
