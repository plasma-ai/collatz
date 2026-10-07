---
name: theory/g2_divergence/z/L583_canonical_word_values_form_all_scale
desc: |
  L583 (canonical-word values-form kill, all scales and all
  intercepts): the CF agreement plateau has length h + h' - 1 at
  EVERY supercritical convergent rung (not only certified pairs),
  which raises L441's shifted window from h' - 2 to h + h' - 2 and
  makes L261 Theorem A's cell fire at every value scale with no
  CF-growth hypothesis; the intercept quantifier is absorbed by
  classical Sturmian occurrence at one bit of ceiling. (R-a) and
  (R-b) both dissolve in the values form. Map: T, q = 3.
tags: []
sources: []
id: L583
statement: |
  CONVENTIONS (as L363/L441 carry them, restated in-statement).
  T(x) = (3x+1)/2 for x odd, x/2 for x even; the parity word of an
  orbit records the parity BEFORE each step; L3 = log2 3 and
  beta = 1/L3 in (0,1), irrational; e(n) = floor(n beta); the
  canonical mechanical word is W(n) = e(n+1) - e(n) and, for
  gamma in [0,1), W_gamma(n) = floor((n+1)beta + gamma) -
  floor(n beta + gamma). A rung (h, q) is a continued-fraction
  convergent h/q of L3 with 3^q > 2^h (supercritical); (h', q') is
  the next convergent, h'' the numerator two steps on, (h-, q-) the
  previous. The aligned mid-cell profile is the length-h word
  C(n) = floor((2q(n+1) - 1)/(2h)) - floor((2qn - 1)/(2h)) (L363's
  w_mid(h,q), exactly q ones); for a length-h word w with q ones at
  positions j_0 < ... < j_{q-1} the word constant is
  c_w = sum_i 3^{q-1-i} 2^{j_i}, and c_max(h,q) is its maximum over
  the h rotations. D = 3^q - 2^h; N = h + h' - 2;
  Lambda = N + h'' + h' - 1. Every clause below is stated for EVERY
  supercritical convergent rung, certified or not (sole exception:
  Lemma P's all-phase endpoint exactness, scoped to the
  machine-swept rungs below).
  (LEMMA P, the long plateau -- the CF agreement length, exactly.)
  W(0) = 0 while C(0) = 1, and W(n) = C(n) for every n in
  [1, h + h' - 2]; the letter n = h + h' - 1 disagrees. Hence the
  canonical prefix W[0, L) has at most one defect against the fixed
  phase for every L <= L* = h + h' - 1, and the shifted window
  W[1 : 1 + L) is defect-free for every L <= h + h' - 2. ALL-PHASE
  ENDPOINT EXACTNESS, scoped: at the seven machine-swept rungs
  through (176251,111202) both endpoints are exact after minimizing
  over ALL h phases -- the minimum phase defect is exactly 1 at
  length L*, exactly 2 at length L* + 1, and the shifted window's
  minimum is 0 at length N, 1 at N + 1 -- asserted at those swept
  rungs ONLY: no universal phase/defect translation is carried, and
  the cited initial-powers theorem supplies the characteristic
  numerator, not these all-phase Hamming minima. (The fixed-phase
  plateau is the corpus form of the published initial-power
  theorem for Sturmian characteristic sequences -- Berthe-Holton-
  Zamboni, Initial powers of Sturmian sequences, Acta Arith. 122
  (2006), Prop. 3.3 and section 4.2, numerator q_k + q_{k+1} - 2 --
  imported for the word side; NO novelty is claimed for the
  word-side repetition. It strictly extends L441 LEMMA S's
  agreement interval [1, h' - 2] to [1, h + h' - 2] and from
  certified pairs to every rung.)
  (LEMMA D+, the conductor sandwich, all rungs.) (ln2/2) 2^h/q' < D
  < 2^h/q', i.e. h - log2 q' + log2(ln2/2) < log2 D < h - log2 q'.
  Elementary from the two-sided consecutive-convergent estimate
  1/(q(q + q')) < L3 - h/q < 1/(qq') and (ln2)t < 2^t - 1 < t on
  (0,1); no Baker input, no floating point. The upper half extends
  L441 LEMMA D's D q' < 2^h from certified pairs to every rung.
  (THEOREM C, the rung-uniform cell fire.) Let h' >= 8, put
  M = q'(2^{h'-2} - 2q) and B_safe = floor(log2(M - 1)). Then M > 1
  and, for every integer 0 <= B <= B_safe, D 2^B + c_max < 2^N; so
  by L261 THEOREM A at d = 0 (tier 0, cited) no positive integral
  T-orbit window whose entering value is <= 2^B realizes
  W(1), ..., W(h + h' - 2). Moreover B_safe >= h' - 2. Since
  supercritical successor numerators are unbounded, EVERY fixed
  value scale is served by some rung: no positive integral T-orbit
  tail realizes the intercept-zero canonical word or its one-letter
  shift, at any value scale. The proof consumes L363's
  all-rotation budget c_max < q 3^q < q 2^{h+1} (tier 0, cited) and
  no hypothesis on partial-quotient growth. CONSEQUENCE FOR THE
  RECORDED RESIDUAL: (R-a) as recorded on L261's g2z_all_scale door
  and in L441's residual -- rung availability, with its sufficient
  form h' >= max(h + b0 + 6 - floor(log2 q'), 2h - q + 6) -- is
  DISSOLVED, not proved: both terms are artifacts of the shorter
  window h' - 2, and at window length h + h' - 2 the requirement
  collapses to h' >= max(B + 2, 8).
  (THEOREM U, the intercept-uniform values form.) Let h' >= 8 and
  let a positive integral T-orbit have a window of length Lambda
  whose parity word is a FACTOR of W_gamma for some gamma in [0,1),
  with every value in that window <= 2^B, B <= B_safe. Then no such
  orbit exists. In the entering-value form: if the value entering
  the window is <= 2^b, the same conclusion holds for every b with
  3 2^b + Lambda + 1 <= q'(2^{h'-2} - 2q) - 1 = M - 1
  (sufficient exact integer form; along any slope-beta mechanical
  factor x_t <= 3 x_0 + t + 1, since 1-balance gives
  3^{k(t)} <= 3 2^t and each of the k(t) <= t beta + 1 carry terms
  of c_t/2^t is <= 1). In particular b <= B_safe - 2 whenever
  Lambda + 1 <= (M-1)/4, and the exact entering-value ceilings at
  the three computable rungs are B_safe - 1 (67/490/24737) -- the
  measured one-bit price. The all-scale sentence is carried by the
  window-values form, which needs no conversion and no side
  condition. The intercept quantifier is absorbed by the classical
  occurrence input already imported in-corpus at L346's lemma
  package (tier 0, cited -- the occurrence/recurrence step is
  load-bearing, so THEOREM U and the (R-b) dissolution inherit
  L346's author-recorded standing): all mechanical words of a fixed
  irrational angle share
  one factor set and are recurrent, every factor of length
  n with h_m <= n < h_{m+1} occurring in every window of length
  n + h_{m+1} + h_m - 1 (Morse-Hedlund 1940 recurrence function,
  (11.2)). No new
  technique is claimed: L346 THEOREM J3 already translates the
  window to an occurrence position for angles of positive drift;
  this is the same move at the edge angle beta composed with L261
  THEOREM A. CONSEQUENCE: (R-b), the uniform-intercept timing
  lemma, is DISSOLVED in the values form -- a bounded defect count
  at the window's own start is not needed, because a defect-FREE
  sub-window is available a bounded distance in. Measured price of
  the intercept quantifier: one bit of ceiling and a window longer
  by the factor Lambda/N (67 vs 68 at (19,12), 490 vs 491 at
  (84,53), 24737 vs 24738 at (1054,665); windows 230 / 2105 /
  101013 letters against 82 / 567 / 25779).
  (COROLLARY U', defect-tolerant form.) Let a positive integral
  T-orbit window of length L have a parity word within Hamming
  distance d of a factor of W_gamma for some gamma in [0,1), with
  every value in the window <= 2^B, B <= B_safe. If
  L >= (d+1) Lambda then no such orbit exists. (Deleting the d
  defect positions leaves at most d+1 maximal clean runs of total
  length L - d, so one has length >= ceil((L-d)/(d+1)) >= Lambda by
  integrality, since (L-d)/(d+1) > Lambda - 1 when
  L >= (d+1) Lambda; a clean run agrees with a window of W_gamma of
  that length, which contains an occurrence of the plateau factor;
  apply THEOREM U there.) CONSEQUENCE, the fence form: at value
  scale 2^b the least serving rung has h' ~ b (measured at the
  computed rungs, not derived: no overshoot bound across
  partial-quotient jumps is carried), and
  Lambda = (2 + a_{k+2}) h' + 2h - 3 EXACTLY (a_{k+2} the next
  partial quotient), so Lambda/B_safe carries a persistent 2h/h'
  term (measured 4.38 / 3.38 / 4.29 / 4.08 / 3.80 at (3,2) /
  (19,12) / (84,53) / (1054,665) / (50508,31867)): a divergent
  positive orbit must deviate from the slope-1/L3 Sturmian language
  at least once every Lambda(k) steps at every value scale
  2^b <= 2^{B_safe(k)} -- once every ~ (2 + a_{k+2} + 2h/h') log2 x
  steps at the least serving rung -- with no CF-growth hypothesis
  and no intercept restriction. This does NOT bound the cost of a
  deviation: leaving the width-L3 band is free (log2 A moves by
  log2(3/2) per odd step and -1 per even step, so an excess range
  of 1 is exhausted in about three monotone steps; measured maximal
  band-narrow interval lengths on random orbits: median 5, mean
  5.4, max 23), so no excursion-count composition follows from the
  band geometry alone.
  SCOPE, LOUD. The tail-level SENTENCE is not new: L362 (tier 0)
  already proves that no integral T-orbit tail realizes any
  slope-1/L3 mechanical word, sign-blind. What is added here is
  exactly what L362 disclaims -- finite windows, values form,
  effective per-rung ceilings -- which is the form the padded enemy
  families need, since a family that interleaves funding spikes
  between mechanical pads is not a mechanical tail. This closes the
  band-narrow half of the windowed_minimum_bound door's clause-(iii)
  countermodel space in the values form (band-narrow = mechanical by
  L320(c), tier 0, cited -- this consequence inherits L320(c)'s
  author-recorded standing): any band-narrow stretch of
  length >= Lambda at values <= 2^{B_safe} is impossible, at every
  intercept. It does NOT touch the band-wide half (the F-D graded
  altitude budget), does not prove L528, and delivers no cap on the
  enemy's band-wide excursion count.
  SIGN SITE. Lemma P and Lemma D+ are sign-blind word/arithmetic
  facts. The +1 enters exactly at L261 THEOREM A's positive affine
  constants and supercritical run floor: on the 3x-1 twin the affine
  constant changes sign and no twin analog of Theorem A is
  carried, so the exclusion fails vacuously there, as the two-
  completion pinch requires. The constant-stride ghost keeps the
  word combinatorics and loses the positive-integer run floor. No
  measure, genericity or almost-all step occurs anywhere; the
  contradiction is applied to one fixed positive integer at
  unbounded precision, so finite convergent completions never
  trigger it.
  MACHINE CAPS. Plateau and both endpoints verified exactly at all
  seven supercritical rungs through (176251,111202), with the
  minimum over ALL phases swept exhaustively at each (50508 and
  176251 phases at the last two); anchors 208 / 11849 / 24739
  reproduced, third and fourth exact points 37633 / 125758 at
  (50508,31867) and 62888 / 302010 at (176251,111202); occurrence
  checked at six intercepts x three rungs (that leg certifies
  occurrence START by position Lambda, i.e. containment within
  Lambda + N letters; the length-Lambda containment itself is the
  displayed recurrence function, not that leg); the value bound checked
  on 2-adically constructed orbits of 259-274 bits over 260 letters.
  The CF ladder itself is re-derived as a certificate chain
  (alternation by exact power comparison, determinant, positive
  integer recursion), reconstructing CF(L3) = [1; 1, 1, 2, 2, 3, 1,
  5, 2, 23, 2, 2, 1, 1, ...]. [map: T; q = 3 committed domain;
  word-level clauses are exact integer combinatorics of the CF
  ladder of log2 3]
status: proved
tier: 0
depends_on:
  - L261
  - L363
  - L441
  - L362
  - L320
  - L346
created: 2026-07-30T00:00:00Z
updated: 2026-10-07T21:32:36Z
---

# theory/g2_divergence/z/L583_canonical_word_values_form_all_scale

[[theory/g2_divergence/z/_index|..]]

[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/_index|evidence/]]: Machine evidence for L583, four exact legs: the CF ladder as a
certificate chain with Lemma P and both min-over-phase endpoints
at all seven supercritical rungs, the exact ceiling points with
the (3,2) brick and its scope condition, the intercept-uniform
occurrence/value-bound checks at guarded precision, and Corollary
U's defect-tolerant pigeonhole on twelve deterministic seeded
placement samples. Standard library only; any failed leg exits
the aggregate runner nonzero.

