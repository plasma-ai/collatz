---
name: theory/models_computation/L68_congruence_covering_partition/evidence/verify
desc: |
  Verification material for L68: the earlier fresh-context reviewer
  harness (a leg without a report, no tier); the graded review at
  4b32b39b7 that refuted the piece clause as stated (PASS, no tier); and
  the fresh blind review of the repaired statement at 5d7790ed9
  (refutation-failed; PASS, tier 1 asserted), each with the reviewer's
  legs, its probes or controls as diffs and the grader's recount. The
  wrapper re-runs the four harness legs against the pinned record
  exactly; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T21:05:00Z
updated: 2026-09-19T03:31:31Z
---

# theory/models_computation/L68_congruence_covering_partition/evidence/verify

[[theory/models_computation/L68_congruence_covering_partition/evidence/_index|..]]

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/aut.py|aut.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/expected_l68d.json|expected_l68d.json]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/expected_layer2.json|expected_layer2.json]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/expected_main.json|expected_main.json]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/expected_mutation.json|expected_mutation.json]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/l68.py|l68.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/l68d.py|l68d.py]]: ...

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_4b32b39b7/_index|refutation_review_4b32b39b7/]]: Independent refutation-charge whole-claim review of L68 at subject
revision 4b32b39b7: the reviewer's report with its runnable legs, saved
outputs and nine mutation probes filed as diffs, and the separate
grader's grade (PASS, no tier asserted) with its recount and rerun
transcript, both by fresh-context sessions identified by role and model;
the reviewed text is this record's subject; the clause was repaired
after this review and reviewed afresh at refutation_review_5d7790ed9/
(tier 1).

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review_5d7790ed9/_index|refutation_review_5d7790ed9/]]: Independent refutation-charge whole-claim review of L68 at subject
revision 5d7790ed9, the statement as repaired after 4b32b39b7: the
reviewer's report (verdict refutation-failed; seven findings, none
load-bearing) with its leg and ten planted controls filed as diffs, and
the separate grader's grade (PASS; tier 1 asserted, the acceptance L68's
tier 1 cites; no tier 2) with its recount; both by fresh-context
sessions named by role and model; one disclosed exposure ruled
immaterial.

[[theory/models_computation/L68_congruence_covering_partition/evidence/verify/run.py|run.py]]: ...

***

**Standing of this folder.** `refutation_review_4b32b39b7/` is the record of
the graded fresh-context refutation-charge review of the whole statement,
proof and author evidence as they stood at `4b32b39b7`: the reviewer's report
(verdict refuted-as-stated on the (3, -1) piece-inventory clause -- 1,755
counts the (level, class) pairs with d < 0, rho_j < 0 and U >= 1, of which
only 48 have a member of the class in [1, U]; exact witness level 3, class
5 mod 8, U = 4 -- with every other clause surviving and seven findings), the
separate grader's grade (PASS; no tier asserted, a PASS on a refutation
conferring none), the reviewer's runnable legs with their saved outputs, nine
mutation probes filed as diffs with the runner, and the grader's recount.
Its filing page names the subject revision and paths, quotes the verdict and
the grade, identifies the reviewer and the grader by role and model, records
the dependency rows as read and as live, gives the rerun line and exit code
of each leg, states that the reviewed statement and proof stood unrepaired
at that filing (the grade's repair sketch, since made as the card's Standing
records), records the preparer's removals as independence facts, and lists
the filing edits. `refutation_review_5d7790ed9/` is the record of the fresh
blind refutation-charge review of the repaired statement, proof and author
evidence at `5d7790ed9`: the reviewer's report (verdict refutation-failed;
thirteen attacks; seven findings, none load-bearing, Findings 1 and 2
standing as reviewed), the separate grader's grade (PASS; tier 1 asserted,
the acceptance the card's tier 1 cites), the reviewer's leg and
planted-controls runner with their transcripts, the ten controls as diffs
beside the reviewer's recorded outcomes, and the grader's recount with its
transcripts. Its filing page names the subject revision and paths, quotes
the verdict and the grade, identifies the reviewer and the grader by role
and model, records the dependency rows as read and as live, the disclosed
exposure with the grader's materiality ruling (immaterial, by the content
test), the grade's six conditions and how each is met, the rerun line,
interpreter and exit code of each leg, and the filing edits. The card
records tier 1 citing that grade and report and asserts none of its own; the
repaired statement is the current text. The other files here are the harness
of an earlier fresh-context adversarial review of L68 of which no report and
no grade are retained: a leg without a report, which confers no tier; its
layer-2 leg pins the same 1,755 figure under the same U >= 1 predicate.

**Provenance.** `l68.py` (three independent routes: alive-class
tree expansion carrying exact (a, rho, T^j(rep)); a definitional
first-dip oracle by direct orbit simulation; a pure
(level, odd-count) lattice DP), `l68d.py` (full-level DP-vs-tree
diff and the k = 16 sign-extension attack), and `aut.py` (the
verifier's exact automata toolkit: Hopcroft, Moore,
canonicalization) were written by the fresh-context verifier of
the spectral band from the L68 statement and _proof.md prose alone —
no author evidence code read before freezing. They are committed
here verbatim: `aut.py`
and `l68d.py`
match the verification's freeze record; `l68.py`
as recorded at harvest handoff. These are the
two legs that produced the refutation witnesses behind this
claim's repair — preserved as permanent machinery, alongside the
author evidence's re-authored versions of the same checks.

**What it re-establishes.** The affine identity on every alive
class (rep <= 2^12); partition P1/P2 by tree-vs-oracle agreement on
all residues (k <= 10, all rigs) with exact P2 arithmetic;
staircase P3 on exact powers; N3(k) to k = 40 and N5 to k = 12 by
the class-free lattice DP; minimal ND_k sizes to k = 22 by the
verifier's own Hopcroft (vs the authors' suffix hash-consing); the
layer-2 all-class threshold sweep (b = +1 rho >= 0, first-dip lo
bound with max exactly 1, the (3,-1) piece inventory to j = 12 under
the U >= 1 predicate -- 1,755 entries, the count whose gloss the graded
review at `4b32b39b7` refuted, 1,707 of them having no dipping member);
the sign-comparison legs with the pinned witnesses — numeric counts
match while G_partition_map_equal and X_map_equal_k16 are FALSE
exactly as the repaired statement records (the set-system
difference: 1 mod 4, ND_2 {'11'} vs {'10'}, diffs 2/4/2048 at
k = 2/3/12, first-diff table at k = 16); and both mutation probes
(corrupted drift, corrupted rho sign). The pinned records
(`expected_*.json`) are the verifier's own result files; the
wrapper demands exact equality, so every witness value is part of
the gate.

**Running it.** `python3 run.py` (~8 s; exact integer arithmetic in
every verdict; exit 0 = green). The preserved scripts print one JSON
object per leg and carry no exit discipline of their own, so the
wrapper runs each leg in a scratch cwd and fails unless the output
equals the pinned record.
