---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L325 as of
  2026-09-18: the reviewer's report (verdict refutation-failed on
  the whole statement; six findings, none load-bearing) and the separate
  grader's grade (PASS; the tier-1 acceptance, tier 2 declined), both by
  fresh-context sessions identified by role and model, with the reviewer's
  two runnable legs, the eight planted controls as run and the grader's
  spot-check; the record L325's tier 1 cited for the statement as it stood
  before 2026-10-07.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-11-11T02:56:00Z
---

# theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/_index|..]]

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/grade|grade]]: Grade of the L325 refutation-charge whole-claim review as of 2026-09-18 by
a separately spawned fresh-context session (Claude Fable 5.1):
contract and independence checks against the frozen bytes, hand
re-derivations of the (c)(1)<=>(2) constants and of (e), reruns of the
author evidence and of both reviewer legs, and the grader's own
spot-check; grade PASS, verdict refutation-failed confirmed, tier 1
accepted with filing conditions, tier 2 declined.

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/grader_spotcheck.log|grader_spotcheck.log]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/grader_spotcheck.py|grader_spotcheck.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/independent_checks.log|independent_checks.log]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/independent_checks.py|independent_checks.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/planted/_index|planted/]]: The eight planted controls of the L325 review as the reviewer ran them:
copies of the frozen evidence/main.py as of 2026-09-18, each with one
deliberate error (swapped mod-3 parity, 3^{p+1} in (I1), /2 in (I2), the
constant 6/7 in the pointwise inequality, an un-halved bracket lower
bound, 2^{N+1} in the ledger, a halved tame bound, a tame definition
loosened by 2^3), each caught in --quick mode by the leg it targets,
exit 1, at review and at filing.

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/planted_control.log|planted_control.log]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/planted_control.py|planted_control.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L325 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): every load-bearing step
re-derived by hand, the mod-3 lemma swept by an independent route, the
constants 3 and 18/5 tested in the claim's own units with exact
enclosures, the window ledger checked on every pair of five
T-trajectories, eight planted controls; verdict refutation-failed, six
findings, one a minor strict-inequality overstatement, none load-bearing.

***

