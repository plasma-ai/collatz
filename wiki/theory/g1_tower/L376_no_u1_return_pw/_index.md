---
name: theory/g1_tower/L376_no_u1_return_pw
desc: |
  L376 (THEOREM NO-U1-RETURN-PW, the u = 1 gate leg): the
  mantissa-return kill priced by the fenced PW measure. Below the
  10^100 fence the clause is elementary — Dirichlet-quality best
  approximation plus certified integer computation, no transcendence
  input; kappa = 57 integer-optimal (56 fails at q_13). Coverage is
  the exact hyperbola O E < 2^F ln2/57; benchmark kill 2^47 against
  2^295 under the far clause alone. Proved; map: T.
tags: []
sources: []
id: L376
statement: |
  Anchor convention on the shortcut map T (T(x) = (3x+1)/2 for odd
  x, x/2 for even): an anchor is an odd point x with depth
  d = v_2(x+1) and mantissa m = (x+1)/2^d (odd); a u = 1
  (mantissa-return) anchor pair A -> B is a segment
  x_0 -> ... -> x_N with N >= 1, both ends anchors and m_B = m_A,
  O odd steps, E = N - O even steps, every segment value
  >= X_f >= 1. Let
  L3 = log2(3) with continued-fraction convergents p_k/q_k, and let
  Q_57 = q_217 - 1 (107 digits, > 10^100). THEOREM NO-U1-RETURN-PW:
  E >= 1 always, and (a) [fenced clause — elementary, no
  transcendence input] if O <= Q_57 then log2 X_f < log2 O +
  log2 57 + log2 E + 53/100 <= log2 O + log2 57 + log2(N+2) +
  53/100; (b) [far clause, all O, consuming the L328 depth law
  eim(14.3, 360, 1)] log2 X_f < (133/10) log2 O + log2 360 +
  log2(N+2) + 53/100. kappa = 57 is integer-optimal below the
  fence: 56 fails at q_13 = 190537. Coverage (contrapositive of
  (a)): on any orbit whose values all exceed 2^F, every u = 1
  return with O <= Q_57 and O(N+2) < 2^{F-53/100}/57 (E-form:
  O E < 2^F ln2/57, strictly wider) is impossible. Benchmark
  N = O = 10^6: threshold in (46.2259, 46.2261) — kill at
  X_f >= 2^47, against 2^295 under clause (b) alone. [map: T]
status: proved
tier: 1
lean: Collatz.L376.claim
depends_on: [L328]
created: 2026-07-23T20:40:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/g1_tower/L376_no_u1_return_pw

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L376_no_u1_return_pw/_proof|_proof]]: Proof of L376 (THEOREM NO-U1-RETURN-PW): LEMMA PW (the fenced
measure — a best-approximation sandwich, elementary), the certified
CF instantiation for log2(3) (kappa = 57 below q_217,
integer-optimal), LEMMA D (the u = 1 dictionary in +1
coordinates), and the five-line theorem chain with both clauses
and the benchmark brackets.

[[theory/g1_tower/L376_no_u1_return_pw/coverage|coverage]]: The exact coverage law of L376 and its honesty ledger: the
hyperbola slice tables (the floor, not the fence, is binding —
coverage grows as sqrt(2^F)), the scaling-free refutation of the
inflated coverage claim, the kappa staircase with the worst-slot
and two-worst-slots facts, the reduction-collapse table, and the
fence-degradation ladder with its pinned displayed values.

[[theory/g1_tower/L376_no_u1_return_pw/evidence/_index|evidence/]]: Machine evidence for L376: the certified CF of log2(3) with the
fence facts, the exhaustive fenced-measure sweep below q_14, the
kappa = 57 optimality certificate, the benchmark and coverage
tables by exact integer comparison, the reduction-collapse N*
values, and LEMMA D validated on real T-orbit windows.

***

