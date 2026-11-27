---
name: theory/models_computation/L22_sigma_chi_agreement
desc: |
  L22 (sigma/chi agreement through level 30): for the shortcut map
  T, sigma(n) = chi(n) for EVERY n > 1 with chi(n) <= 30 — a
  per-class certificate over all 1,166,059 residue classes first
  dipping at levels <= 30, zero violations, n = 1 the unique
  threshold-tight point. Bounded quantifier chi <= 30 explicit:
  NOT the full coefficient stopping conjecture. Proved; map:
  shortcut T at (3, +1).
tags: []
sources: []
id: L22
statement: |
  Fix the shortcut map T on Z_{>=1}: T(n) = n/2 for even n,
  (3n + 1)/2 for odd n; let sigma(n) be the stopping time (least
  j >= 1 with T^j(n) < n) and chi(n) the coefficient stopping time
  (least j >= 1 with 3^{a_j} < 2^j, a_j the number of odd steps
  among the first j). THEOREM: for every n > 1 with chi(n) <= 30,
  sigma(n) = chi(n). The quantifier is over ALL integers n > 1 in
  the audited classes — a per-class certificate check, not a finite
  range scan: every residue class first dipping at a level
  j <= 30 (there are exactly 1,166,059, distributed over the 19
  Beatty levels 1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18, 20, 21,
  23, 24, 26, 27, 29) satisfies the descent inequality
  n d_p > rho_p at its least member exceeding 1, and strict
  monotonicity in n propagates it to every member. n = 1 is the
  unique threshold-tight point: its class (1 mod 4, first dip
  j = 2, d = 1, rho = 1) has n d = rho exactly at n = 1, which is
  why the statement excludes n = 1. The bound chi <= 30 is explicit
  and load-bearing: this is NOT the full coefficient stopping
  conjecture (which asserts the equality for all n > 1 and remains
  open; it would imply no nontrivial positive cycles and is not
  known to imply convergence). [map: shortcut T]
status: proved
tier: 1
depends_on: [L20, L21]
created: 2026-07-23T17:00:00Z
updated: 2026-10-31T20:25:08Z
---

# theory/models_computation/L22_sigma_chi_agreement

[[theory/models_computation/_index|..]]

[[theory/models_computation/L22_sigma_chi_agreement/_proof|_proof]]: Proof of L22 (sigma/chi agreement through level 30): sigma >= chi
from the affine identity with rho >= 0, the per-class descent
inequality at the least member exceeding 1 with strict
monotonicity propagation, completeness of the first-dip
enumeration via the Terras bijection, and the finite exact audit
of all 1,166,059 classes with n = 1 the unique tight point.

[[theory/models_computation/L22_sigma_chi_agreement/evidence/_index|evidence/]]: Machine evidence for L22: the first-dip audit re-run from
scratch (survivor-tree enumeration with exact state, per-level
DP cross-check, all 1,166,059 margins positive with matching
per-level minima, the unique tight point at n = 1), a
whole-number sigma-vs-chi scan to 2^20 on the shared tools
orbit functions, and mutation probes. Exact integers; quick
~0.1 s, full ~6 s.

***

**Significance.** The bridge between the two stopping notions of
this cluster, in the exact regime where certificates live: chi is
the quantity per-class machinery can see (it depends only on the
parity word), sigma is the quantity descent actually needs, and
this page proves they agree for every n > 1 through coefficient
level 30 — quantifier-complete in n, not a range scan. This is
exactly the shape a certificate family requires: first-dip
thresholds never bind above n = 1 through level 30, so the
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]] automata's
per-class thresholds N_c collapse to "least member exceeding 1"
throughout the audited range, consistent with every effective
threshold M_c being 0 or 1 on that page. The obstruction side of
the same coin is
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]:
never-dipped classes are invisible to this audit by construction,
and the audit's per-level class counts are L21's DP values
f_{j-1}(a_j) at the 19 Beatty dip levels.

