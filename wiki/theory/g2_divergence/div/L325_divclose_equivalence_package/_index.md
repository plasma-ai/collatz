---
name: theory/g2_divergence/div/L325_divclose_equivalence_package
desc: |
  L325 (DIV-CLOSE setup and the equivalence package): divergence
  basics (unbounded iff x_k -> inf; distinct values), the mod-3
  lemma (at most one odd point of a positive orbit -- necessarily
  the first -- divisible by 3), the five-way equivalence for the
  reciprocal-sum floor with exact two-sided constants, and the
  self-contained DIV-CLOSE form (floor => finitely many W-tame
  times, every W). The setup claim of the reciprocal-sum floor
  program. Proved; map: T / Syracuse odd points.
tags: []
sources: []
id: L325
statement: |
  Let T(x) = (3x+1)/2 for odd x, x/2 for even x, on Z_{>=1}; the odd
  points of a positive T-orbit are its successive odd values
  x_0, x_1, ..., with x_{j+1} = (3x_j + 1)/2^{v_j} (Syracuse form),
  e_p = sum_{j<p} v_j, R_p = 3^p/2^{e_p},
  P_p = prod_{j<p} (1 + 1/(3 x_j)), y_p = x_p/R_p, and
  V_j = #{p : x_p in [2^j, 2^{j+1})}. Then: (a) a positive T-orbit
  is unbounded iff x_k -> infinity, and every non-eventually-periodic
  positive orbit has pairwise distinct values. (b) MOD-3 LEMMA:
  x_j == (-1)^{v_{j-1}} (mod 3) for every j >= 1; hence at most one
  odd point of any positive orbit -- necessarily the first -- is
  divisible by 3, and any forward window not containing the first
  odd point has none. (c) FIVE-WAY EQUIVALENCE: for any positive
  orbit with pairwise distinct odd points (in particular any
  divergent orbit) the following are equivalent, with exact
  two-sided constants: (1) sum_j 1/x_j < inf; (2) P_inf < inf;
  (3) y_inf < inf; (4) sum_j 1/R_j < inf; (5) sum_j V_j/2^j < inf.
  The constants: 3 ln P_p <= sum_{j<p} 1/x_j <= (18/5) ln P_p (via
  t - t^2/2 >= (5/6) t at 0 <= t <= 1/3), y_p = x_0 P_p,
  sum_{j<p} 1/R_j = 3(y_p - x_0), and
  sum_j V_j 2^{-(j+1)} <= sum_j 1/x_j <= sum_j V_j 2^{-j}, the left
  strict when sum_j 1/x_j < inf.
  (e) DIV-CLOSE, self-contained form: on the T-clock fix a base time
  s_0 >= 0 and write, for k > s_0, N = k - s_0, O_k = #odd steps in
  [s_0, k), and call k W-tame iff 3^{O_k} <= 2^{N+W}. If
  sum_j 1/x_j < infinity on every divergent positive T-orbit, then every
  divergent orbit has, for every fixed W, only finitely many W-tame
  times k (tame values are distinct positive integers below
  x_{s_0} 2^W P_inf). Contrapositive: a divergent orbit with infinitely
  many W-tame times has sum_j 1/x_j = infinity and non-summable dyadic
  occupancy sum_j V_j/2^j = infinity. [map: T; odd points in Syracuse
  form; clause labels (a)-(e) skip (d) by convention of the source
  statement, whose (d) was cited context, not claim content]
status: proved
tier: 1
lean: Collatz.L325.claim
depends_on: []
created: 2026-07-23T22:55:00Z
updated: 2026-11-11T03:54:09Z
---

# theory/g2_divergence/div/L325_divclose_equivalence_package

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L325_divclose_equivalence_package/_proof|_proof]]: Proof of L325: pigeonhole for the divergence dichotomy, the
two-line mod-3 congruence, the renormalization identities and a
pointwise rational inequality for the five-way equivalence, and
the window ledger for the self-contained DIV-CLOSE form.

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/_index|evidence/]]: Machine evidence for L325: exhaustive mod-3 congruence sweep,
exact renormalization identities (I1)/(I2) on four reference
orbits, the pointwise rational inequality behind the equivalence
constants, the dyadic occupancy bracket, and the W-tame window
ledger. Exact integer/Fraction arithmetic; exit 0 = green.

***