**Significance.** This is the gate leg of the u = 1 lane: the
theorem that prices every mantissa return against the orbit's value
floor, with the working clause bought entirely inside the corpus.
The mechanism is the Archimedean smallness of the window form
against the floor-adic transfer: a mantissa return forces the exact
integer-rational identity 2^{N'} = 3^O P (the +1 carry makes the odd
step exact in y = x + 1 coordinates), P > 1 puts the linear form
N' ln2 - O ln3 strictly on the upper side, the value floor caps it
above by E/(X_f + 1), and a Diophantine floor caps it below. Below
the fence Q_57 the floor is LEMMA PW — a best-approximation sandwich
at Dirichlet quality, kappa = 57 certified by integer computation
alone — so clause (a) consumes no transcendence input; above the
fence the area's depth law
([[theory/g1_tower/L328_rhin87_effective_measure/_index|L328, supplying the
effective irrationality measure eim(14.3, 360, 1) that clause (b)
consumes]]) takes over at exponent 14.3. At the benchmark the kill
threshold drops from 2^295 to 2^47 (about 6.4x in the exponent); the
reduction collapse of N* in [coverage.md](coverage.md) section 3 is
about 7.3x, tending to 14.3/2 = 7.15. The fence is never the binding
constraint — the floor is: coverage grows only as sqrt(2^F). What the theorem leaves alive
is exactly the above-hyperbola region (large-E returns), collapsed
by [[theory/g1_tower/L377_u1_residual_collapse/_index|L377]], and the
u >= 2 face with (t1), which ride
[[theory/g1_tower/L381_u2_collar/_index|L381]].

**Pages.** [_proof.md](_proof.md) carries LEMMA PW, LEMMA D (the
u = 1 dictionary in +1 coordinates), the theorem, the certified CF
facts, and the kappa-optimality certificate.
[coverage.md](coverage.md) carries the exact coverage law and its
slice tables, the kappa staircase (the O-adaptive sharpening and the
worst-slot honesty), the reduction-collapse table, and the
fence-degradation ladder with its pinned displayed values.

**How to verify.** The proof is two elementary lemmas and five lines
of algebra; the load is in the certified computation.
`evidence/main.py` certifies the continued fraction of log2(3)
through index 530 from an exact enclosure (dual-bracket agreement),
pins the fence facts (max quotient 55 through index 217 at a_14 and
a_46; first exceedance a_218 = 100; q_217 > 10^100 with 107 digits),
runs the fenced measure exhaustively over 1 <= q < q_14 = 10590737
(--quick stops at 3e5, past the binding site q_13 = 190537),
certifies kappa = 57 integer-optimality (56 fails at q_13, margin
brackets c_13 = 56.394 > c_45 = 55.753), re-derives the benchmark
brackets (46.2259, 46.2261) and (294.03, 294.05) and the constant
53/100 > log2(1/ln2), recomputes the coverage tables by pure integer
power comparison, the reduction-collapse N* values by exact
bisection, and validates LEMMA D end-to-end on mantissa-return pairs
harvested from real T-orbits. Exact integer and Fraction arithmetic
throughout; negative controls with teeth.

