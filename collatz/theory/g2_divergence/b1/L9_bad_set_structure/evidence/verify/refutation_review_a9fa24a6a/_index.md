---
name: theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_a9fa24a6a
desc: |
  Independent refutation-charge whole-claim review of L9 at subject
  revision a9fa24a6a: the reviewer's report (verdict refutation-failed on
  every clause of parts (0) to (d), four precision findings, none
  load-bearing) and the separate grader's grade (PASS, tier 1 asserted),
  both by fresh-context sessions identified by role and model, with the
  reviewer's runnable attack.py; the record that warrants L9's tier 1.
tags: []
sources: []
created: 2026-09-18T04:30:00Z
updated: 2026-09-18T05:17:27Z
---

# theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_a9fa24a6a

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/_index|..]]

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_a9fa24a6a/attack.py|attack.py]]: ...

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_a9fa24a6a/grade|grade]]: Grade of the L9 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence
checks (the whole-card exposure weighed, not disqualifying), the
grader's own re-derivation of (0)(iii), (a) to (d), F3 and F4, reruns
of the author evidence, attack.py and three mutants; grade PASS, tier 1
asserted for L9 at a9fa24a6a, with filing conditions (the record's
home, the floor hypothesis exposed in Standing, optional F1 to F4
repairs).

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_a9fa24a6a/report|report]]: Refutation-charge whole-claim review of L9 at revision a9fa24a6a by a
fresh-context session (Claude Fable 5.1): thirteen attacks -- parts (0)
to (d) re-derived clause by clause, the map bridge computed on 307
fixed-step prefixes not cut at 1 (300 seeded above 2^68), the (d)
union identity on the inhabited 3n-1 cousin, the author evidence rerun
and ten planted mutants -- with the runnable attack.py; verdict
refutation-failed, four precision findings, none load-bearing.

***

**Subject.** L9 at revision `a9fa24a6a`
(`a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`), read from a read-only worktree
of that revision. Paths read: the whole of
`collatz/theory/g2_divergence/b1/L9_bad_set_structure/_index.md` (the
`statement:` field -- parts (0), (a), (b), (c), (d) with the consequence
sentence of (0) and the convention `[map: C, with the T and Syr bridges of
part (0) in-statement]` -- is the subject; the card's other sections were
displayed and are disclosed in the report), `_proof.md`, `evidence/_index.md`
and `evidence/main.py`; the helpers `main.py` imports (`tools/core/harness.py`
lines 1-120, `tools/core/maps.py` lines 25-110, `tools/core/orbits.py` lines
50-100); `wiki/verification.md` and the Tiers section of `wiki/anatomy.md`;
the header and the `| L9 |` row of `collatz/standing.md`, the `| L9 |` row of
`collatz/lemmas.md`, and lines 1-60 of
`collatz/library/barina_2020_convergence_verification/_index.md`, the one
literature premise the proof cites.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) ran thirteen attacks -- parts (0) to (d) re-derived clause by
clause, the map bridge and its dip agreement computed on 307 fixed-step
prefixes not cut at 1 (300 random seeds in [2^68, 2^90] and the boundary
values 2^68 - 1, 2^68, 2^68 + 1, 2^71 among them), the Syr bridge on odd
prefixes, the (d) equivalence and predecessor-tree union identity on the
inhabited 3n-1 cousin to 30000 by forward hitting, the author evidence rerun
in both modes and ten planted mutants of `main.py` -- and returned
**refutation-failed**: "The statement is correct as written, with the floor
`V = 2^68` standing as the declared literature hypothesis; every load-bearing
step of `_proof.md` re-derives; independent computations on 3n+1 above 2^68
and on the inhabited 3n-1 cousin found no counterexample to any clause". Its
four findings are precision items, none load-bearing: F1, the floor clause
"every n <= 2^68 reaches 1 under C" is literally stronger than the source
statement the library card records (strict endpoint, descent semantics),
bridged by two elementary steps not written on the page; F2, "min B > V"
presupposes B nonempty or a convention for the empty minimum; F3, the minima
conjunct of the (0)(iii) evidence leg has no failing input; F4, the four
sub-checks of the cousin structure leg and the closure leg have no failing
input, since (a), (c), (d) hold for every deterministic map. The grader
(separately spawned fresh-context session, Claude Fable 5.1; `grade.md`)
graded the report **PASS** and asserted **tier 1 for L9 at revision
a9fa24a6a**: every contract part is present, the reviewer's disclosed
whole-card exposure was weighed and found not disqualifying (every attack and
finding traces to allowed material), and the grader's own re-derivations of
(0)(iii), (a) to (d) and of F3 and F4 from the code, reruns of the author
evidence and of `attack.py`, and a diff and rerun of three mutants all matched
the report. The grade's conditions are the record's home under
`evidence/verify/` with `attack.py` runnable, the card's `tier: 1` with its
Standing citing the frozen subject, the report, the grade and both roles, the
Standing's continued exposure of the floor hypothesis (next paragraph), and
the optional F1 to F4 clarifications, each dated by revision if made.