**Significance.** This is the setup claim of the reciprocal-sum floor
program (DIV-CLOSE): every divergent positive T-orbit has *finite*
reciprocal sum over its odd points. That floor is proved separately
by [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0,
kernel-checked). The five-way equivalence (c) expresses it in five
interchangeable currencies -- product growth, renormalized value, clock
ratios, and dyadic occupancy -- and every later claim of the lane prices
the floor in whichever currency its mechanism reads. The dyadic form (5)
is the one the occupancy criterion
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]]
localizes (consuming (1)<=>(5) and the capacity count), and the
run-mass reformulation
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]]
(which consumes (1)<=>(5) as its pricing frame) rewrites (5) as a
statement about block runs. The mod-3 lemma (b) is the first
congruence layer: it powers the sieved packing cap
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]] (which
consumes (b) for its sieve step) and the landing-parity rigidity of
L330(d).

**Scope and later progress.** Clause (e) proves floor => face-emptiness
(no divergent orbit is cofinally W-tame). L683 supplies its floor
hypothesis, so the forward composition gives the tame-face exclusion;
the author-recorded
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post-FLOOR residual]]
spells out this use of L683 (tier 0, kernel-checked) and L325(e) (tier 1;
see the Standing below).
The CONVERSE remains unproved by this claim: the recorded dip-profile
caveat concerns an infinite reciprocal sum through dips of size
~ p log p at odd-step time p while never being W-tame. That hypothetical
profile is not an exhibited divergent orbit or a counterexample to L683.
Clause (e) itself is a one-way reduction, not a proof that the two
conditions are interchangeable; the floor is supplied by the separate
theorem. Nothing here claims which occupancies orbits realize.

**Conventions.** Blocks are B_j = [2^j, 2^{j+1}); the map convention
(T with Syracuse odd-point clock) is named in the statement, and the
identities (I1) 2^{e_p} x_p = 3^p x_0 P_p and (I2) y_p = x_0 +
(1/3) sum_{j<p} 1/R_j are re-derived self-contained in
[_proof.md](_proof.md); (I1)/(I2) are the a = 3, b = 1 instance of the
general renormalized-value identity
[[theory/spine_potential/L92_renormalized_value_identity/_index|L92]] (frame
agreement, not a dependency -- the proof here is self-contained).
The growth-cap context this statement deliberately omits (the old
clause (d)): an unconditional cap ln P_p <= 1/2 + (1/6) ln p for p >= 1
on divergent orbits is known separately -- the quantified drift floor
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]] (ii) (tier 1;
the filed form is sharper, 1/2 + (1/6) ln k_p in the odd count k_p <= p, on
pairwise-distinct odd values as divergence supplies) --
so reciprocal sums grow at most logarithmically and the floor asks
bounded, not just log;
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]] cuts
that log rate by a further 1/3.

**Program standing.** FLOOR and the tame-face exclusion are established
by L683 and its forward composition with (e), and carry L683's tier (0; see
the Standing). The earlier lane remains
an alternative approach: the floor reduces to run-mass convergence
(the run-mass identity of
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]]), and the
residual splits into a hover part (long dwells in one block) and a spray part
(entry counts across blocks). The hover residual is closed on distinct-values
orbits by the dwell-cap theorem
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]]: per-run dwell <= 2
L*(j) - 1, which fires the hover-kill criterion of
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]] (any cap
sequence with sum_j L*(j) D_j 2^{-j} finite). The SPRAY residual -- capping the
number R_j of block-j runs at a summable log-weighted shape, R_j = O(2^j/(j^2
(log j)^{1+eps})) suffices -- remains an open mechanism in this
decomposition, with the chain-pinning contraction question posed on the
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
door. These method questions are not unresolved requirements for FLOOR
or the tame-face exclusion. The dormant face-internal route is the
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/face_internal_contradiction/_index|face_internal_contradiction]]
door. The sibling crash-table lane
[[theory/g2_divergence/div/L271_taut_crash_absorption/_index|L271]] attacks the same
face by basin absorption; its corridor_anchoring door and this claim's spray
door are complementary prices on the same enemy schedule, not duplicates.

**Unminted waypoints (consumption rule).** Three later waypoints of
the source lane -- the mid-band mass theorem (mass at dwell in
[aj, L*(j)) finite unconditionally, with the closing entry-count cap
R_j = O(2^j/(j^2 (log j)^{1+eps})) named exactly), the step-transfer
conservativity identity (every single-step-financed channel measure is
a two-sided constant-factor sub-sum of the reciprocal sum itself --
transport routes retired), and the launch/exit census (launch =
up-crossing equality, sharpened up-entry capacity, exit trichotomy,
and the return-gap pin 2^{E+1} > 3^g) -- deliberately carry no claim
ids: a registry decision of record judged that rows would duplicate
their home exposition. They are summarized here and restated
self-contained inside the sibling pages that consume them, at framing
grade only. BINDING CONSUMPTION RULE: any future filing that needs one
of these waypoints at proof-chain grade (load-bearing, not framing)
must first file it as its own claim with a freshly minted id; summary
citation stays legal only at framing grade.