**Current standing.** Proved at tier 1. The whole statement survived
an independent fresh-context refutation-charge review as of 2026-09-18
(reviewer: fresh-context session, Claude Fable 5.1),
graded **PASS** by a separately spawned fresh-context grader (Claude
Fable 5.1); the record is retained under
[[theory/g1_tower/L376_no_u1_return_pw/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer
and the grader by role and model, and the dependency rows read. The
reviewer disclosed that displaying the card whole exposed its body
beyond the statement (the grader's ruling names the Current standing
prose, which then recounted earlier unretained passes; the printed
file also carried the Roadmap's tier-1 item, the Significance and the
How to verify paragraphs); the grader ruled the exposure "**not a
contamination.** The claim card is the claim's canonical page and is
inside the exact subject; its standing prose is committed corpus text,
not the author's private plans, memory, motivating narrative, or a
sibling verdict. It contains no mathematical content beyond
`_proof.md` and `coverage.md`, no attack, and no verdict detail that
could steer a review", and the record's filing page states the ruling.
The review re-derived LEMMA PW (with the k = 0 corner) and LEMMA D,
confirmed the fenced measure on the entire fence q < q_217 by a
convergents-plus-Legendre route sharing no primitive with
`evidence/main.py`, searched 30,425 real mantissa-return pairs for a
counterexample, and reproduced every quoted constant, bracket and
table value; its verdict is **refutation-failed**. The grade made the
acceptance the tier-1 warrant of the whole statement at the moment
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328, the depth
law clause (b) consumes]] stands at tier at least 1 with no stale
mark, promoted first: L328's own record was filed and its card set to
tier 1 in the same landing as this one, in the order L328 then L376,
recorded on both cards, so the acceptance is in force; this card
cites the grade and asserts no tier of its own. Clause (a) is
elementary end-to-end; clause (b) consumes exactly L328's statement
field (the two-sided strict measure applied once at (N', O)), and any
caveat riding that claim's source measure rides here too. The
two-worst-slots fact, the refutation scope, the fence-degradation
ladder, and the scaling-free coverage refutation are stated in
[coverage.md](coverage.md) as standing fact. The
reviewed text is the current text of the statement and of the
evidence; [_proof.md](_proof.md) and [coverage.md](coverage.md)
differ from it, apart from mechanical maintenance, only by the grade's
fifth condition: the lists of partial quotients exceeding 55 in
_proof.md section 1 and coverage.md section 4 are completed with
a_267 = 75 (the review's Finding 2), and coverage.md section 3 labels
the ~4.25e9 reach as the (N+2)-form return-natural slice rather than
"at natural E" (Finding 4). Neither is load-bearing, and no ladder
constant or table value moves. Statement hygiene: the statement needs
no X_f >= N hypothesis, and E >= 1 is a consequence, not a hypothesis.
The declaration named in the `lean:` field, `Collatz.L376.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its clause (b) consumes the Lean
proof of L328's measure. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
Lean proof warrants no tier of its own and the tier stays as recorded.

**A prospective consumer of the fence facts.** The exact
continued-fraction inventory certified here below the fence -- max
quotient 55 through index 217, first exceedance a_218 = 100 -- is
the "how often" data demanded by
[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/f_bound_deep_regime/_index|L270's
f_bound_deep_regime door, which asks for a convergent-gap bound on
the near-critical cells of log2 3 consumed through L270's citable
interface]]; no consumption is recorded, and nothing on this page
rides on the edge.

**A prospective consumer of the certified ladder itself.** The
continued fraction of log2(3) certified here through index 530 is
the deeper certified ladder that
[[research/g0_cycles/ostrowski_anchor_dichotomy_l188/doors/deeper_caps/_index|L188's
dormant deeper_caps door names as the only depth-limited ingredient
for extending its anchor floors and attained witnesses past its
202-term, cap-200 fence]]; of the three ingredients that door lists
(terms, convergents, per-index sign certification), the first two
are certified here and the third is not stated on this page. No
consumption is recorded, and nothing on this page rides on the edge.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim as the gate leg of the return-side collapse: the fenced PW
price every u = 1 mantissa return pays, joined downstream by the
residual collapse and the sqrt-height cost law]].

## Roadmap

- [x] Proved: clause (a) elementary end-to-end below the fence
  (kappa = 57 integer-optimal; 56 fails at q_13), clause (b) through
  the L328 depth law; evidence green at the stated bounds.
- [x] Tier 1: filed at `evidence/verify/refutation_review/`
  -- the subject revision and paths, the fresh-context reviewer's
  report with its restatement, attacks and verdict refutation-failed,
  the reviewer's leg with its recorded output, and the grade PASS by a
  grader distinct from author and reviewer, whose acceptance took
  effect when L328 was promoted first in the same landing.
- [x] The grade's fifth condition on the source pages: the
  exceedance lists of [_proof.md](_proof.md) section 1 and
  [coverage.md](coverage.md) section 4 carry a_267 = 75 (the review's
  Finding 2), and coverage.md section 3 reads 4,254,465,179 as the
  (N+2)-form return-natural slice, not the E-form natural-E reach
  (Finding 4); neither alters the frozen statement or the grade.
- [x] Coverage honesty filed: the floor, not the fence, is binding —
  coverage grows as sqrt(2^F); the fence ladder and the refutation
  facts stand on [coverage.md](coverage.md).
- [x] The live residuals are exported, not hidden: the
  above-hyperbola region is collapsed by
  [[theory/g1_tower/L377_u1_residual_collapse/_index|L377]]; the u >= 2 face
  and (t1) ride [[theory/g1_tower/L381_u2_collar/_index|L381]].

Closed on the mathematics of this row; standing is settled by the
filed record. Any caveat riding L328's source measure rides here
too, and the successor work lives on L377's doors and L381's
fiber-threading residual.