***

Author-recorded (tier 0); every clause is a candidate proof. An independent
post-repair whole-page adversarial cycle (frozen tree of 2026-07-31) returned
refuted-as-stated on two independently sufficient defects: the exact
entering-point evidence is non-exit-determining (leg 3 prints 67/490/24737
but its pass predicate never compares them, and a mutation shifting all
three still passes), and Theorem U's occurrence step consumes load-bearing
tier-0 L346 (with a second tier-0 dependency at the L320(c) band-narrow
consequence). No counterexample to the mathematical core was found: Lemma P
(fixed phase and the seven-rung all-phase clause), Lemma D+, Theorem C with
the (R-a) dissolution, the carry bound, Corollary U''s pigeonhole, and the
independently recomputed entering-value constants 67/490/24737 all survived
the independent exact attacks. That cycle's verdict record and its two legs
— the disjoint Stern–Brocot recomputation and the executed gate mutation —
are adopted at
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/_index|evidence/verify/]],
so both the survival and the gate defect re-run from this tree; the
cycle's report itself is adopted whole in L565's verification lane, as that
record names. No external
verification tier is asserted. The statement block
is self-contained except for its explicit dependencies: Lemma P's
fixed-phase plateau is
proved from the floor identity outright (no import consumed as a
premise; the published initial-powers theorem is cited as prior art
for the word side; the all-phase endpoint exactness is scoped to the
machine-swept rungs, and novelty is claimed ONLY for the swept-rung
phase/defect endpoints and the +1-sensitive composition with
L261/L363/L346's occurrence input). The statement's tier glosses on L261,
L362 and L363 read the live ledger (all three tier 0: L261 lowered for want
of a retained whole-statement fidelity audit beside its kernel proof, L362
and L363 for want of a retained record of their own); they were brought to
the ledger's tiers on 2026-10-07, after the retained report below examined
the statement with its earlier glosses, and the three rows are consumed at
the standing on their own cards. The retained
report's dependency clause (e) read L261 at tier 2 and L362, L363 and
L441 at tier 1 in the ledger it names; the report is kept as filed, and
all four rows read tier 0 in the live ledger. On 2026-09-09 the source
reading in the adjudication record below recorded that the statement's
phrase "linearly recurrent" overstates Morse-Hedlund 1940 (R(n, alpha)/n is
bounded only for bounded partial quotients), while the exact recurrence
window the proof consumes holds for every irrational alpha; the statement
field was left as it stood, and the repair of that phrase was left open.
On 2026-10-07 the statement's occurrence clause was corrected from "share
one factor set and are linearly recurrent" to "share one factor set and
are recurrent", with the window cited as "(Morse-Hedlund 1940 recurrence
function, (11.2))": on page 33 of Morse-Hedlund 1940, (11.2) gives the
exact window for every irrational alpha, while (11.3) bounds R(n, alpha)/n
only when the partial quotients are bounded, so the correction drops an
unsupported clause the proof never consumed. On 2026-10-07 Theorem U's
window-price display was corrected from "against 83 / 568 / 25780" (the
plateau lengths L*) to "against 82 / 567 / 25779", the windows
N = h + h' - 2 that the factor Lambda/N names, recomputed from the
statement's definitions at the rungs (19,12), (84,53) and (1054,665)
with h' = 65, 485, 24727.

Consumers and consequences of record:

- The per-rung ceiling law on
  [[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/_index|mechanical_pad_z_exposure]]
  item 4 graduates from a two-data-point conjecture to a theorem with
  an exact side condition (the advertised closed form fails exactly at
  the two D = 1 rungs (1,1) and (3,2); the corrected exact form is
  floor(log2 floor((2^N - c - 1)/D))).
- The (R-a)/(R-b) residuals recorded on
  [[research/wall/wallb/d1/cf_ladder_l261/doors/g2z_all_scale/_index|g2z_all_scale]]
  dissolve in the values form (Theorems C and U); the door page records
  the re-scope.
- The band-narrow half of the
  [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound]]
  door's clause-(iii) countermodel space dies in the values form; the
  surviving obligation is the band-wide half — recorded on the door and
  on [[research/g2_divergence/div/supercritical_count_escape_l581/doors/h2_cap_div/_index|h2_cap_div]].

