---
name: theory/models_computation/L20_dk_exactly_regular/evidence/verify
desc: |
  Verification lane for L20: refutation_review_2/, the graded fresh-context
  refutation-charge review of the statement as frozen on 2026-10-07 (verdict
  refutation-failed; grade PASS), which the claim's tier 1 cites;
  refutation_review/, the graded review of 2026-09-18, which warrants no tier
  for the repaired statement; and the second-route harness of an earlier
  round whose report and grade are not retained (a DFA rebuild, the odd-k
  minimal table, the M_c census; run.py, exit 0 = all legs green).
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T22:08:35Z
---

# theory/models_computation/L20_dk_exactly_regular/evidence/verify

[[theory/models_computation/L20_dk_exactly_regular/evidence/_index|..]]

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/dk_lib.py|dk_lib.py]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/l20_check.py|l20_check.py]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review/_index|refutation_review/]]: Refutation-charge whole-claim review of L20 as of 2026-09-18: the
reviewer's report (verdict refutation-failed; eight findings, none a
counterexample or an unproved load-bearing step) with two runnable legs
and seven planted controls, and the separate grader's grade (PASS; the
tier-1 acceptance, no premise condition) with the grader's own check,
both by fresh-context sessions identified by role and model; tier 1 for
the statement before its 2026-10-07 repair only.

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/_index|refutation_review_2/]]: Second refutation-charge whole-claim review of L20, on the statement as
frozen on 2026-10-07 after its repair: the reviewer's report (fresh-context,
Opus 5.5; verdict refutation-failed; two minor proof-wording findings) with
its leg and output, and the separate grader's grade (fresh-context, Opus
5.5; PASS, tier 1, no premise condition) with its own check; the record
L20's tier 1 cites.

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/run.py|run.py]]: ...

***

The verification lane for L20. `refutation_review_2/` is the record
of the graded fresh-context refutation-charge review of the whole statement,
proof and author evidence as frozen on 2026-10-07, after the statement's
repair that day: verdict refutation-failed, grade PASS, the tier-1 acceptance
the card cites; its filing page names the subject by date and paths, states
the filing facts and the reviewer's disclosed exposure with the grade's
ruling (immaterial), identifies the reviewer and the grader by role and
model, and gives the rerun line of each leg. `refutation_review/` is the
record of the graded fresh-context refutation-charge review of the whole
statement, proof and author evidence as they stood on 2026-09-18: verdict
refutation-failed, grade PASS, the tier-1 acceptance of the statement before
its 2026-10-07 repair, which warrants no tier for the current statement; its
filing page names the subject by date and paths, quotes the verdict and the
grade, identifies the reviewer and the grader by role and model, records the
dependency reading (`depends_on` empty, no premise consumed), gives the rerun
line of each leg and control, and states which reviewed bytes the acceptance
covers. The three files beside them are the second-route harness of an
earlier fresh-context round, described below; no report or grade of that
round is retained, so the harness is a runnable reviewer leg and warrants no
tier by itself.

**Provenance.** `dk_lib.py` and `l20_check.py` were written by the
fresh-context verifier of the regularity band from the L20 statement
text alone, completed
before any author surface -- _proof.md, evidence code, or outputs --
was opened, and are committed here verbatim. The comparator is a
genuinely third semantics: a boolean geq-flag automaton, against the
page evidence's relation-state form and the proof page's recorded
ceil-halving form. Because minimal complete DFAs are unique up to
isomorphism, the exact agreement of minimal counts from raw machines
that differ (262,148 vs 262,154 states at k = 18 before
minimization) is strong corroboration.

**What it re-establishes.** Leg E: even-k minimal counts 5, 7, 10,
25, 38, 75, 118, 352, 645 exactly. Leg O: the odd-k minimal table
(k = 1..17), whose non-Beatty levels exactly repeat the k-1 size --
the automaton-side corroboration of
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]'s
dip-level law quoted on both Standings. Leg X: DFA against a
definitional orbit oracle, exhaustive per k. Leg S: the verifier's
own threshold-straddling sweep. Leg M: max M_c = 1 for all k <= 18
including odd (the statement claims even k only -- the extension
holds). Leg H: the hand-derived k = 2 five-state machine.

**Running it.** `python3 run.py` (~8 s; exit 0 = green). The wrapper
runs the preserved checker in a scratch cwd; the checker carries its
own exit discipline and mutation modes (`--mutate thresh|cmp|enc`,
all caught in the verification round).
