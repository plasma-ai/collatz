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
tier: 0
depends_on: [L328]
created: 2026-07-23T20:40:00Z
updated: 2026-09-05T00:54:50Z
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
correction history the mint carried.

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
consumes]]) takes over at exponent 14.3. The collapse is 7.3x at
the benchmark (2^47 against
2^295), and the fence is never the binding constraint — the floor
is: coverage grows only as sqrt(2^F). What the theorem leaves alive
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
correction history the mint carried.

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

**Current standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), re-derived for this corpus and machine-checked
at the bounds the evidence states; author-recorded at tier 0, since no
report, grade or verification record of any independent review of this
claim is retained in this repository. Clause (a) is elementary
end-to-end; clause (b) consumes the depth law as recorded on L328,
and any caveat riding that claim's source measure rides here too. In
the earlier record the theorem survived repeated independent
refutation-charged verification, with every load-bearing number
reproduced exactly and q_217 reproduced across independent
implementations, and carried four machine-backed correction items
into its sources; the surviving mathematical content of those
corrections — the two-worst-slots fact, the repaired refutation
scope, the corrected fence-degradation ladder, and the scaling-free
coverage refutation — is stated in [coverage.md](coverage.md) as
standing fact. None of that history is load-bearing here: the
warrant is the re-derivation and the evidence on this tree, which is
author evidence and warrants no tier. Clause (b)'s depth law, L328, is
likewise author-recorded.
Statement hygiene inherited from the draft of
record: the X_f >= N hypothesis of the earlier charter form is
unnecessary and dropped; E >= 1 is a consequence, not a hypothesis.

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

- [x] Proved, author-recorded at tier 0: clause (a) elementary
  end-to-end below the fence (kappa = 57 integer-optimal; 56 fails at
  q_13), clause (b) through the L328 depth law; evidence green at the
  stated bounds.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the earlier passes this card recounts as
  history left none.
- [x] Coverage honesty filed: the floor, not the fence, is binding —
  coverage grows as sqrt(2^F); the correction history stands as fact
  on [coverage.md](coverage.md).
- [x] The live residuals are exported, not hidden: the
  above-hyperbola region is collapsed by
  [[theory/g1_tower/L377_u1_residual_collapse/_index|L377]]; the u >= 2 face
  and (t1) ride [[theory/g1_tower/L381_u2_collar/_index|L381]].

Closed on the mathematics of this row; open only on standing, where
no verification record is filed. Any caveat riding L328's source
measure rides here too, and the successor work lives on L377's doors
and L381's fiber-threading residual.