**How to verify.** [_proof.md](_proof.md) is self-contained: pigeonhole
for (a), a two-line congruence for (b), the identities plus a
pointwise rational inequality for (c), and the window ledger for (e).
`evidence/main.py` machine-checks every load-bearing computation with
exact integer/Fraction arithmetic: the mod-3 identity exhaustively on
small odd seeds and along deep orbits, identities (I1)/(I2) and the
dyadic bracket exactly on four reference orbits, the pointwise
inequality t(1 - 3t) >= 0 exactly on a rational grid, and the window
tameness ledger on sampled windows. Exit 0 = green; runs in ~2 s
(~0.5 s with `--quick`).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L325 as the setup claim of its reciprocal-sum floor lane: the five-way
currency equivalence every later claim prices the floor in, plus the
first congruence layer]].

**Standing.** Proved at tier 1. The argument is elementary and fully
re-derived here; the statement matches the registry row of record for L325
(clause labels kept, including the deliberate absence of a clause (d)). The
kernel package under
`lean/Collatz/G2Divergence/L325_DivcloseEquivalencePackage/` consumes two
plain-namespace interface modules beside it: `OrbitDivergence.lean` (divergence
of an actual orbit is the same as unboundedness, the filed word of clause (a))
and `OddPointFullOrbit.lean` (the full-orbit reciprocal mass reduces to the
odd-point mass).

L325 stands at tier 1 on the acceptance at
`evidence/verify/refutation_review_3/grade.md`, a PASS grade by a fresh-context
grader (Claude Opus 5.5) on the refutation-charge whole-claim review at
`evidence/verify/refutation_review_3/report.md` by a fresh-context reviewer
(Claude Opus 5.5), verdict **refutation-failed**; the record is
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_3/_index|evidence/verify/refutation_review_3/]].
This card records the tier citing that grade and asserts none of its own. The
subject is the statement field with its Scope and Conventions paragraphs,
[_proof.md](_proof.md), `evidence/_index.md`, `evidence/main.py` and the
`tools/` package as frozen at 2026-11-11T00:26:38Z, the text with the base time
of (e) fixed, read from an extraction that withheld the card's standing text
(three standing remarks among it), the proof's gloss recounting the first review
and the `evidence/verify/` link row; the extraction is preserved at
`evidence/assets/frozen_subject/`. The acceptance covers clauses (a), (b), (c)
and (e), every displayed constant and inequality, and the "Contrapositive"
sentence of (e), which is a per-orbit statement and is proved in that form. It
reads x_{s_0} and x_k in (e) as T-clock values, as the clause's frame "on the
T-clock fix a base time s_0" and the proof's window ledger fix them. Under the
other reading, where x_{s_0} is the s_0-th odd point, the parenthetical bound
"tame values ... below x_{s_0} 2^W P_inf" is not proved: given the floor, it
would hold only if no divergent orbit exists, and the acceptance does not cover
that reading (finding F2). Nor does it cover the Scope paragraph's tame-face
exclusion, which composes (e) with
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]: that conclusion
rests on L683 and carries L683's live tier, 0 (finding F1), while clause (e)
itself stays conditional on its floor hypothesis. The proof consumes no claim as
a premise (`depends_on: []`; L63 and L326 are context, L92 frame agreement and
L683 the Scope composition only), so no premise's later standing can make this
acceptance stale, and the grade needs no promotion before it. L335's acceptance,
which requires L325 and L329 at tier 1, is promoted after L325 and L329. The
reviewer disclosed two exposures, the organization-wide agent instruction file
in its context and the prescribed rerun's execution of the `wiki.core` package
from the checkout, its contents unread, and the grade rules both immaterial. The
grade also rules immaterial the assignment's two signs that earlier reviews
exist (the record's folder name and the assignment's description of the withheld
proof paragraph), and records the grader's own exposure, the same instruction
file and a directory listing that showed the name of an earlier grade of this
record, unopened, as not material. That earlier grade, made before `report.md`
was filed, found no report and graded the record VOID, with no verdict and no
tier (`void_grade.md`). The statement field, [_proof.md](_proof.md) and
`evidence/main.py` are byte-identical to the reviewed text, and
`evidence/_index.md` differs from it only in its `updated:` stamp, which
`wiki update` sets when it regenerates the withheld `evidence/verify/` link row.
Beyond that stamp, the current text differs from the reviewed text in one place,
the correction the grade authorizes for finding F3, outside the statement field,
which leaves the acceptance in force: the Conventions sentence reads "an
unconditional cap ln P_p <= 1/2 + (1/6) ln p for p >= 1 on divergent orbits",
where the reviewed text had no "for p >= 1" and failed literally at p = 0. The
withheld standing text lies outside the reviewed bytes. Findings F4 (wording)
and F5 (evidence coverage) change nothing accepted here and stay on the Roadmap.

