---
name: theory/wall/foundations/L289_exact_mahler_data
desc: |
  L289 (exact Mahler data): binomial-coefficient data of C-orbit
  observables on Z_2 -- parity indicator and the C-step at decay
  slope exactly 1; cylinder indicators with exact rational
  generating function and level-m tail slope at least 1/2^(m-1);
  the one-step composition operator U on Mahler coefficients,
  row-finite with band 3k+1 (no U-stable window with K >= 1); the
  slope dictionary making residue level a
  coefficient-TAIL invariant. Proved infrastructure beside L290,
  whose proof cites none of it. Map: C on Z_2.
tags: []
sources: []
id: L289
statement: |
  C is the charter map, C(x) = x/2 on 2Z_2 and 3x + 1 on 1 + 2Z_2,
  continuous on Z_2 (each branch is affine on its clopen residue
  class). By Mahler's theorem every continuous f : Z_2 -> Q_2 has a
  unique uniformly convergent expansion f(x) = sum_{k>=0} c_k(f)
  binom(x,k) with c_k(f) -> 0 2-adically and c_k(f) = (Delta^k f)(0)
  = sum_{j<=k} (-1)^(k-j) binom(k,j) f(j). (1) PARITY INDICATOR:
  pi_1 := 1_{1+2Z_2} has c_0 = 0 and c_k(pi_1) = (-1)^(k-1) 2^(k-1)
  for k >= 1, with v_2(c_k) = k - 1 exactly: decay slope exactly 1.
  (2) THE C-STEP: C(x) = x/2 + (5x/2 + 1) pi_1(x) pointwise on Z_2,
  with c_0(C) = 0, c_1(C) = 4, and c_k(C) = (-1)^(k-1) 2^(k-3)
  (5k + 4) for k >= 2; hence v_2(c_k(C)) = k - 3 + v_2(5k + 4), and
  since 5k + 4 is odd for odd k the decay slope of C is exactly 1.
  (3) CYLINDER INDICATORS AND THE SLOPE DICTIONARY: for m >= 1 and
  0 <= r < 2^m, f = 1_{r + 2^m Z_2} has integer Mahler coefficients
  with exact rational generating function sum_k c_k(f) T^k =
  T^r (1+T)^(2^m - r - 1) / ((1+T)^(2^m) - T^(2^m)), and the
  valuation lower bound v_2(c_k(f)) >= ceil((k - 2^m + 1)/2^(m-1))
  for all k with c_k != 0: the tail decays 2-adically at slope at
  least 1/2^(m-1). The level of a locally constant function is
  therefore an invariant of the coefficient TAIL; no finite set of
  Mahler coefficients constrains it. (The lower bound is the proved,
  load-bearing content; that the slope is EXACTLY 1/2^(m-1) is
  exact for m = 1 by (1) and machine-attested for m <= 4 -- the
  bound is attained with equality at >= 140 of the first 200
  coefficients of the r = 0 cylinder -- with the general
  Newton-polygon argument sketched in the proof and load-bearing
  nowhere.) (4) THE ONE-STEP COMPOSITION OPERATOR: (Uf)(x) :=
  f(C(x)) acts on Mahler coefficients as the explicit integer
  matrix c_k(Uf) = sum_{m<=3k+1} U_{k,m} c_m(f) with U_{k,m} =
  sum_{j<=k} (-1)^(k-j) binom(k,j) binom(C(j), m), and: (4a) BAND:
  U_{k,m} = 0 for m > 3k + 1, so the first K+1 coefficients of
  f o C depend only on the first 3K+2 coefficients of f; (4b)
  ITERATES: the first K+1 coefficients of f o C^n depend only on
  the first g^n(K)+1 coefficients of f, g(K) = 3K + 1, g^n(K) =
  3^n K + (3^n - 1)/2 -- one C-step triples the coefficient window
  and no finite window is U-stable; (4c) COLUMNS DECAY: for fixed
  m, U_{k,m} -> 0 2-adically as k -> infinity; (4d) TWO-BRANCH
  BOOKKEEPING: f o C = (1 - pi_1)(f o h) + pi_1 (f o g) with
  h(x) = x/2, g(x) = 3x + 1, governed by the exact finite binomial
  transforms binom(2y, m) = sum_{j=ceil(m/2)}^{m} binom(j, m-j)
  2^(2j-m) binom(y, j) and binom(3y+1, m) = sum_j binom(y, j)
  (t_j(m-j) + t_j(m-1-j)) with t_j(n) := [T^n](3 + 3T + T^2)^j
  [map: C on Z_2; the shared tools package fixes the map
  definitions]