**Literature.** Comparison only; nothing on the proof path comes from the
source. [[../library/terras_1976_stopping_time_problem/_index|Terras 1976
introduced the coefficient stopping time and concluded this page's agreement
through level 2592]], in swapped notation (his tau is chi here, his chi is
sigma here). His Proposition 1.8 (p. 244) is Step 1. His Conjecture 2.9
(p. 251) is the coefficient stopping conjecture the statement names. The
paragraph after his Table C (pp. 251-252) concludes sigma = chi for every
n >= 2 with chi(n) <= 2592, from the per-level thresholds of his Corollary
2.8, Theorem 2.10 and Table C and a machine tabulation of 3 <= n <= 250,000.
[[../library/lagarias_1985_generalizations/_index|Lagarias 1985 credits the
conjecture to Terras and later Garner]]. This page is an independent
exact-integer, per-class re-derivation of the case chi <= 30. The cited
statements are claims checked on the source cards; Terras's proofs and
computation are not verified there.

**Conventions.** Map convention: shortcut T at step data (3, +1);
sigma(1) undefined, chi(1) = 2. Class and word data follow the
cluster convention pinned on
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]]. "Least
member exceeding 1" is the audited point of each class: for the
class of n = 1 (1 mod 4 at level 2) that member is 5; for every
other class it is the least member. The wording is deliberate —
the literal least member of the class of 1 has margin exactly 0,
and phrasing the audit at "the least member" without the exclusion
would be false at that single class.

**Scope.** The bound chi <= 30 is a hard statement boundary; no assertion is
made at chi = 31 or beyond, and nothing here is evidence for the unbounded
conjecture (see the
[[research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30/_index|beyond_level_30]]
door). Extending the bound is compute, not new mathematics: the class count
grows by roughly x2.5 per dip level. Nothing here bears on convergence.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the certificate regime this claim calibrates: where
the area's per-class machinery (chi) and true descent (sigma) are
proved to coincide]].

**How to verify.** `python3 evidence/main.py` (full: about 6 s,
dominated by the 13.9-million-node survivor-tree enumeration and a
2^20 whole-number scan) or `python3 evidence/main.py --quick`
(about 0.1 s; enumeration to level 18 and scan to 2^14). The
evidence re-enumerates the first-dip classes from scratch with
exact (a, rho, residue) state, cross-checks per-level counts
against the independent survivor DP, audits every margin, verifies
the unique tight point, runs an independent whole-number
sigma-vs-chi scan on the shared ``tools`` orbit functions, and
carries mutation-falsifiability probes. Any independent verifier
should re-implement the class/margin encoding rather than rely on
this artifact: the load-bearing step is that the enumeration covers
exactly the first-dip prefixes and each margin is the least member
exceeding 1 times d_p minus rho_p.