The earlier records under `evidence/verify/` examined earlier statement wording
and are not reviews of this statement.
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/_index|refutation_review_2/]]
reviewed the statement as it stood on 2026-10-07 after the repair of
2026-10-07T21:10:00Z (reviewer: fresh-context session, Opus 5.5; four wording
findings; verdict **refutation-failed**, graded **PASS** by a separately spawned
fresh-context grader, Opus 5.5, tier 1 for that text read with s_0 fixed, tier
2 declined). Its Finding 1, that (e) fixed its base time only implicitly, was
repaired in the statement field: (e)'s "on the T-clock write, for s_0 < k,"
reads "on the T-clock fix a base time s_0 >= 0 and write, for k > s_0,", which
made the text the third record reviews a new frozen subject. Its other findings:
"exact two-sided constants" means explicit, not sharp, the per-term ratio lying
in (3, 1/ln(4/3)] with 1/ln(4/3) = 3.4761... (Finding 2); the strict "below" in
(e) is true, since P_win < P_inf, though the proof does not say why (Finding 3);
x indexes odd points in (a)-(c) and T-clock values in (e), and every reading
that review checked is true (Finding 4). Its reviewer observed, and its grader
confirmed, that the proof's (1) <=> (5) display then wrote a strict "<" on the
left, which fails for a divergent full series and which no step uses; that
display reads "<=" on the left, strict when sum_p 1/x_p < infinity, as that
grade's condition 4 words it. Its reviewer disclosed three exposures (the
proof's gloss, the Scope paragraph's tier remark on L325(e), and file names
under `evidence/verify/` seen in a listing), and its grade ruled each
immaterial.
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/_index|refutation_review/]]
reviewed the statement, proof and author evidence as of 2026-09-18 (reviewer and
grader: fresh-context sessions, Claude Fable 5.1; six findings, none a
counterexample or an unproved load-bearing step; verdict **refutation-failed**,
graded **PASS**, tier 1 for that text, tier 2 declined). Its Finding 1, the one
real defect, was that the dyadic bracket of (c) asserted a strict "<" for full
series, which fails when sum_j 1/x_j = infinity; the statement's display reads
"<=" on the left, strict when the sum is finite, and [_proof.md](_proof.md)
carries a gloss after its (1) <=> (5) paragraph, marked as not part of the
reviewed text, that recounts the finding as that record's `report.md` and
`grade.md` state it. The filed acceptance of
[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|L647]],
written conditional on six premises standing at tier at least 1, names this
claim among them and read that record; the order is L325, then L647, recorded on
both cards.

`evidence/verify/main.py` is the retained harness of an earlier fresh-context
review whose report and grade were not retained, so it confers no tier, and this
card records no ruling of that review. The harness is a certified log-bracket
check of the (c)(1)<=>(2) constants: exact Fraction arithmetic with two-sided
rational enclosures of e^q, on eleven distinct real orbits and six synthetic
value lists including the boundary x = 1, with a negative control at the
constant 3.4, below the per-term supremum 1/ln(4/3), that it refutes. The
declaration named in the `lean:` field, `Collatz.L325.claim`, exists in the Lean
corpus as the conjunction of four parts named for clauses (a), (b), (c) and (e),
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); it states clause (e) at every fixed base time, so the repair of
(e) left the Lean statement unchanged. The author-recorded
statement-correspondence note
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/kernel_correspondence|kernel_correspondence]]
prepares the whole-statement fidelity audit and asserts no tier (its remark
that the ledger row stays `proved | 1 | Collatz.L325.claim` records the row
as it stood when the note was filed).
No independent whole-statement fidelity audit of that rendering is retained, so
the kernel proof lifts no tier; the second grade declined tier 2 on that ground
and named the non-author clean-checkout Lean gate as the other requirement at
that promotion. The third review examined no Lean text.

## Roadmap

The earlier method questions below remain optional approaches and possible
refinements; they are not needed to establish the floor or tame-face result.