status: proved
tier: 1
depends_on: [L30]
created: 2026-07-23T21:30:00Z
updated: 2026-10-07T22:44:07Z
---

# theory/wall/foundations/L289_exact_mahler_data

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L289_exact_mahler_data/_proof|_proof]]: Proof of L289 (exact Mahler data): (1) via the continuous
extension of u^x and u = -1; (2) from (1) by the multiplication
rule for x binom(x,k); (3) by summing the finite-difference
formula into a rational generating function, then strong
induction through Kummer's theorem for the valuation bound; (4)
by exchanging the finite-difference sum with the Mahler series
and reading the band off binom(C(j), m) = 0 for m > C(j).

[[theory/wall/foundations/L289_exact_mahler_data/evidence/_index|evidence/]]: Machine evidence for L289: the parity and C-step closed forms
with exact valuations against finite differences, the cylinder
generating functions with the level-m valuation bound and exact
attainment counts (199/148/145/140 for m = 1..4), the operator
band and composition identity on parity and level-2 data, the
two-branch binomial transforms, and the window-growth formula.

***

**Significance.** The exact-data infrastructure of the Mahler/Fourier
lens on the charter map: what one C-step does to binomial
coefficients, exactly. The three closed forms (1)-(3) and the
operator (4) turn "analyze C through coefficient expansions" from a
hope into bookkeeping -- the coefficient-side companion of
[[theory/wall/foundations/L290_mahler_windows_level_blind/_index|L290]],
which proves that every finite Mahler/Fourier window is level- and
size-blind by residue, itinerary and character arguments and cites no
step of this page. Two structural facts carry the coefficient-side
picture. First, the slope dictionary of (3): residue level m
forces tail-decay slope at least 1/2^(m-1) in Mahler data (attained
for m <= 4 by machine check), so the level of a locally constant
observable is TAIL data -- no functional of finitely many
coefficients determines it or bounds it above (a finite prefix can
bound it below; F1 under Standing). Second, the band of (4): U is
row-finite with window growth K -> 3K + 1 per step (the
coefficient-side shadow of the odd branch's multiplication by 3), so
no finite coefficient window with K >= 1 is stable under composition
with C (the constants' window K = 0 is fixed; F2 under Standing) --
matching the fact that C is not locally constant at any finite
level.

**Conventions.** C is the charter map on Z_2, C(x) = x/2 on 2Z_2 and
3x + 1 on 1 + 2Z_2; the shared `tools` package fixes the map
definitions (the package's `collatz_c` is the Z+ restriction; the
2-adic extension applies the same residue-branch formula and is
continuous, per
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]], the one
consumed dependency). Everything on this page is a statement about
functions on Z_2; integers appear only as dense evaluation points
for finite differences. Cited background, not re-derived: Mahler's
theorem (the expansion and the finite-difference coefficient
formula) and Kummer's theorem (v_2(binom(2^m, i)) = m - v_2(i) for
0 < i < 2^m). Everything else stated as proved is proved on
[_proof.md](_proof.md) from those two citations by exact algebra.

**Scope.** The load-bearing content of (3) is the valuation LOWER
bound (level m forces tail slope >= 1/2^(m-1)) together with the
realization that natural level-m observables attain it; downstream
consumers (the level-blindness kill of L290) use only the lower
bound. Sharpness -- that the slope is not better than 1/2^(m-1) --
is exact for m = 1 by (1), machine-attested with exact valuations
for m <= 4 (equality at >= 140 of the first 200 coefficients of the
r = 0 cylinder), and sketched in general on [_proof.md](_proof.md) via
the Newton polygon of the denominator's roots (v_2(zeta - 1) =
1/2^(j-1) for zeta of exact order 2^j); it is load-bearing nowhere
on this page or downstream. This page makes no claim across the
shift/integer wall: no statement here constrains which integers an
orbit visits -- that boundary is the subject of L290.