Run the battery from the repo root (standard library only; ~8 min —
leg 2's largest check takes an integer square root of a 478243-bit
integer):

```sh
python3 wiki/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/main.py
```

## Roadmap

- [x] Independent fresh-context adversarial verification ran on the L584
  statement this row remints (the batch fresh-context verification
  reporting on 2026-07-30, its report
  retained as
  [[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/report|the
  retained verification report under evidence/verify/]]):
  refuted-as-stated on three named defects — the window-price display
  listed Lambda + N (312/2672/126792) where Theorem U's windows have
  length Lambda (230/2105/101013; the committed occurrence leg checks
  occurrence start <= Lambda, hence certifies containment only within
  Lambda + N letters), the exact all-phase endpoint minima were
  asserted universally on seven swept rungs (the cited initial-powers
  theorem supplies the characteristic numerator q_k + q_{k+1} - 2, not
  the all-phase Hamming translation, and no translation proof was
  carried), and the band-narrow door consequence consumes L320(c) at
  tier 0 without carrying the dependency; repaired in place — the
  display corrected to Lambda, the all-phase exactness scoped to the
  seven machine-swept rungs, L320(c) cited at its tier-0 ledger
  standing and added to depends_on, and the least-serving-rung
  asymptotic h' ~ b (also failed by the reviewer for lack of an
  overshoot bound) marked measured, not derived. The fixed-phase
  plateau, the D+ sandwich, Theorem C's cell inequality with
  B_safe >= h' - 2, Theorem U's recurrence-based core, the carry bound
  x_t <= 3 x_0 + t + 1, and the U-prime pigeonhole survived the
  independent attacks (no counterexample to that core is claimed by
  the verdict). The REPAIRED statement's independent re-verification
  has since run and returned refuted-as-stated on the two defects
  recorded in the standing paragraph above (the non-exit-determining
  exact-point leg; the load-bearing tier-0 L346 step), again with the
  mathematical core surviving; the row stays tier 0.
