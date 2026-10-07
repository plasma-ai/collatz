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
  open; it would imply no nontrivial positive cycles and would not
  imply convergence). [map: shortcut T]
status: proved
tier: 1
depends_on: [L20, L21]
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T19:38:23Z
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
structure ([[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]), and a
finite exact audit re-run here from scratch. Machine evidence green in quick and
full modes: total and per-level class counts (1,166,059 at the 19 Beatty levels,
equal to the DP prediction), every margin positive with per-level minima
matching (2 at j = 1, 4 at j = 2, 24,159,191,040 at j = 29), the unique tight
point at n = 1, a whole-number scan sigma = chi to 2^20 (full), and mutation
probes (a threshold shifted by one member and a dropped dip level are both
caught). The whole statement survived an independent fresh-context
refutation-charge review as of 2026-09-18T14:25:53Z (reviewer: fresh-context
session, Claude Fable 5.1; verdict **refutation-failed**), graded **PASS** by a
separately spawned fresh-context grader (Claude Fable 5.1), distinct from author
and reviewer; the record is retained under
[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, the legs with their rerun lines and the dependency
reading. The review restated the theorem with its quantifier and the four
asserted facts, ran eight attacks, re-derived by hand sigma >= chi from the
affine identity with rho >= 0 and the class-to-integer transfer, reran the
author evidence in both modes (10 and 12 checks, exit 0), and rebuilt the claim
by a route sharing no primitive with this page: enumeration over parity words
with residues built through the inverse map and rho in closed form, every one
of the 1,166,059 classes confirmed by iterating T at its audited member and at
5,900 further members, the 19 levels, the per-level minima and the unique tight
point reproduced exactly; an own-code scan to 2^24 with zero violations; every
n <= 2^22 with chi(n) <= 30 landing in an enumerated class at level chi(n) and
never below its audited member; the cycle half of the conjecture parenthetical
proved; and nine planted controls on the author harness. The grader re-derived
both load-bearing steps, reran the author evidence, the reviewer's legs and the
controls, and confirmed every asserted integer by a third route of its own (a
residue DFS carrying T^j(r) with no rho recurrence, `grader_audit.py`). Four
findings, none a counterexample or an unproved load-bearing step: the proof
cites L20's proof page for the affine identity with rho >= 0 and the descent
inequality, and "the Terras bijection" for Step 4, facts the premise statement
fields do not state but which are elementary and re-derived in the report, the
theorem needing only that parity words are constant on classes (F1, minor);
`check_scan` in `evidence/main.py` counts a double step-cap exhaustion as
agreement, harmless in range (the maximum chi below 2^20 is 183 against a cap
of 1000) but not failing loudly (F2, minor); the statement's parenthetical
"would not imply convergence" is a flat non-implication that cannot be proved
without a divergent-orbit model, the defensible wording being "is not known to
imply convergence" or "does not by itself exclude divergent orbits", while the
companion "would imply no nontrivial positive cycles" is correct under this
card's convention, and the grade reads the parenthetical as a wording note
about the open conjecture, outside the theorem (F3, note); and the proof's
"minimum margin per level runs 2 at j = 1, 4 at j = 2, up to 24,159,191,040 at
j = 29" is true at its endpoints while the per-level minima are not monotone in
j (F4, note). The grade's PASS is the tier-1 acceptance: this card cites the
grade (`grade.md`) and the report (`report.md`) and asserts no tier of its own.
It covers the statement field, the Conventions and Scope paragraphs,
[_proof.md](_proof.md), `evidence/_index.md` less its `verify/` row and
`evidence/main.py` as they stood on 2026-09-18T14:25:53Z: since that date
this folder has changed only in this card's tier line, `updated:` stamp and
body, the `verify/` row and `updated:` stamp of `evidence/_index.md`, the added
`verify/` pages and record, and the two [_proof.md](_proof.md) edits disclosed
next. On 2026-10-07 the proof's per-level-minima sentence was reworded to
state that the minima are not monotone in j (F4), and its locator for
rho >= 0 on L20's proof page was corrected from step 0 to steps 0-1; neither
changes a step. The remaining repairs the review recommends (F1-F3) are an
open Roadmap item, each an edit to a reviewed byte disclosed here when made.
Dependency reading:
`depends_on: [L20, L21]`; both read proved, tier 1, no stale mark as of
2026-09-18T14:25:53Z and read the same in the live ledger at this filing; their
own acceptances (L20's record, of 2026-09-18T09:03:29Z, and L21's, of
2026-09-18T12:20:51Z) precede this one, cited claims before the citing claim.
The proof takes from L20 the affine identity with rho >= 0 and the descent
inequality n d_p > rho_p, and from L21 the Beatty dip levels (ii) and the n = 1
datum (iii), all re-derived in the report and by the grader. The grade's first
condition is that L20 and L21 stand at tier at least 1 with no stale mark at
filing, which they do; should either later fall to tier 0 for want of a retained
record rather than by refutation, the acceptance stays in force and this card
discloses the premise's live standing; should either be refuted or its proof
fail, the grade's (e) reading no longer holds and this claim becomes stale until
re-verified as a whole. No excluded material reached the reviewer; the grade
records no exposure. The refutation program against the audit is recorded
walled at the
[[research/models_computation/sigma_chi_agreement_l22/doors/refute_class_audit/_index|refute_class_audit]]
door. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved on [_proof.md](_proof.md): per-class descent inequality
  with strict-monotonicity propagation, enumeration completeness via
  the Terras bijection, and the finite exact audit of all 1,166,059
  classes with n = 1 the unique tight point.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` — the subject by
  date and paths, the fresh-context reviewer's report with its
  restatement, attacks and verdict refutation-failed, the reviewer's legs and
  planted controls with recorded outputs, the grader's check, and the grade
  PASS by a grader distinct from author and reviewer.
- [ ] The review's recommended repairs, each an edit to a reviewed byte to be
  disclosed on the standing line when made: the proof page should cite L21's
  statement (prefix data and (iii)) in place of L20's proof page and prove
  rho >= 0 in one line (F1); `check_scan` in `evidence/main.py` should fail
  loudly on step-cap exhaustion, testing `chi is not None and chi == sigma`
  (F2); the statement's parenthetical should read "is not known to imply
  convergence" or "does not by itself exclude divergent orbits" (F3). The
  fourth, the proof's per-level-minima sentence not reading as monotone
  growth (F4), was made on 2026-10-07 and is disclosed on the standing line.
  None affects the verdict.
- [x] Machine evidence green in both modes with mutation probes; refutation
  program walled at
  [[research/models_computation/sigma_chi_agreement_l22/doors/refute_class_audit/_index|refute_class_audit]].
- [ ] The chi <= 30 boundary: both continuations (compute-only bound raising;
  the open full coefficient stopping conjecture) held at
  [[research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30/_index|beyond_level_30]].
- [ ] No Lean declaration exists for this claim in this tree.

**Next:**
1. Raise the bound K past 30 when a consumer needs it (pure compute,
   ~x2.5 classes per dip level; K = 40 is minutes) — beyond_level_30,
   continuation 1.
2. Any attack on the full coefficient stopping conjecture needs an
   idea beyond per-class audits (infinitely many classes; margin
   positivity at all levels unproven) — beyond_level_30,
   continuation 2.

## Research

Approaches and exploratory work concerning L22 are collected in
[[research/models_computation/sigma_chi_agreement_l22/_index|its research collection]].
