---
name: theory/g2_divergence/z/L363_rotation_constant_budget
desc: |
  L363 (rotation-constant budget, M2 at A = 3 strict): every rotation
  of the aligned mid-cell profile w_mid(h,q) at a supercritical CF
  rung of log2 3 has word constant within factor 3q of the minimal
  3^(q-1), strictly, with margin 2^(-1/q) -- via an exact closed form
  for the deviation multiset (q consecutive integers ending at
  h - m_r) that holds convergent-free. Full profile order, argmax =
  previous convergent numerator, extremal ratio limits. Proved; the
  splice's M2 leg discharged.
tags: []
sources: []
id: L363
statement: |
  Conventions: L3 = log2 3 (irrational, since 2^a != 3^b for positive
  integers by parity); a supercritical convergent rung is a coprime
  pair (h, q) with h/q a continued-fraction convergent of L3 and
  3^q > 2^h (equivalently h/q < L3); (h', q') is the next convergent
  and (h-, q-) the previous; the aligned mid-cell profile is the
  length-h binary word w_mid(h,q)[n] = floor((2q(n+1)-1)/(2h)) -
  floor((2qn-1)/(2h)), n = 0..h-1, which has exactly q ones;
  rotations are left rotations rot_r(w) = w[r:] + w[:r]; for a binary
  word w of length h with q ones at positions j_0 < ... < j_{q-1},
  the word constant is c_w = sum_{i} 3^{q-1-i} 2^{j_i} (the affine
  constant of the T-side pricing of the word, named in-statement).
  Then: (LEMMA A, intercept shift) for every r in [0, h) and every n,
  rot_r(w_mid(h,q))(n) = floor((n+1)q/h + phi_r) - floor(nq/h +
  phi_r) with phi_r = (2qr - 1)/(2h) -- every rotation is a rational
  mechanical word with explicit, never-integer intercept. (LEMMA B,
  deviation-multiset closed form; needs only gcd(h,q) = 1 and
  q <= h, no convergent property) with m_r = ((qr - 1) mod h) + 1,
  the deviation multiset {j_i q - i h : i = 0..q-1} of
  rot_r(w_mid(h,q)) is EXACTLY the q consecutive integers ending at
  h - m_r, and within it j_i q - i h is the unique element congruent
  to -i h (mod q); hence |j_i - i h/q| <= (h-1)/q for every rotation
  at every coprime pair q <= h, with the global maximum (h-1)/q
  attained exactly once per pair, at the rotation r* = q^{-1} mod h;
  at supercritical rungs r* = h- (the previous convergent numerator)
  and (h-1)/q < h/q < L3 < 2. (THEOREM, M2 at A = 3 strict) at every
  supercritical convergent rung and EVERY rotation w of w_mid(h,q):
  3^{q-1} <= c_w and (q/2) 2^{-1/q'} 3^{q-1} < c_w <
  3q 3^{q-1} 2^{-1/q}; in particular c_w <= A q 3^{q-1} holds with
  A = 3, strictly, with margin 2^{-1/q}. (PROP P, complete profile
  order) at every supercritical rung with q' > q (all rungs except
  (1,1), where h = 1 makes the claims trivial), the h rotation
  constants c_r are STRICTLY DECREASING in m_r: unique argmax r* =
  q^{-1} mod h = h-, unique argmin r = 0, all pairwise distinct;
  (P1) the integer lower form 2 c_w > q 3^{q-1} holds for every
  rotation at every supercritical rung. (PROP L, extremal limits)
  along the supercritical ladder (q -> infinity) the extremal ratios
  c_w/(q 3^{q-1}) converge to 3/(2 ln 2) = 2.16404... (maximum, at
  m_r = 1) and 1/(2 ln 2) = 0.72135... (minimum, at m_r = h).
  CONSEQUENCE: with this rotation-constant budget supplied, the
  composed per-scale G2'-Z closure of the CANONICAL CORE -- the
  values-form kill of the canonical mechanical word at every value
  scale, priced by the splice program -- is conditional on the single
  remaining verification leg M1 (the general-consecutive-pair
  zero-window and demand package). [map: word-level exact integer
  combinatorics of the CF ladder of log2 3; c_w convention as stated]