**Subject.** L325 as of 2026-09-18, read from a frozen extraction
taken from a read-only worktree of that revision. Paths:
`wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
(the `statement:` field with the card's Conventions paragraph and its Scope
paragraph, "Scope and later progress.", cut at its first blank line; nothing
else of the card), `_proof.md`, `evidence/_index.md` (minus its
`evidence/verify/` link paragraph) and `evidence/main.py` in that folder; the
L325 row of `wiki/standing.md`; the required input `tools/` at the same
revision (the reviewer read `tools/__init__.py`, `tools/core/maps.py`,
`tools/core/harness.py`, `tools/core/dyadic.py`, the head of
`tools/core/exactlog.py` and the import lines of the package's modules);
`docs/verification.md` and the Tiers section of `docs/anatomy.md`. The
reviewer checked the extraction's `_proof.md` and `evidence/main.py`
byte-identical to those paths as they stood on 2026-09-18; the grader checked
every extracted file against the frozen paths: `_proof.md` and
`evidence/main.py` byte-identical, `evidence/_index.md` identical except the
omitted link paragraph, the statement field identical to the card's front
matter and, whitespace-normalized, to the ledger row, and the Conventions and
Scope paragraphs identical to the card's except three redacted tier remarks
(below). The extraction is not retained; the subject is the named paths as
they stood on 2026-09-18 (no copy of that date is retained).

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) ran twelve attacks (attack 11 being eight planted controls) and
returned **refutation-failed** on the whole statement. By hand: (a) under
both readings of x_k (odd points and T-values), the pigeonhole and
determinism argument and its contrapositive for distinct values; (b) the
congruence via 2 == -1 (mod 3); (I1) and (I2) telescoped using only the
positivity of the x_j; the constants 3 and 18/5 through
(5/6) t <= ln(1+t) <= t on (0, 1/3], the lower bound proved by the derivative
t^2/(1+t) >= 0; the window ledger and the finiteness of tame times, with the
quantifier order of (e) checked per orbit and the fixed-s_0 reading shown to
be the only one consistent with the text. By machine
(`independent_checks.py`, standard library only, exact arithmetic): the mod-3
congruence by the integer identity 2^v x_j = 3x_{j-1} + 1 on every odd seed
<= 3*10^5 over 60 odd points and on the full orbits of every seed 3 mod 6
below 10^5; (I1), (I2) and the strict increase of y_p exactly on ten orbits
at every prefix; the (c)(1)<=>(2) constants tested in the claim's own units,
3 * hi(ln P_p) <= S_p <= (18/5) * lo(ln P_p) with exact rational four- and
three-term alternating-series enclosures of ln(1+t), the observed ratio
S_p/ln P_p within [3.0000, 3.0709] against the pointwise supremum
1/ln(4/3) = 3.4761 < 18/5; the prefix dyadic bracket; the polynomial identity
t - t^2/2 - 5t/6 = t(1-3t)/6; the window ledger
x_k 2^N = x_{s_0} 3^{O_k} P_win on every pair s_0 < k of five T-trajectories
(50,002 pairs), P_win <= P_(whole orbit) on every window and the tame bound
at 193,463 tame instances for W in {-3, -1, 0, 1, 5}; and a structural probe
of (a). The author evidence was rerun in both modes (exit 0, 8/8 checks,
timings matching its docstring) and eight controls were planted on it
(`planted_control.py`), every one caught by the leg it targets. Six findings,
none a counterexample or an unproved load-bearing step: the dyadic bracket of
(c), sum_j V_j 2^{-(j+1)} < sum_j 1/x_j <= sum_j V_j 2^{-j}, asserts a strict
`<` for full series, unsupported when sum_j 1/x_j = infinity (both members
+infinity), the proof's strictness argument covering finite prefixes and
convergent series only; not load-bearing, since (1)<=>(5) and the
contrapositive of (e) use only the non-strict bracket, and without an
exhibitable witness (Finding 1, minor); "Contrapositive" in (e) labels the
contrapositive of the per-orbit implication, which is what the proof proves,
the written sentence being true and proved (Finding 2); s_0 is a fixed
parameter of "W-tame" (Finding 3); "exact two-sided constants" means
explicit, not sharp (Finding 4); the Scope paragraph's sentence that the
forward composition with L683 gives the tame-face exclusion depends on L683's
statement and standing, outside the read set (Finding 5); the bare rerun
line in `evidence/_index.md` presupposes an interpreter with `tools`
importable (Finding 6). The grader (separately spawned fresh-context session,
Claude Fable 5.1, distinct from author and reviewer; `grade.md`) found every
contract part present, re-did the extraction fidelity check against
`git show`, applied the content test to every claim id, name and fact in the
report, re-derived the (c)(1)<=>(2) constants (the supremum 1/ln(4/3) checked
to 50 digits) and (e) by hand and checked (a) and (b), reran the author
evidence in both modes and both reviewer legs, ran its own spot-check on
seeds neither program used (`grader_spotcheck.py`: the congruence on odd
seeds 300001 to 340001 and on seeds up to the 10^24 scale, (I1)/(I2) and the
(c) constants on five fresh orbits, the ledger and tame bound on four fresh
T-trajectories at 11,418 tame instances for W in {-2, 0, 3}, the prefix
bracket), assessed every finding (Finding 1 real, minor, not load-bearing,
no witness exhibitable; Finding 5 resolved as grader: L683's frozen statement
is precisely the floor hypothesis of (e), on the same map convention, proved,
tier 2 as of 2026-09-18, and L683 is not a consumed row of L325), and graded
the report **PASS**, verdict **refutation-failed** confirmed: the tier-1
acceptance of L325 as of 2026-09-18. Tier 2 is declined: the review is not a
whole-statement fidelity audit of `Collatz.L325.claim`, and the reviewer did
not read the Lean tree.

**Independence.** Fresh context on both sides: the reviewer read only the
extraction folder, `tools/` as of 2026-09-18 and the two law pages, opened no
card, ledger, research page, `evidence/verify/` folder, review or grade, ran
no tree search, received no messages and delegated nothing; the grader was
given only its grading assignment. No excluded communication or search
exposure occurred, so no materiality ruling was needed. The commissioning
extraction's cut, disclosed by the preparer's note and confirmed by the
grader against the frozen paths: three parenthetical tier remarks about
claim standings were replaced by the uniform marker `[...]` in
`statement.md` ("tier 0, author-recorded" on L63 in the Conventions
paragraph; "(tier 2)" on L683 and "(tier 0)" on L325(e) in the Scope
paragraph), none of them mathematical, so the reviewer never saw the
subject's own tier; the Scope paragraph was cut at its first blank line; and
the `evidence/verify/` link paragraph of `evidence/_index.md` was omitted, so
the retained log-bracket leg and the kernel-correspondence note beside this
record were outside the reviewer's subject (the reviewer's log-enclosure
attack differs in method from that leg, as the grader's content test
records).

**Dependency rows.** The consumed-row list derived from the frozen
statement, its Conventions and Scope paragraphs and `_proof.md` is empty,
and `depends_on: []` agrees; every step is derived in place from the
definition of T. The mentions were classified: L92 (frame agreement for
(I1)/(I2), re-derived in place), L326 (a remark on the unproved converse of
(e), a non-claim), L683 (a downstream composition the proof never uses; the
explicit hypothesis of (e) is assumed, not certified) and L63 (the omitted
growth-cap context) are none of them load-bearing, so part (e) is satisfied
vacuously and no assignment defect was found. The report read
`standing_rows.md` as of 2026-09-18, which carried only the subject's row:
L325 proved, tier 0, Lean name `Collatz.L325.claim`; the grader read the live
ledger at the same revision, so the frozen and live readings coincided at
grading. This filing sets L325's row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L325
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no tier
of its own, and this filing supplies none. The proof consumes no claim as a
premise, so no premise's later standing can make this acceptance stale under
the standing rules. The filed acceptance of L647
(`wiki/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review/`),
written conditional on six premises standing at tier at least 1, names L325
among them and reads this record; the order is L325, then L647, recorded on
both cards. Tier 2 remains unwarranted until an independent whole-statement
fidelity audit of `Collatz.L325.claim` is graded and the non-author
clean-checkout Lean gate is run at that promotion. This acceptance covers
the statement as it stood before 2026-10-07; the statement as corrected on
2026-10-07 is the subject of the second review under `../refutation_review_2/`,
and the statement as repaired after it the subject of the third under
`../refutation_review_3/`, on which L325 stands at tier 1; this record warrants
neither.

**Reviewed bytes.** The `statement:` field with its Conventions and Scope
paragraphs, `_proof.md`, `evidence/_index.md` (without its
`evidence/verify/` link paragraph) and `evidence/main.py` are the reviewed
bytes, and the L325 folder was byte-identical to its text of 2026-09-18 when
this filing began. This filing changes the card's `tier:` line, `updated:`
stamp and body (the Standing and Roadmap text, and the Scope paragraph's tier
remark on L325(e), which read tier 0 and now reads tier 1: one of the three
remarks redacted from the reviewer's subject), appends a gloss to `_proof.md`
after its (1)<=>(5) paragraph, marked as not part of the reviewed text and
stating Finding 1, changes the description and body of the `evidence/verify/`
page, and adds this folder; `evidence/_index.md` changes only in its
`evidence/verify/` link row (regenerated from that page's description) and
its `updated:` stamp, the paragraph the extraction omitted. The statement
field and `evidence/main.py` are byte-identical to their text of 2026-09-18
(still so on 2026-10-02); the statement's dyadic display (Finding 1) is not
repaired here, the repair the report suggests (prefix sums `sum_{p<P}` like
its three neighbors, or `<=`) being an edit to a reviewed byte that, when
made, the card's standing line discloses. Findings 2 to 4 and 6 are
informational and not acted on.

**Legs.** `independent_checks.py` is the reviewer's leg (standard library
only; the Syracuse step re-implemented, no `tools` import): twelve checks
covering (b) by the integer identity, (I1), (I2), the (c) constants under
exact enclosures, the prefix bracket, the polynomial identity and a Decimal
grid for the logarithm bounds, the window ledger on every pair, the
sub-product bound, the tame bound, and the (a) probe. `planted_control.py`
is the reviewer's planted-control harness: it reads the committed
`evidence/main.py`, writes eight one-edit variants (the eight `PLANTS`
pairs, each named for its error and annotated with the leg expected to fail)
to a temporary directory, runs each in `--quick` mode with the repository
root on `PYTHONPATH`, and prints one row per variant with its exit code and
failing legs; it exits 0 when every variant exits nonzero. The eight variants
as the reviewer ran them are filed under `planted/`, described on
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/planted/_index|the
planted/ page]]. `grader_spotcheck.py` is the grader's check (standard
library only; eleven checks on seeds neither the author nor the reviewer
used). The `.log` files are the outputs of the rerun at this filing; the
reviewer and the grader recorded what they observed in the report's Subject
block and attacks 10 and 11 and in the grade's section 3, and made no
separate captures. Each script resolves what it needs from its own location.
From the repository root, with `W` this folder:

```sh
W=wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review
uv run --no-sync python $W/independent_checks.py
uv run --no-sync python $W/planted_control.py
uv run --no-sync python $W/grader_spotcheck.py
uv run --no-sync python wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/main.py --quick
uv run --no-sync python wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/main.py
```

`independent_checks.py` prints 12 `[ok]` lines and one `info` line with the
observed ratio range and ends `ALL CHECKS PASS (12 of 12 pass)`, exit 0, in
about 2.5 s; `planted_control.py` prints one row per variant, each with
exit 1 and the failing leg named (P1 fails both (b) legs, P2 the (I1) check,
P3 the (I2) check, P4 the pointwise inequality, P5 the dyadic bracket, P6 the
ledger, P7 and P8 the tame bound), ends `EVERY PLANT CAUGHT` and exits 0, in
about 1 s; `grader_spotcheck.py` prints 11 `ok` lines and ends
`GRADER SPOT-CHECKS: ALL PASS`, exit 0, under 1 s; the author evidence ends
`ALL CHECKS PASS (8 checks)`, exit 0, in about 0.15 s quick and 0.8 s full.
At this filing all five ran from the repository root with the repository's
`.venv` (Python 3.12, `tools` resolved to the repository) and exited 0 with
these lines, `independent_checks.py`'s ratio line reading
`[3.000000, 3.070878]` as the report and grade state; the report and grade
record about 3 s for the reviewer's leg and about 0.2 s and 1 s for the
author evidence under Python 3.13.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as written on 2026-09-18,
under the full report contract: restatement, a checklist with
every canonical mode, named pattern and the Collatz-specific item given a
verdict, three re-derived weakest steps, the strongest attack (the strict
dyadic bracket at +infinity, which fails to refute for want of a witness and
because the strictness carries no weight) and the second-strongest (the
quantifier structure of (e)), the dependency reading, and twelve attacks
with runnable legs. The grade's PASS is the tier-1 acceptance of the whole
statement. The machine legs are finite (the ranges above); the analytic
content of (a), the five equivalences as statements about infinite orbits
and the finiteness conclusion of (e) rest on the re-derivations in the
report's part (c) and the grade's section 3. The review does not speak to
the Lean declaration `Collatz.L325.claim` or its fidelity; it does not review
L683, whose statement the grader read only to resolve Finding 5; and the
hypothesis class of (c) and the conclusion of (e) concern divergent orbits,
none known to exist, as the report's Limitations say.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's Subject
block, the review worktree is named neutrally in the frozen-revision item,
the extraction folder is described ("a scratch folder not filed") instead of
located, the code-location item names this folder in place of the reviewer's
scratch location, describes the work folder and the `PYTHONPATH` neutrally
and says the variants are filed under `planted/`, and the commissioned rerun
line names the evidence folder and the repository root by role; the
Independence section's interpreter bullet names the review worktree
neutrally; the Independence facts' closing sentence names the reviewer's
scratch folder neutrally; one wrapped line in the checklist section, broken
at the hyphen of "odd-point", is rewrapped (whitespace only). Inside the
grade, the Report graded line names `report.md` in this folder, the Subject
line names the review worktree neutrally, and the three section 3 references
to the reviewer's `work/` folder and the grader's scratch folder name the
filed files. No mathematical sentence, count, finding, verdict or condition
changed. In `planted_control.py` three paths are maintained mechanically and
no check changed: the author evidence it mutates is read from the committed
`evidence/main.py`, resolved from the file's own location; the repository
root put on `PYTHONPATH` is resolved the same way; and the variants are
written to a temporary directory instead of a `planted/` sub-folder beside
the script (the filed `planted/` holds the reviewer's copies as run); the
two location phrases of its docstring follow the same maintenance ("into
this work folder" now reads "into a temporary directory" and "the frozen
worktree's tools/" now reads "the repository root"), and the rest of the
docstring is the reviewer's. `independent_checks.py`, `grader_spotcheck.py`
and the eight files under `planted/` are byte-identical to the reviewed and
graded copies, checked at this filing against the reviewer's and the
grader's copies. Not retained: the extraction folder (the subject is the
named paths as they stood on 2026-09-18; no copy of that date is retained);
no run captures existed to retain. Reviewer and grader are identified by
role and model only.