**Area frame.** [[theory/wall/_index|The wall chapter carries this claim
inside its Mahler-grading wall as the exact-data infrastructure
beside the brick: the slope dictionary and the row-finite band are
the coefficient-side reading of the level-blindness kill, proved
bookkeeping rather than an impossibility of its own]].

**Standing.** Proved at tier 1 by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full
modes -- the closed forms (1)-(2) against finite differences, the
generating function and valuation bound of (3) for m <= 4 at every
residue with the attainment counts, the band and the composition
identity of (4) on parity and level-2 cylinder data, the two binomial
transforms of (4d), and the window-growth formula of (4b). The whole
statement survived an independent fresh-context refutation-charge
review as of 2026-09-18 (reviewer: fresh-context session,
Claude Fable 5.1; verdict **refutation-failed**), graded **PASS** by a
separately spawned fresh-context grader (Claude Fable 5.1), distinct
from author and reviewer; the record is retained under
[[theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer
and the grader by role and model, the grade's five conditions, the
readings under which the acceptance covers the consequence glosses,
and the dependency row as read and as live. The review ran eleven
attacks: (1) re-derived through u^x and through the direct
finite-difference sum; (2)'s multiplication rule, series regrouping
and hand values c_2 = -7, c_3 = 19, with the k = 1 edge; the (3)
generating function re-derived and recomputed by polynomial powering
modulo x^(2^m) - 1 with series-times-denominator verification for
m <= 7; the (3) valuation-bound induction re-derived, its second case
closed by the odd part being >= 3, and a counterexample search over
m <= 6, every residue and k <= 600 (none found); the (3) consequence
sentence; the sharpness parenthetical under both index conventions;
(4)'s exchange of sums, band, iterates, columns and both transforms
as polynomial identities at 60 rational points including negative and
non-integer y; the (4b) gloss; the version of Mahler's theorem used;
the premise use; and the author evidence rerun in both modes with
eleven planted controls, ten caught with the failing check named and
the eleventh (a loosened lower bound) passing as a lower-bound check
must. The grader re-derived the generating function, the recurrence
and the valuation-bound induction, spot-checked the other displays,
recomputed by a third route (the recurrence seeded by direct values,
m <= 5, k <= 300), reran the evidence, the reviewer's leg and the
controls, and ruled on the findings. Six findings, none touching a
displayed formula, closed form, valuation, generating function, lower
bound, band, iterate formula, decay statement or binomial transform.
F1 (minor, not load-bearing): the (3) sentence "no finite set of
Mahler coefficients constrains it" is false read literally -- the
prefix (c_0, c_1, c_2) = (0, 1, -1) is realized by the level-2
function with values 0, 1, 1, 0 on 0..3 and by no level-1 function
(every a + b pi_1 has c_2 = -2 c_1), so a finite prefix can bound the
level from below, and the section's own m = 1 bound is that
constraint in contrapositive; the acceptance covers the sentence
under the grader's operative reading, that no finite set of
coefficients determines the level or bounds it above, which is true
by the reviewer's construction (f + 1_{(2^L - 1) + 2^L Z_2} shares
c_0..c_K with f and has level L whenever 2^L - 1 > K and L exceeds
the level of f), the tail-invariance half being true because two
locally constant functions with equal tails differ by a constant. F2
(minor, degenerate edge, not load-bearing): the (4b) gloss "no finite
window is U-stable" has the counterexample K = 0 (U_{0,m} = [m = 0],
so c_0(f o C) = c_0(f): every composition operator fixes constants);
the acceptance covers it for windows K >= 1, where it is true by
U_{k,3k+1} = 1 at odd k (or by U_{k,1} = c_k(C) != 0); the
neighboring "triples the window" is approximate (3K + 2, not 3K + 3)
and the displayed g^n(K) is exact. F3-F6 are cosmetic: the (2)
valuation law and its odd-k sentence inherit k >= 2 from their
antecedent (at k = 1 the law would read -2 while v_2(c_1) = 2), and
the acceptance reads them for k >= 2; in (4d) f o h is defined on
2Z_2, where the identity uses it, and the acceptance reads it there;
the ">= 140 of the first 200 coefficients" count is taken by the
evidence over 2^m <= k <= 200 and holds under both index conventions
(199/148/145/140 and 199/149/148/148); "level" is undefined in the
statement (the least m with f constant on classes mod 2^m is the
reading used), and the Conventions sentence "everything else stated
as proved is proved on _proof.md" is slightly too broad given F1 and
F2. The reviewer's wording repairs ("determines" for "constrains"
with the two-line construction; "no finite window with K >= 1 is
U-stable" with the one-line witness; explicit k >= 2 and odd k >= 3;
"with f o h read on 2Z_2"; a definition of level) are recorded, not
applied: the statement field, the Conventions and Scope paragraphs,
[_proof.md](_proof.md), `evidence/_index.md` and `evidence/main.py`
are the reviewed bytes and are byte-identical to their text of
2026-09-18 (still so on 2026-10-03), so the current text is the
reviewed text; each repair is an edit to a
reviewed byte and, when made, is a new frozen statement that this
record does not warrant, handled under the corpus rules for changing
a statement after acceptance and disclosed on this standing line. The
grade's PASS is the tier-1 acceptance: this card cites the grade
(`grade.md`) and the report (`report.md`) and asserts no tier of its
own. The grade's fourth condition: L30, the one consumed premise, is
used only for the continuity of C on Z_2, which L30's statement
asserts and the proof re-derives inline; L30 stood at tier 1 with no
stale mark as of 2026-09-18 and in the live ledger at this filing, its
own acceptance filed first (on 2026-09-18, under
[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review/_index|its record]])
and this one after it; if L30 later falls to tier 0 for want of a
retained record, this acceptance stays in force and this card
discloses L30's live standing. The record page discloses, in one
sentence, a contract blemish the grader recorded without voiding the
report (seven named checklist patterns without a line of their own
in the report's part (b), the grader's own verdicts supplied in the
grade), and the reviewer's read-set exposure (the assignment's scope
summary and suggested attack surfaces) with the grader's immaterial
ruling. The verification demand for the pair with L290 is discharged
for L289 alone by this record; L290 remains its own subject, and its
card's paraphrase of the (3) gloss is flagged for L290's own review.
The one door is the undeveloped transfer-operator variant; the
sharpness of (3) is deliberately not a door -- nothing anywhere needs
it. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved: the closed forms (1)-(3) and the operator (4), by exact
  algebra from the two cited classical inputs (Mahler, Kummer)
  ([_proof.md](_proof.md)).
