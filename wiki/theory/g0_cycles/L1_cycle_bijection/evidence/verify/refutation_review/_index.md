---
name: theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L1 as of 2026-09-18
  from a frozen extraction: the reviewer's report (verdict
  refutation-failed; four findings, none a counterexample or a defect in a
  load-bearing step) with a set-level independent leg and six planted
  controls, and the separate grader's grade (PASS; tier 1 asserted for that
  statement, whose closing sentence differs from the card's; no tier 2);
  both by fresh-context sessions named by role and model.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-11-11T03:01:24Z
---

# theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/_index|..]]

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/author_full.log|author_full.log]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/author_quick.log|author_quick.log]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/grade|grade]]: Grade of the L1 refutation-charge whole-claim review as of 2026-09-18 by
a separately spawned fresh-context session (Claude Fable 5.1): contract
and independence checks with the content test, the grader's own
re-derivation of both constructions and the round trips, reruns of the
author evidence, the reviewer's leg and the six planted controls, and a
ruling on the consequence-sentence finding; grade PASS, tier 1 asserted
with filing conditions; tier 2 not asserted.

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/independent_leg.out|independent_leg.out]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/independent_leg.py|independent_leg.py]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/plant_A_phi_half.py|plant_A_phi_half.py]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/plant_B_psi_before.py|plant_B_psi_before.py]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/plant_D_psi_every.py|plant_D_psi_every.py]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/plant_G_phi_evens.py|plant_G_phi_evens.py]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/plant_H_len.py|plant_H_len.py]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/plant_I_census.py|plant_I_census.py]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/plants.log|plants.log]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L1 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): fifteen attacks on the two
constructions, the round trips, the trivial correspondence and both
consequence sentences, with a set-level independent leg over 13 map
families (79 C-cycles and 79 T-cycles) and six planted controls on the
author evidence; four findings, none a counterexample or a defect in a
load-bearing step; verdict refutation-failed.

***

