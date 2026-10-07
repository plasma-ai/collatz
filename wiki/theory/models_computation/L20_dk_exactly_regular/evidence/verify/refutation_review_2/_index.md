---
name: theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2
desc: |
  Second refutation-charge whole-claim review of L20, on the statement as
  frozen on 2026-10-07 after its repair: the reviewer's report (fresh-context,
  Opus 5.5; verdict refutation-failed; two minor proof-wording findings) with
  its leg and output, and the separate grader's grade (fresh-context, Opus
  5.5; PASS, tier 1, no premise condition) with its own check; the record
  L20's tier 1 cites.
tags: []
sources: []
created: 2026-10-07T22:03:19Z
updated: 2026-10-07T22:08:35Z
---

# theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/_index|..]]

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/grade|grade]]: Grade of the second L20 refutation-charge review by a separately spawned
fresh-context grader (Opus 5.5): assignment, contract, independence and
verbatim-filing checks, hand re-derivations, reruns of the author evidence
and the reviewer's leg, and an own check computing the nine minimal counts
by trie hash-consing; grade PASS, tier 1 for L20 as frozen on 2026-10-07.

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/grader_check.py|grader_check.py]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/grader_check_output.txt|grader_check_output.txt]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/report|report]]: Tier-1 refutation-charge whole-claim review of L20, dated 2026-10-07, by a
fresh-context reviewer (Opus 5.5) on the repaired statement. Attacks: the
exactness of the threshold union, the per-class collapse and M_c formula,
the LSB-first comparator and short-word handling, and the minimal-size table
by a second DFA with Hopcroft minimisation and an automaton-free
Myhill-Nerode lower bound. Verdict: refutation-failed; two minor findings.

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/review_leg.py|review_leg.py]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/review_leg_output.txt|review_leg_output.txt]]: ...

***

**Files.**

- `report.md`: the reviewer's report (fresh-context session, Opus 5.5),
  verdict refutation-failed, with two minor proof-wording findings F1 and F2.
- `grade.md`: the grader's grade (separately spawned fresh-context session,
  Opus 5.5), PASS, asserting tier 1 for L20 as frozen on 2026-10-07, with its
  filing conditions.
- `review_leg.py`: the reviewer's leg, legs A to E, self-contained and
  importing nothing from the repository.
- `review_leg_output.txt`: the output of `review_leg.py` filed with the
  report, 92 checks with none failing.
- `grader_check.py`: the grader's check, legs G1 to G3, importing nothing
  from the repository, the author evidence or the reviewer's leg.
- `grader_check_output.txt`: the output of `grader_check.py`, 40 checks
  with none failing.

**Subject.** L20 (D_k exactly regular) as frozen on 2026-10-07, after the
statement repair of that day: the `statement:` field with its Conventions and
Scope paragraphs of
`wiki/theory/models_computation/L20_dk_exactly_regular/_index.md`;
`wiki/theory/models_computation/L20_dk_exactly_regular/_proof.md`; and the
evidence program
`wiki/theory/models_computation/L20_dk_exactly_regular/evidence/main.py` with
`wiki/theory/models_computation/L20_dk_exactly_regular/evidence/util/dk_dfa.py`
(the shared `tools/` helpers they import being required input). No premises
and no library sources. The commissioner's extraction of this cut,
`tmp/review_L20/subject.md`, was ignored scratch that a clone does not hold;
the subject is the named paths as they stood on 2026-10-07. The card last
changed at 2026-10-07T21:08:39Z, and the proof and the two evidence files
before that, all before the extraction was built; the grader checked the tree
against the extraction on 2026-10-07 and found the statement field and the
two paragraphs equal to it up to line wrapping and `_proof.md` below its
front matter equal to it byte for byte.

**Filing facts.** The reviewer wrote the report during the blind cycle and
returned it as text, and the commissioner filed it verbatim as `report.md`
on 2026-10-07 at 21:38 UTC, before the grade. The grader found the filed file
byte-identical to the returned text, and ruled that the verbatim filing meets
the report contract. The leg and its output were written into this folder
during the blind cycle, before the report's own timestamp
(2026-10-07T21:28:30Z). `report.md` and `grade.md` are filed unchanged.

**Exposure.** The reviewer disclosed that a directory listing of
`evidence/` and `evidence/verify/` showed the names of the files and
folders there, including the earlier `refutation_review` folder, with no
contents read. The grade rules this exposure immaterial by the content test:
nothing in the report could only have come from those names, and the
direction of the attacks does not follow them.

**Verdict and grade.** The reviewer returned **refutation-failed**. The
grader graded the report **PASS** and asserted **tier 1** for L20's
statement as frozen on 2026-10-07, with no premise condition: the frozen
statement and proof consume no claim, so dependency standing at filing,
2026-10-07, is vacuous. There is no Lean declaration for L20, so no tier 2 is
in question. The two findings are wording points in `_proof.md`, neither
touching the statement field nor a checklist failure: F1, Step 2's
parenthetical "(fix the low j bits, accept any canonical continuation)"
misses a class member whose word is shorter than j letters (witness: j = 3,
p = "010", s_p = 2, member 2 with word "01"); F2, the Construction's
"because two independent implementations of it agree" has no support inside
the frozen evidence. The grade recommends, and does not require, a repair of
each in the words it gives; each, made exactly so and disclosed on the card,
leaves the acceptance in force.

**Rerun.** From the repository root:

```sh
E=wiki/theory/models_computation/L20_dk_exactly_regular/evidence
uv run --no-sync python $E/main.py --quick
uv run --no-sync python $E/main.py
uv run --no-sync python $E/verify/refutation_review_2/review_leg.py
uv run --no-sync python $E/verify/refutation_review_2/grader_check.py
```

The author evidence passes 22 checks in quick mode and 44 in full mode;
`review_leg.py` passes 92 checks in about 10 s and `grader_check.py` 40
checks in about 3 s; each exits 0 iff all its checks pass. The grader ran all
four on 2026-10-07, exit 0, the reviewer's leg giving output identical, line
for line, to `review_leg_output.txt`.