- [ ] Prove or refute the all-phase endpoint exactness at every rung
  (a universal phase/defect translation from the initial-powers
  numerator), which would restore Lemma P's endpoint clause to
  every-rung scope.
- [ ] Derive the least-serving-rung law (an overshoot bound across
  partial-quotient jumps) or record it unprovable at this window
  length; the per-rung fence sentence is unaffected.
- [x] Repair the statement's phrase "linearly recurrent", which the source
  reading of 2026-09-09 in the adjudication record below found to
  overstate Morse-Hedlund 1940 (R(n, alpha)/n is bounded only for
  bounded partial quotients), to the exact recurrence window the proof
  consumes, which holds for every irrational alpha (repaired on
  2026-10-07, as the standing paragraph above records).

## Remint provenance (of record)

This row is the REMINT of
[[theory/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index|L584]]'s
surviving core, separated after the
batch verification pass returned refuted-as-stated on L584's minted
statement with three named defects (the window-price display, the
all-phase endpoint clause, the L320(c) citation) and the core
surviving (the plateau, D+, Theorem C, U, the carry and pigeonhole
legs all stand). The statement above IS the repaired core — the
repair pass's statement, under its own immutable id and requiring
independent verification of that precise statement. Author-recorded
(tier 0) until that regrade.

**Adjudication record (repair/regrade).** The occurrence/recurrence
step in Theorem U is load-bearing, so L346 is explicit in `depends_on`;
the former omission flag is retired, without changing the row's tier-0
standing. The aggregate runner and output directory already carry the L583
identity. The defect-placement driver is only a deterministic seeded sample
of twelve placements, not complete enumeration; the universal pigeonhole
argument is the displayed prose proof. The occurrence driver checks an
occurrence **start** by `Lambda` and therefore machine-covers containment in
`Lambda+N` letters; the length-`Lambda` universal containment is the imported
L346 recurrence theorem, not a machine result. The exact-point leg gates
the filed third and fourth pairs rather than merely printing their booleans.
The recurrence input behind that step is carded (Morse-Hedlund recurrence
function: [[../library/morse_hedlund_1940_sturmian_trajectories/theorem_10_1|Theorem 10.1, (11.2)]];
the shared factor set is
[[../library/morse_hedlund_1940_sturmian_trajectories/theorem_3_7|Theorem 3.7]]; statements
checked against the print, proofs not verified). The card records that the
statement's former "linearly recurrent" overstated the print: R(n, alpha)/n is
bounded only for bounded partial quotients, and Corollary 11.1 of the 1940
paper makes lim sup R(n, alpha)/(n log n) infinite for almost all alpha; the
exact window consumed is correct for every irrational alpha, and the paper's
two-sided series and its frequency normalization (alpha b's per cell,
against the slope alpha/(1 + alpha) here) are the conventions under which
its formulas match the page's.