- [x] Machine evidence green in quick and full modes; slope attainment
  machine-attested for m <= 4 and load-bearing nowhere -- consumers
  use only the valuation lower bound.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject revision and paths, the fresh-context reviewer's report
  with its restatement, eleven attacks and verdict refutation-failed,
  the reviewer's leg and eleven planted controls with outputs captured
  at filing, the grader's third-route check, and the grade PASS by a
  grader distinct from author and reviewer, under five conditions met
  at filing and disclosed in Standing. This discharges, for L289
  alone, the demand for independent adversarial verification of the
  pair (this page together with L290, which lists it in depends_on)
  recorded on L290's
  [[research/wall/foundations/mahler_windows_level_blind_l290/doors/estate_verification/_index|estate_verification]]
  door; L290 remains its own subject.
- [ ] The review's wording repairs, each an edit to a reviewed byte
  and together a new frozen statement needing its own review when
  made, disclosed on the standing line: "determines" for "constrains"
  in (3), with the two-line construction added to the proof (F1);
  "no finite window with K >= 1 is U-stable" in (4b), with the witness
  U_{k,3k+1} = 1 at odd k (F2); "for k >= 2" and "odd k >= 3" written
  explicitly in (2) (F3); "with f o h read on 2Z_2" in (4d) (F4); a
  definition of the level of a locally constant function (F6). None
  affects the verdict.
- [ ]
  [[research/wall/foundations/exact_mahler_data_l289/doors/transfer_operator_variant/_index|transfer_operator_variant]]
  (dormant): the predecessor-sum operator's exact Mahler matrix, undeveloped for
  lack of a consumer.

**Next:**

1. L290's own review: the pair demand on its estate_verification door
   stands for L290, whose card prose paraphrasing the (3) gloss is
   flagged for that review.
2. Make the wording repairs above as one statement edit and commission
   the fresh review of the repaired statement.
3. Open the transfer-operator variant only if a tail-functional
   consumer appears that genuinely needs backward (spectral) data.

## Research

Approaches and exploratory work concerning L289 are collected in
[[research/wall/foundations/exact_mahler_data_l289/_index|its research collection]].