- [ ]
  [[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
  (open): cap the block-run entry counts R_j at the summable log-weighted shape
  via chain pinning; the contraction question is the open core.
- [ ]
  [[research/g2_divergence/div/divclose_equivalence_package_l325/doors/chain_pin_entrance_band/_index|chain_pin_entrance_band]]
  (dormant): the executed chain-pin pass, residual = the middle-band wedge.
- [ ]
  [[research/g2_divergence/div/divclose_equivalence_package_l325/doors/face_internal_contradiction/_index|face_internal_contradiction]]
  (dormant): blocked on a proved sweeper pin no verified claim supplies.
- [x] The floor is proved by
  [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0); with
  clause (e) it gives the tame-face exclusion recorded in
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post_floor_residual]],
  which carries L683's tier. L325 itself still supplies only the forward
  implication, with no converse proof here.
- [x] A second refutation-charge review of the corrected statement as it stood
  on 2026-10-07: filed at `evidence/verify/refutation_review_2/` -- the subject
  by date and paths, the fresh-context reviewer's report (verdict
  refutation-failed, four wording findings) with its 17 checks, the grader's
  spot-check, and the grade PASS by a grader distinct from author and reviewer,
  covering (e) read with s_0 fixed; the claim consumes no premise. It covers
  that text, not the repaired statement.
- [x] Tier 1 for the statement as it stood on 2026-09-18: filed at
  `evidence/verify/refutation_review/` -- the subject by
  date and paths, the fresh-context reviewer's report with its
  restatement, twelve attacks and verdict refutation-failed, the reviewer's
  two legs and eight planted controls, the grader's spot-check, and the grade
  PASS by a grader distinct from author and reviewer; L647's conditional
  acceptance reads it, in the order L325, then L647.
- [ ] Tier 2 needs, beside the kernel proof `Collatz.L325.claim`, a retained
  record under `evidence/verify/` of an independent whole-statement fidelity
  audit (subject date, paths, verdict) graded by a separate grader, and
  the non-author clean-checkout Lean gate run at that promotion; the grades of
  the first two records decline tier 2 on this ground.
- [x] Finding 1 of the second review: (e) fixes a base time s_0 >= 0. Findings 2
  to 4 need no change.
- [x] Tier 1 for the repaired statement as frozen at 2026-11-11T00:26:38Z:
  filed at `evidence/verify/refutation_review_3/` with the subject preserved at
  `evidence/assets/frozen_subject/` -- the fresh-context reviewer's report
  (verdict refutation-failed, five findings F1 to F5, none a counterexample or
  an unproved load-bearing step) with its 28 independent checks and its sealed
  rerun of the author evidence, the grader's checks, and the grade PASS by a
  grader distinct from author and reviewer, reading x_{s_0} and x_k in (e) as
  T-clock values, with the Scope paragraph's tame-face exclusion outside it;
  the claim consumes no premise, and L335's acceptance is promoted after L325
  and L329.
- [ ] Open findings of the third review, none affecting the acceptance. F2: x
  names odd points in the statement's preamble and T-clock values in (e);
  writing n_t for T-clock values would settle the reading the acceptance fixes,
  but it edits the statement field, which makes a new frozen subject that needs
  a fresh blind review. F4: outside the statement field, the Conventions remark
  that the filed L63 form is sharper compares two clocks (on the odd-point clock
  the two forms are equal), and the proof's Remarks call growth like log log p
  a harmonic tail; inside it, "Contrapositive" labels the stronger per-orbit
  statement and "exact two-sided constants" means explicit, both proved and
  kept as frozen. F5: item 4 of `evidence/main.py` tests a polynomial identity
  on a grid and never evaluates the bracket on an orbit (the reviewer's legs C1
  and C2 and the grader's K1 cover it), and item 6's tame sub-check follows
  from its ledger sub-check.
- [ ] Once L683 reaches tier 1 or higher with no stale mark, the Standing's
  qualification of the tame-face exclusion may name that tier (finding F1).

**Possible continuations within the earlier approach:**
1. Attack the contraction question on
   [[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]:
   do joint entry-pair class counts grow strictly slower than the product of the
   single counts?
2. Resume
   [[research/g2_divergence/div/divclose_equivalence_package_l325/doors/chain_pin_entrance_band/_index|chain_pin_entrance_band]]
   at its recorded residual, the middle-band wedge.
3. Mint any consumed waypoint (mid-band mass, step-transfer
   conservativity, launch/exit census) as its own claim before any
   load-bearing use -- the binding consumption rule above.
4. Reopen
   [[research/g2_divergence/div/divclose_equivalence_package_l325/doors/face_internal_contradiction/_index|face_internal_contradiction]]
   only once a sweeper pin is proved as its own claim.

## Research

Approaches and exploratory work concerning L325 are collected in
[[research/g2_divergence/div/divclose_equivalence_package_l325/_index|its research collection]].