**Standing.** Proved at tier 1 (see [_proof.md](_proof.md)); the proof reduces
to the threshold form of one descent event
([[theory/models_computation/L20_dk_exactly_regular/_index|L20]]), the dip-level
structure
([[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]), and a
finite exact audit re-run here from scratch. Machine evidence green in quick and
full modes: total and per-level class counts (1,166,059 at the 19 Beatty levels,
equal to the DP prediction), every margin positive with per-level minima
matching (2 at j = 1, 4 at j = 2, 24,159,191,040 at j = 29), the unique tight
point at n = 1, a whole-number scan sigma = chi to 2^20 (full), and mutation
probes (a threshold shifted by one member and a dropped dip level are both
caught, though the shifted-threshold probe has no failing input; see Finding 1
below). The statement field as frozen on 2026-10-07 survived an independent
fresh-context refutation-charge review (reviewer: fresh-context session, Claude
Opus 5.5; verdict **refutation-failed**), graded **PASS** with tier 1 asserted
by a separately spawned fresh-context grader (Claude Opus 5.5), distinct from
author, reviewer and the cycle's first grader; the record is retained under
[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]],
whose filing page names the subject by date and paths, the reviewer and both
graders by role and model, the filing facts, the grade's rulings, the legs with
their rerun lines and the dependency reading. The governing grade's PASS is the
tier-1 acceptance: this card cites that grade (`grade_2.md`) and the report
(`report.md`) and asserts no tier of its own. The reviewer wrote the report
during the blind cycle and returned it as text; it was filed verbatim on
2026-10-07 at 20:31 UTC, after the cycle's first grade (`grade.md`, a separately
spawned fresh-context grader, Claude Opus 5.5) had graded the folder VOID for
want of a filed report. `grade.md` stays filed as its judgment of the folder as
it then stood; `grade_2.md` rules that a report written in the blind cycle and
filed verbatim afterwards meets the report contract, and it governs. The review
restated the theorem and every consequence sentence, scanned every n in
[1, 2^30] under the literal map with no survivor tree or (a, rho) state
(`whole_number_route.py`: n = 1 the only non-descending n, margin 0; the 19
levels, the per-level counts and minima and the total 1,166,059 reproduced),
checked #{n : chi(n) > 20} against L21's N3(20) = 27,328, reran the author
evidence in both modes (10 and 12 checks, exit 0), and re-derived by hand the
affine form with rho >= 0, the descent equivalence, sigma >= chi, the
class-to-integer transfer and the cycle half of the context sentence. The grader
reran the author evidence, the reviewer's leg and the first grader's leg
(`grader_check.py`, levels <= 22), re-derived the load-bearing steps, and
confirmed every count and minimum by a lift of its own (`grader_2_lift.py`: a
breadth-first survivor lift to level 30 in plain integers, each class audited by
literal iteration, with two planted controls that make it fail). Three findings,
none a counterexample or a gap in a load-bearing step: the author's mutation leg
(a) in `evidence/main.py` has no failing input, since subtracting 2^j d from
each level's minimum margin tests the inequality at a member at most 1 and so
passes under any margin bug (Finding 1, evidence quality; the main audit and
both legs check the margins directly); the proof takes the affine form with
rho >= 0, the Terras correspondence and the descent equivalence from L20's proof
page, steps 0 to 2, rather than from L20's statement, all elementary and
re-derived in the report and the grade (Finding 2); and the statement's
"propagates it to every member" read literally includes n = 1 in the class 1 mod
4, where n d = rho, which the next sentence and the THEOREM's n > 1 carve out
(Finding 3, wording; "every larger member" would be exact, but rewording the
statement field would make a new frozen subject). Neither Finding 1 nor Finding
3 is a condition. The acceptance covers the `statement:` field,
[_proof.md](_proof.md) and `evidence/main.py` as frozen on 2026-10-07; any
change to the statement field makes a new frozen subject for which this record
warrants no tier (the grade's first condition). Since that freeze this folder
has changed only in this card's `updated:` stamp and body, the `verify/` pages
and the added record. Exposure: the reviewer read the front matter and headings
of an unrelated claim's report for format only, which the grade rules
immaterial; the grade records no other exposure. Dependency reading:
`depends_on: [L20, L21]`; both read proved, tier 1, no stale mark in
`wiki/standing.md` and `wiki/lemmas.md` as of 2026-10-07; the facts the proof
takes from them are re-derived in the report and the grade, so the acceptance
carries no condition on their tiers. The earlier review, of the statement as it
stood on 2026-09-18T14:25:53Z (reviewer: fresh-context session, Claude Fable
5.1; verdict **refutation-failed**; graded **PASS** by a separately spawned
fresh-context grader, Claude Fable 5.1), is retained under
[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]];
it warranted tier 1 for that text, under its grade's condition that L20 and L21
stand at tier 1 at filing, and does not warrant the corrected statement. It
covered the statement field, the Conventions
and Scope paragraphs, [_proof.md](_proof.md), `evidence/_index.md` less its
`verify/` row and `evidence/main.py` as they stood on that date, and recorded
four findings: the proof cites L20's proof page for the affine identity with
rho >= 0 and the descent inequality, and "the Terras bijection" for Step 4,
facts the premise statement fields do not state but which are elementary and
re-derived (F1, minor); `check_scan` in `evidence/main.py` counts a double
step-cap exhaustion as agreement, harmless in range (the maximum chi below 2^20
is 183 against a cap of 1000) but not failing loudly (F2, minor); the
statement's parenthetical "would not imply convergence" is a flat
non-implication that cannot be proved without a divergent-orbit model (F3,
note); and the proof's per-level-minima sentence is true at its endpoints while
the minima are not monotone in j (F4, note). Since that review, the proof's
per-level-minima sentence was reworded to state that the minima are not monotone
in j (F4), and its locator for rho >= 0 on L20's proof page was corrected from
step 0 to steps 0-1; neither changes a step. The statement's parenthetical on
convergence was corrected from "would not imply convergence" to
"is not known to imply convergence", the wording the earlier report recommends
(F3); that correction made the new frozen subject the 2026-10-07 review covers.
The remaining repairs the earlier review recommends (F1, F2) are an open Roadmap
item, each an edit to a reviewed byte disclosed here when made. The refutation
program against the audit is recorded walled at the
[[research/models_computation/sigma_chi_agreement_l22/doors/refute_class_audit/_index|refute_class_audit]]
door. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved on [_proof.md](_proof.md): per-class descent inequality
  with strict-monotonicity propagation, enumeration completeness via
  the Terras bijection, and the finite exact audit of all 1,166,059
  classes with n = 1 the unique tight point.