status: proved
tier: 0
depends_on: [L328]
created: 2026-07-24T00:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/z/L363_rotation_constant_budget

[[theory/g2_divergence/z/_index|..]]

[[theory/g2_divergence/z/L363_rotation_constant_budget/_proof|_proof]]: Proof of L363: Lemma A by telescoping/periodicity of the
half-integer-shifted floor, Lemma B by the never-integer unit
interval and half-integer endpoints plus mod-q residue counting,
the A = 3 strict Theorem from the deviation block against the
convergent bound, Prop P from the 2^(1/q)-scaling brackets, and
Prop L in closed form.

[[theory/g2_divergence/z/L363_rotation_constant_budget/evidence/_index|evidence/]]: Machine evidence for L363: from-scratch derivation of the CF
ladder of log2 3 against the exact power oracle, exhaustive
Lemma A/B closed-form checks through rung (1054,665), the strict
A = 3 margins in q-th-power integer form, the profile order, the
published extremal-ratio ranges reproduced, convergent-free scope
on deterministic coprime pairs, and negative controls.

***

**Significance.** The splice program that prices a composed G2'-Z
closure -- one statement killing the zero-entropy slope-1/L3 schedule
class at all value scales from already-verified parts -- identified
exactly three missing lemmas: M1 (verification debt: the
general-consecutive-pair forms of the zero-window and demand lemmas),
M2 (the rotation-constant budget: an absolute A with
c_w <= A q 3^{q-1} for every rotation of the rung profile), and M3
(the full mechanical family, all intercepts). M2 was the program's
one genuinely NEW condition -- the named honest gap was the
one-position equidistribution clause -- and this claim discharges it
by proof, at A = 3 strict, with the equidistribution clause upgraded
from the asked-for bracket |j_i - i h/q| <= 2 to an exact closed form
for the whole deviation multiset. Why the budget matters: the crude
in-tree bound on the aligned rotation constant, bits(c_mid) <=
2h - q + 1 (about 1.37 h), forces a MULTIPLICATIVE demand on
consecutive rung word-lengths (h' >~ 1.37 h) that no effective
irrationality measure can supply (measures cap how close L3 sits to
rationals -- how LARGE the next denominator can be -- never how
small); under A = 3, bits(c_w) <= h + ceil(log2(3q)) for every
rotation, and rung availability collapses to an ADDITIVE form served
for every value scale by the CF recurrence h_{k+1} - h_k >= h_{k-1}
alone. Beyond M2 itself, the closed form makes the previously
only-measured facts theorems: the maximum deviation is exactly
(h-1)/q, once per rung, at the rotation indexed by the PREVIOUS
CONVERGENT NUMERATOR -- the extremal rotation renormalizes down the
CF ladder because it is the CF ladder -- and the full rotation
profile is totally ordered by the single index m_r.

**Statement repairs (explicit, vs the statement of record).** Two
repairs are made against the recorded row wording, both flagged at
filing: (1) the consequence clause is scoped to the CANONICAL CORE
of the composed closure -- the recorded wording ("the composed G2'-Z
closure is conditional on M1 alone") dropped that qualifier; the
full mechanical family (all intercepts) additionally needs M3, which
this claim does not touch. (2) The recorded row quotes the
equidistribution clause once as "<= 2 ... all coprime q <= h"; the
general coprime form is (h-1)/q ONLY (counterexample (h,q) = (7,2):
(h-1)/q = 3 > 2), and the < 2 refinement is where supercriticality
enters ((h-1)/q < h/q < L3 < 2). The statement above carries the
corrected scoping.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained: Lemma A by telescoping and h-periodicity of the
half-integer-shifted floor; Lemma B by trapping each one-position in
an open unit interval with never-integer endpoints, so the scaled
deviations land in an open length-q interval with HALF-INTEGER
endpoints -- exactly q consecutive integers -- and the mod-q residue
map finishes by counting; the Theorem by splitting each exponent
j_i - i L3 = d_i/q - i(L3 - h/q) against the convergent bound
0 < L3 - h/q < 1/(q q'); Prop P because the bracketing sums scale by
exactly 2^{1/q} per unit of m_r while the drift correction costs at
most 2^{-1/q'}; Prop L by closed-form evaluation of the brackets.
`evidence/main.py` re-verifies every clause in exact integer
arithmetic on the certified ladder (exhaustive rotations through
rung (1054, 665)), checks the strict-margin q-th-power integer forms,
the profile order, the extremal-ratio brackets against the published
floor-scaled ranges, Lemma A/B on deterministic random coprime
non-convergent pairs (the lemmas are convergent-free), and carries
negative controls (a flipped letter and a wrong-index formula are
caught).

**Certification of record (provenance, not re-run here).** The
author-time hostile certification verified Lemma A + Lemma B +
sharpness + r* = h- at every supercritical rung through
(16785921, 10590737) -- exhaustive in r for h <= 1054, sampled plus
special rotations beyond -- plus 131 distinct random coprime
non-convergent pairs exhaustively (200 draws, non-coprime skipped;
the recorded row's "200 random coprime pairs" wording is corrected
to this count), with the c-level strict-margin form checked in
exact integers up to 16.4-million-bit operands at the mega rung.
Four independent fresh-context adversarial passes re-derived every
clause by hand and re-certified on disjoint implementations, zero
mathematical defects; that history is recorded here as provenance
only and warrants nothing, as does the later review described under
Standing, of which only the harness is retained -- the row is
author-recorded.

**Fences.** Nothing here touches M1 (the general-pair zero-window and demand
package remains a named hypothesis of the composed closure -- see the
[[research/g2_divergence/z/rotation_constant_budget_l363/doors/m1_general_pair_debt/_index|m1_general_pair_debt]]
door) or M3 (the full-family leg -- see the
[[research/g2_divergence/z/rotation_constant_budget_l363/doors/m3_full_family/_index|m3_full_family]]
door). Lemmas A and B use only gcd(h,q) = 1 and q <= h; supercriticality enters
at the Theorem and after. Classical continued-fraction facts consumed
(consecutive convergents straddle an irrational; |h- q - h
q-| = 1; |L3 - h/q| < 1/(q q')) are named and re-derived where used in
_proof.md. The claim is word-level exact arithmetic: no orbit statement, no map
dynamics, no sign content.

**Effectivity companion (waypoint fold, provenance rider).** The
splice program also delivered, unconditionally, an explicit CF
growth bound for L3: q_{k+1} < 360 q_k^{133/10} (hence a_{k+1} <
360 q_k^{123/10}), by chaining the classical consecutive-convergent
inequality |L3 - h_k/q_k| < 1/(q_k q_{k+1}) against the effective
irrationality measure |L3 - h/q| > 1/(360 q^{143/10})
([[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], tier 1,
filed with exactly this bound as EIM(14.3, 360, 1); its provenance
grade -- primary-confirmed against the held Rhin 1987 Proposition
(p. 160; claims checked, proof not verified) -- is stated on its page
and travels with any consumption). What the bound is
for: it tames monster partial quotients, keeping the log2(3q_k)
correction in the availability arithmetic additively small at every
sufficiently large k, so the conditional closure's rung search is
COMPUTABLY bounded; it does not and cannot serve the lower-bound
side of availability. This bound is an unminted waypoint of the
splice program folded here as the budget's effectivity companion;
consumption trigger: any future load-bearing citation of the growth
bound itself (beyond this effectivity remark) mints it a row first.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L363 as the constant-budget discharge of its z lane: M2 settled at
A = 3 strict via the exact deviation-multiset closed form]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green in
quick and full modes, exact integer arithmetic throughout, floats nowhere. The
recorded statement supersedes the earlier draft-stage discharge of the same
budget (not filed as a claim in this corpus: a one-position-equidistribution
reduction with A = 4 certificate-only at two rungs) -- the closed form here
delivers A = 3 strictly at every rung with the draft's brackets as
corollaries. With M2 discharged, the composed per-scale
closure of the canonical core is conditional on M1 alone (see the
[[research/g2_divergence/z/rotation_constant_budget_l363/doors/m1_general_pair_debt/_index|m1_general_pair_debt]]
door for exactly what M1 states and where its proofs already live); the
fence-sentence face of G2'-Z is carried separately, by composition, at the
sibling claim [[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]] (the
ZK+- fence sentence, which needs neither M1 nor M2) -- the two routes are
complementary (this one carries the effective/quantitative face). The
[[research/g2_divergence/z/rotation_constant_budget_l363/doors/a13_overlap_transport/_index|a13_overlap_transport]]
door records why the once-hoped effective-side overlap ("~2^295 floor below the
computed b0 = 1000 ceiling") is arithmetic without composition.

Author-recorded (tier 0): no independent verification record (subject
revision, paths, verdict, grade) is retained under `evidence/verify/`.
This card describes an independent fresh-context refutation review --
the statement matched to the registry row with both declared repairs
scrutinized hardest and found genuine (the canonical-core scoping
restores the earlier record's own Part-III fencing; the
equidistribution correction verified by hand and machine via the (7,2)
counterexample, where (h-1)/q = 3 > 2); the full proof re-derived by
hand (Lemma A telescoping, Lemma B's never-integer trap and residue
bijection, the exponent split against 0 < L3 - h/q < 1/(qq'), Prop P's
2^{1/q}-scaling against the 2^{-1/q'} drift with the (1,1) edge, P1's
convexity step, Prop L's limits); both evidence modes green with three
mutation probes convicting red and fast; the doors matched to the
earlier record in every particular; and original attacks the filed
evidence never runs -- the CF ladder certified from scratch on the
power oracle, disjoint Lemma A/B and margin implementations exhaustive
through (84,53) and sampled at (1054,665), 60 random coprime pairs at
20x the primary's h-cap, the sharpness census, P1 at every rotation
through (1054,665) -- as having failed to refute the claim; twice the
verifier's own harness asserted a defect and the page's mathematics
corrected the harness (a determinant parity slip; the contrary r*
expectation at (84,53), where r* = 65 = the previous convergent
numerator, exactly as stated). The review's harness is retained
verbatim as
[[theory/g2_divergence/z/L363_rotation_constant_budget/evidence/verify/_index|verify]]
evidence, a reviewer leg without a report or grade, so it confers no
tier.

## Roadmap

- [ ]
  [[research/g2_divergence/z/rotation_constant_budget_l363/doors/m1_general_pair_debt/_index|m1_general_pair_debt]]
  -- verification debt, not open mathematics: the proofs are filed at L441
  (author-recorded, tier 0); a verified grade there, not yet on record, sheds
  the canonical core's last hypothesis.
- [ ]
  [[research/g2_divergence/z/rotation_constant_budget_l363/doors/m3_full_family/_index|m3_full_family]]
  -- extend the per-scale kill to the full mechanical family (branches M3-a and
  M3-b; quadratic supply certified infeasible).
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, verdict)
  and a distinct grader's grade retained under `evidence/verify/`; the
  retained reviewer harness there is a leg, not a report.

**Next:**

1. [[research/g2_divergence/z/rotation_constant_budget_l363/doors/m1_general_pair_debt/_index|m1_general_pair_debt]]
   -- the verification pass the door owes is not on record:
   [[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441 is
   author-recorded (tier 0); its card describes a refutation review
   re-deriving Lemma S, Lemma D, and Theorem L with the exact per-scale
   sweep, of which only the reviewer's harness is retained]]; the remaining
   cost of the canonical-core composed closure is a graded verification of
   that package and a statement of record.
2. [[research/g2_divergence/z/rotation_constant_budget_l363/doors/m3_full_family/_index|m3_full_family]]
   -- start with M3-b's unmeasured longest-run probe (the cheaper branch; M3-a's
   CF-growth clause is open Diophantine terrain).

## Research

Approaches and exploratory work concerning L363 are collected in
[[research/g2_divergence/z/rotation_constant_budget_l363/_index|its research collection]].