**Subject.** L1 as of 2026-09-18, read from a frozen extraction
of these paths, so that the card body was not read: the `statement:` field
of `wiki/theory/g0_cycles/L1_cycle_bijection/_index.md` (status proved,
tier 0, `depends_on: []`; the statement field carries its conventions, the
card having no Conventions paragraph), `_proof.md`, `evidence/_index.md` and
`evidence/main.py`; the row of L1 in `wiki/standing.md` at that revision;
`docs/verification.md` in full and the Tiers section of `docs/anatomy.md`;
and, under `tools/`, `tools/__init__.py`, `tools/core/__init__.py`,
`tools/core/maps.py` and `tools/core/harness.py`, read to run and audit the
evidence program. The extraction had no `premises/` folder, matching
`depends_on: []`. The scope is the whole statement field: the charter map C
and the shortcut map T on the positive integers, a cycle as a finite nonempty
set on which the map restricts to a cyclic permutation, Phi and Psi as set
difference and union, the mutually inverse bijections, the odd-element and
length bookkeeping, the trivial correspondence, and the two consequence
sentences. The grader read the same subject paths and the L1 standing row
from a read-only worktree of that revision together with the same two law
pages, confirmed that each path existed on 2026-09-18 and carries the
extraction's bytes, and did not receive the reviewer's assignment text.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) returned **refutation-failed**: "The frozen statement of
L1 as of 2026-09-18 survived every attack on its load-bearing content."
Fifteen attacks: closure of Gamma_C \ D under T re-derived in both parity
cases from unique preimage inside the cycle (A1); the survivors as one
T-cycle of length p - w (A2) and nonemptiness from x_0 != 0 (A3); the
disjointness of E from Gamma_T and the C-walk of length p' + w' (A4); both
round trips on the nose (A5); the trivial-cycle boundary (A6); consequence
sentence 1 alone (A7) and consequence sentence 2 alone (A8), the latter
attacked with a lower bound whose threshold references cycle length; edge
cases and conventions (A9); the author evidence rerun in both modes, 23
checks, exit 0 (A10), and its reproducibility notes checked as claims,
including an independent count showing that no start in
[-20000, 20000] \ {0} is left unclosed by the 1000-step cap (A11); a
set-level reproduction leg by a structurally different route over 13 map
families, 79 C-cycles and 79 T-cycles, all twelve per-family checks passing
(A12); six planted one-line mutations of a copy of the author harness, each
caught (A13); a decorative-leg check finding every leg a named failing input
(A14); and a consecutive-odd search (A15). Four findings, none a
counterexample or a defect in a load-bearing step: consequence sentence 2
("any lower bound on the number of odd elements of a nontrivial cycle
transfers verbatim") is overbroad under a literal reading that lets the
bound's threshold reference the map-dependent cycle length -- on Z+ every
T-cycle has w >= p'/2 while every C-cycle has w <= p/2, so a length-relative
T-bound transferred word for word would fail for any nontrivial C-cycle,
contingent on one existing, and on Z \ {0} the bound "w >= 0.6 times the
length" holds for the three negative T-cycles and fails for the C-cycle
{-1, -2}; under the natural reading, a threshold not depending on length,
the sentence is what the proof proves and its Remark 1 delimits (Finding 1,
minor, wording); the `main.py` link row of `evidence/_index.md` carries the
literal description "..." (Finding 2, informational); the Phi-side harness
legs draw their discriminating power from the negative census members --
plant A passes on {1, 4, 2} alone and plant G on {-1, -2} alone -- and the
C-side leg checks Psi o Phi = id through census-minimum equality plus the
T-side round trips rather than elementwise, sufficient because disjoint
cycles are identified by their minimum (Finding 3, informational); and the
proof's Remark 2, "nothing above uses positivity", rests on x_0 != 0 in the
nonemptiness step, which holds on Z \ {0} (Finding 4, informational,
outside Z+). Part (e): `depends_on: []`; no claim is named in the statement
or the proof; `standing_rows.md` held only L1's own row. The grader
(separately spawned fresh-context session, Claude Fable 5.1; `grade.md`)
found every contract part present and the independence record clean,
confirmed the extraction byte-identical to the subject as of 2026-09-18,
re-derived both constructions and the round trips, reran the author
evidence (23 checks, exit 0, both modes), the reviewer's leg (exit 0, 13
families, 79 and 79 cycles) and all six planted copies (each exit 1, each
diffed against the frozen `main.py` and found to be the one-line mutation
the report describes), made its own set-level check of statement-literal
Phi and Psi on the four census pairs, verified the product identity
2^{p'} = product over odd u of (3 + 1/u) on all four known T-cycles, ruled
the natural reading of consequence sentence 2 operative, and recorded
**PASS**. Tier asserted: 1. Under the tier law and the verification
contract, this PASS on a refutation-charge whole-claim review with verdict
refutation-failed is the tier-1 acceptance of L1 as of 2026-09-18. Tier 2
not asserted: the reviewer did not read the Lean declaration
`Collatz.L1.claim`, no whole-statement fidelity audit exists in this review,
and the grade says nothing about Lean fidelity.

**Independence.** The reviewer read the extraction, the two law pages and
the four named `tools/` files and nothing else: not the card body beyond the
extracted statement field and standing row, any other card, research page,
`evidence/verify/` folder, review or grade, the Lean declaration or the
ledger; its one search was a `grep` for the four imported definition names
inside `tools/`; it received no messages and delegated nothing; the frozen
subject stayed unchanged (the worktree HEAD at the full hash with a clean
status; the extraction bytes were the bytes read and run); it wrote only
under a scratch folder outside the repository. The grader ruled the `tools/`
reading necessary to run the evidence and free of author narrative about L1.
Its content test found nothing in the report that could only have come from
excluded material: the card's Significance, Kernel note, Standing and Roadmap
text appears nowhere in the report, the Lean name `Collatz.L1.claim` comes
from the standing row in the extraction, and the reviewer's statement that
the `collatz/` prefix was inferred is consistent with a blind read.
Independence is met.

**Dependency rows.** As of 2026-09-18 (the reviewer's and the grader's
reading) `wiki/standing.md` read L1 proved, tier 0, `Collatz.L1.claim`;
`depends_on: []`; the extraction held no premise rows, and neither the
statement nor `_proof.md` names another claim (the proof's only input is the
definition of a cycle). Part (e) is satisfied without condition on any row,
and no dependency standing can affect this acceptance. The live table at
this filing holds no premise row for L1 to read; the ledger regenerated at
this landing moves L1's own row to tier 1.

**Standing.** The grade's PASS is the tier-1 acceptance of L1's statement as
of 2026-09-18, self-contained: it is conditioned on no other claim's tier. The
card's statement differs from that statement in its closing consequence
sentence, which states the transfer for every constant B as Finding 1
recommends; under `docs/verification.md` "Grading and claim standing" that
statement is a new frozen subject, which this record does not warrant at any
tier. Its fresh blind review is filed beside this folder at
`refutation_review_2/`, whose grade is the acceptance the card's tier cites.
At this filing `wiki/theory/g0_cycles/L1_cycle_bijection/_proof.md`,
`evidence/_index.md` and `evidence/main.py` were byte-identical to their
text of 2026-09-18, and the card's `statement:` field was byte-identical to
its text of that date (the card's front matter differs in `tier:` and
`updated:`, its body from Standing onward; `evidence/_index.md` differs at
the landing only by its generated `verify/` link row and `updated:` stamp;
the statement field is the subject, the body is not); on 2026-10-02
`_proof.md`, `evidence/main.py` and the statement field were still
byte-identical to that text. The report's and the
grade's mathematical content is unchanged; the filing edits are the path
maintenance disclosed below. The acceptance is recorded here at filing by
the integrator, distinct from the author, the reviewer and the grader,
against the ledger regenerated at this landing; the author records nothing.
At this filing the card recorded tier 1 citing `grade.md` and asserted no tier
of its own, and this filing supplied none. The grade's four conditions were
met at this filing as follows:
the report, the grade, `independent_leg.py` and the six planted copies are
filed here with the outputs captured at filing, the rerun lines rewritten to
repository-relative paths, the record identified by date (2026-09-18) and
the paths above and carrying no name of a person, seat, session or harness
(condition 1); the card records tier 1 citing the grade, names the reviewer
and the grader by role and model, asserts no tier of its own, and reconciles
its Standing prose and Roadmap in the same change, with the tier-2 item left
open (condition 2); the acceptance is read under the natural reading of
consequence sentence 2 the grade records, the statement field is unchanged,
and the wording tightening the reviewer suggests stands on the card's
Roadmap as a separate statement edit that would refreeze the statement and
need its own review (condition 3); the "..." description in
`evidence/_index.md` is the generated placeholder for a non-page file with
no `desc:` source to edit, recorded on the card's Roadmap and left as it is
(condition 4).

**Legs.** `independent_leg.py` is the reviewer's independent leg: set-level,
standard library only, no file read or written. A cycle is tested as a
finite set S with f(S) inside S, f injective on S and one f-orbit covering
S; Phi and Psi are computed as the statement defines them (set difference
and union with {mu + b : u in S odd}); both censuses are discovered by
sweeping, and Phi and Psi are checked to map census onto census with both
composites the identity; the twelve per-family checks run on 13 families
(3x+1 on Z including the three negative cycles, 3x-1, 5x+1, 5x-1, 3x+5,
3x-5, 3x+7, 3x-7, 7x+1, 3x+11, 3x+13, 3x+17, 3x+19), 79 C-cycles and 79
T-cycles, followed by the trivial-pair, positive-census,
nontrivial-to-nontrivial and odd-minimum checks. `plant_A_phi_half.py` to
`plant_I_census.py` are the six planted controls, each a full copy of the
author's `evidence/main.py` as of 2026-09-18 with one line changed
(`diff wiki/theory/g0_cycles/L1_cycle_bijection/evidence/main.py $W/<file>`
shows the mutation): plant A drops only the images of u = 1 (mod 4)
(line 154); plant B inserts 3u + 1 before rather than after the odd element
(lines 66-68); plant D inserts after every element (lines 67-68); plant G
removes all even elements (lines 154-155); plant H asserts length p + w + 1
(line 98); plant I expects a fifth census cycle (line 146). Each takes
`--quick` like the author evidence and imports `tools`, so it runs under the
repository `.venv`. From the repository root, with `W` this folder:

```sh
W=wiki/theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review
python3 $W/independent_leg.py
for p in A_phi_half B_psi_before D_psi_every G_phi_evens H_len I_census; do
  uv run --no-sync python $W/plant_$p.py --quick; echo "plant_$p exit $?"
done
uv run --no-sync python wiki/theory/g0_cycles/L1_cycle_bijection/evidence/main.py --quick
uv run --no-sync python wiki/theory/g0_cycles/L1_cycle_bijection/evidence/main.py
```

`independent_leg.py` prints one `[ok]` line per check with an `info` line
per family and ends `ALL PASS`, exit 0, in about 31 s; a failed check prints
`[FAIL]` and the leg exits 1. Each planted copy exits 1 with `--quick` and
names the checks it fails: plant A four (the three negative C-sweep cycles
landing off the T-census, and the census bijection), plant B six (every
bridge check with w >= 1 and p >= 2), plant D seven (the trivial
correspondence and the six bridge checks with p >= 2), plant G four (two
negative C-sweep cycles and the positive one landing off the T-census, and
the census bijection), plant H eight (every bridge check), plant I one (the
T-census). The author evidence ends `ALL CHECKS PASS (23 checks)`, exit 0,
in both modes, each under a second. At this filing every line above ran as
written, the leg under the system `python3` and under the repository's
Python 3.12 (`uv run --no-sync python`), the plant and author-evidence
lines through `uv run --no-sync python`, and gave these results.
`independent_leg.out`, `plants.log` (one block per planted control, headed
by its exit code), `author_quick.log` and `author_full.log` are the outputs
captured at this filing from those runs; the reviewer recorded no output
file; the grader captured the output of its own rerun of the leg to a
scratch file, byte-identical to `independent_leg.out` and not filed
separately; the report and the grade record the same counts and exit codes
(the leg in about 34 s for each); the captures show what the legs print and
carry no weight of their own. The grader's own set-level check and its
product-identity check were run inline and are not files; nothing of the
grader's is filed beyond `grade.md`.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as of 2026-09-18 under the
full contract, on a read set that excluded the card body, every research
page, every prior report and grade and every `evidence/verify/` folder
(this card had none). The Lean declaration `Collatz.L1.claim` named in the
standing row was outside the review's read set: no fidelity judgment is
made, and tier 2 needs a separate whole-statement fidelity audit under the
contract with the non-author clean-checkout Lean gate at promotion. The
acceptance covers the statement under the natural reading of consequence
sentence 2 recorded in the grade: a lower bound on the odd-element count
whose threshold does not reference the map-dependent cycle length. The
computations are finite (the author evidence's censuses over
[-20000, 20000] \ {0}, the leg's sweeps over its 13 families) and, no
nontrivial cycle on Z+ being known, the bijection is instantiated on the
statement's own domain only on the trivial pair; the general case rests on
the re-derived proof. Finding 1 with the reviewer's suggested wording repair,
and Findings 3 and 4 with the card's own follow-ups to them (the report
suggests no repair for these), were recorded on the card's Roadmap at this
filing and not applied; Finding 2 has no source to edit; any edit to the
statement field moves the bytes off this reviewed subject and is a new subject
needing its own review.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended, each `title` its own
heading. Inside the report, paths outside the repository change and nothing
else: the frozen-subject item of the Subject block names the review
worktree neutrally ("a read-only worktree of the repository as it stood on
that date") in place of its path; the extraction item describes the
extraction folder ("a scratch folder, not filed; the subject is the text of
the paths below as it stood on 2026-09-18, not retained") in place of
its path; the code-location item names this folder in place of the
reviewer's scratch `work/` folder and gives the three rerun lines from the
repository root with `PYTHONPATH=.` in place of the review worktree's path,
saying in a parenthesis how each ran at review time; and the Independence
item that named the review worktree and the main checkout by path says "the
read-only worktree" and "the main checkout" and adds that the reviewer wrote
only under a scratch folder outside the repository. Inside the grade, the
report-graded item names the filed `report.md` by repository path and the
subject item names the review worktree neutrally. The report's Attack A12
and the grade's reviewer-code paragraph name the leg as
`work/independent_leg.py`, the reviewer's scratch sub-folder at review and
grading time; the file sits flat in this folder under its own name. The
grade's first condition, which says the report's rerun lines point at
scratch folders and a worktree `PYTHONPATH`, describes the report before
filing and is met as this page describes. No mathematical sentence, count,
finding, verdict or condition changed, and the reviewer's and the grader's
spellings are kept. `independent_leg.py` and the six planted copies
contained no machine-local path and are filed byte-identical to the
reviewed and graded copies. The outputs filed beside them are the reruns at
this filing, as the Legs paragraph says. These edits were made at filing by
an integrator who is neither the reviewer nor the grader, after the grade
was written. The machine-local paths removed carried a home-directory user
name and a scratch prefix holding the harness's temporary root and its
session folder; no other name of a person, seat, session or harness was
present to remove. The extraction folder is not retained (the subject is
the named paths as they stood on 2026-09-18; the text of that date is not
retained). Reviewer and grader are identified by role and model only.