- [x] Tier 1: filed at `evidence/verify/refutation_review_2/` — the subject
  (the statement field, proof and evidence program as frozen on 2026-10-07)
  by date and paths, the fresh-context reviewer's report with its
  restatement, attacks and verdict refutation-failed, filed verbatim after
  the blind cycle, the reviewer's whole-number leg, the cycle's first grade
  (VOID, written before the report was filed), and the governing second
  grade PASS with its lift leg, by a grader distinct from author, reviewer
  and first grader. The earlier record `evidence/verify/refutation_review/`
  warranted tier 1 for the statement as it stood on 2026-09-18T14:25:53Z.
- [ ] The earlier review's recommended repairs, each an edit to a reviewed
  byte to be disclosed on the standing line when made: the proof page should
  cite L21's statement (prefix data and (iii)) in place of L20's proof page
  and prove rho >= 0 in one line (F1); `check_scan` in `evidence/main.py`
  should fail loudly on step-cap exhaustion, testing
  `chi is not None and chi == sigma` (F2). The third and fourth, the
  statement's parenthetical reading "is not known to imply convergence" (F3)
  and the proof's per-level-minima sentence not reading as monotone growth
  (F4), were made and are disclosed on the standing line.
  The 2026-10-07 review's Finding 1 suggests, as new evidence work, a
  mutation probe with a failing input in place of `check_mutations` leg (a),
  for example a planted literal least-member rule that the zero-violation
  check must reject. None affects the verdict.
- [x] Machine evidence green in both modes with mutation probes; refutation
  program walled at
  [[research/models_computation/sigma_chi_agreement_l22/doors/refute_class_audit/_index|refute_class_audit]].
- [ ] The chi <= 30 boundary: both continuations (a larger bounded range,
  published to chi <= 2592 and proved to chi <= 5754 at author standing by
  L6003; Terras's open coefficient stopping conjecture) held at
  [[research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30/_index|beyond_level_30]].
- [ ] No Lean declaration exists for this claim in this tree.

**Next:**
1. A larger bounded range needs no further audit of this kind: the
   agreement is published through chi <= 2592 (Literature above), and
   [[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|L6003
   proves it through chi <= 5754 at author standing from L6002's maximal
   first-dip carry]]. Raising K by this page's per-class enumeration
   (~x2.5 classes per dip level; K = 40 means 1,228,671,536 first-dip
   classes, about a thousand times the K = 30 audit) would add an exact
   per-class certificate, not range; an independent review of L6003 is
   the route to a reviewed larger range — beyond_level_30,
   continuation 1.
2. Any attack on Terras's full coefficient stopping conjecture needs an
   idea beyond per-class audits (infinitely many classes; margin
   positivity at all levels unproven) — beyond_level_30,
   continuation 2.

## Research

Approaches and exploratory work concerning L22 are collected in
[[research/models_computation/sigma_chi_agreement_l22/_index|its research collection]].