**Conditional clause.** Part (b), and hence the `> V` clauses of parts (c) and
(d), are conditional on the in-statement literature hypothesis that every
n <= 2^68 reaches 1 under C (Barina 2020). The review assumed that hypothesis
and did not certify it; the audit warrants the implication, as the contract
allows for a conditional statement, and the card's Standing keeps the
qualification visible. Nothing in the record or the claim asserts B empty.

**Dependency rows.** The report derived the consumed rows from the frozen
statement and proof bytes: none (`depends_on: []`; neither text cites an
`L<n>`). L25, named in the card's Conventions as the cross-filing of the
reach-1 equivalence, is not consumed (the proof is self-contained); Terras
1976 and Everett 1977 appear only as context in the proof's Remark 1; the
Barina 2020 library card is the explicit hypothesis above, a source card with
no tier. At `a9fa24a6a` the report read L9 itself as proved, tier 0, no Lean
declaration. At this filing (`44a692135`) the live ledger reads L9 at tier 1
by this record; L25 reads proved, tier 0, with the Lean declaration
`Collatz.L25.claim`, still not consumed.

**Filing order.** L10 (`depends_on: [L9]`) holds a graded acceptance at the
same revision whose tier 1 takes effect only with L9 at tier at least 1
without a stale mark. L9 is promoted first by this record and L10 second, and
both cards record the order.

**Legs.** `attack.py` is the reviewer's independent code, extracted verbatim
from the report's Appendix: own implementations of C, T and Syr with no
repository import (exact integer arithmetic; a seeded `random.Random` fixes
the 307 seeds of attack A and the odd seeds of attack B), the cousin
computation of attack A8 and the endpoint check A9. It needs only a Python 3
interpreter and reads no file. The reviewer's working copy of the script,
seen at filing, differs from the Appendix text only in a longer module
docstring and two function docstrings; the executable code is the same, and
the Appendix text is what is filed. From the repository root:

```sh
python3 collatz/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_a9fa24a6a/attack.py
```

It prints ten `[ok]` lines and `ALL OK`, exit 0, in about 2 s. The author
evidence the report reran (attack A10) is
`collatz/theory/g2_divergence/b1/L9_bad_set_structure/evidence/main.py`, run
from the repository root as `uv run --no-sync python <path> [--quick]`. At
this filing all three ran from their folders (`attack.py` with Python 3.13;
`main.py --quick` and `main.py` with the repository's `.venv` Python 3.12 and
the repository root on `PYTHONPATH`) and exited 0, `main.py` printing ten
`[ok]` lines and `ALL CHECKS PASS (10 checks)` in each mode. The ten mutants
of attack A11 were one-string scratch copies of the frozen `main.py`; the
Appendix tabulates each replacement and its exit code, and they are not filed.

**What the record covers and does not.** A refutation-charge whole-claim review
of the statement, proof and author evidence as written at `a9fa24a6a`, under
the full report contract: restatement, checklist, three re-derived weakest
steps, the strongest attack, the dependency reading; the computational attacks
are finite searches supporting re-derived proofs and do not certify the
universal clauses. It does not certify the floor hypothesis, which no page of
the corpus re-runs, and it did not read the Barina PDF or the library's
`historical_verification_scope` page (F1 rests on the library card's summary).
The reviewer disclosed that printing the card displayed its Standing and
Roadmap prose, which then described an earlier review with no retained record;
the grader weighed the exposure and found no independence breach. At this
filing `_proof.md` and `evidence/main.py` are unchanged since `a9fa24a6a`
(`git diff a9fa24a6a -- <paths>` empty); `evidence/_index.md` differs from its
reviewed text only in the `verify/` link row that records this filing, and the
card differs from its reviewed text only in the `tier:` field, its Standing and
its Roadmap; the `statement:` field is unchanged.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended; inside the report, the review
worktree is named neutrally instead of by a path outside the repository, and
the scratch path of the attack script is replaced by this folder's
`attack.py`, with the scratch mutant folder replaced by a pointer to the
Appendix table that reproduces its contents. The report's sentences that
place the scripts in scratch and say they are not retained under
`evidence/verify/`, and the grade's "run as retained in scratch" and its first
condition naming the paths to replace, describe the review time, when the
subject was read-only; the script is filed here. In that first condition the
scratch path the grader quoted is written as "the reviewer's scratch folder";
no other word of the grade changed. `attack.py` is the Appendix text
unchanged, with no path to maintain. Reviewer and grader are identified by
role and model only.
