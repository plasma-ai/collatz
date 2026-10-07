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
  (e) DIV-CLOSE, self-contained form: on the T-clock write, for
  s_0 < k, N = k - s_0, O_k = #odd steps in [s_0, k), and call k
  W-tame iff 3^{O_k} <= 2^{N+W}. If sum_j 1/x_j < infinity on every
  divergent positive T-orbit, then every divergent orbit has, for
  every fixed W, only finitely many W-tame times k (tame values are
  distinct positive integers below x_{s_0} 2^W P_inf).
  Contrapositive: a divergent orbit with infinitely many W-tame
  times has sum_j 1/x_j = infinity and non-summable dyadic occupancy
  sum_j V_j/2^j = infinity. [map: T; odd points in Syracuse form;
  clause labels (a)-(e) skip (d) by convention of the source
  statement, whose (d) was cited context, not claim content]
status: proved
tier: 1
lean: Collatz.L325.claim
depends_on: []
created: 2026-07-23T22:55:00Z
updated: 2026-10-07T22:02:39Z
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
spells out this use of L683 (tier 0, kernel-checked) and L325(e) (tier 1
on the record below; it read tier 0 as of 2026-09-18T09:03:29Z).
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
clause (d)): an unconditional cap ln P_p <= 1/2 + (1/6) ln p on
divergent orbits is known separately -- the quantified drift floor
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]] (ii) (tier 1;
the filed form is sharper, 1/2 + (1/6) ln k_p in the odd count k_p <= p, on
pairwise-distinct odd values as divergence supplies) --
so reciprocal sums grow at most logarithmically and the floor asks
bounded, not just log;
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]] cuts
that log rate by a further 1/3.

**Program standing.** FLOOR and the tame-face exclusion are established
by L683 and its forward composition with (e). The earlier lane remains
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

The statement as corrected on 2026-10-07 survived a second independent
fresh-context refutation-charge review (reviewer: fresh-context session,
Opus 5.5; verdict **refutation-failed**), graded **PASS** by a separately
spawned fresh-context grader (Opus 5.5), distinct from author and reviewer;
the record is retained under
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]].
The grade's PASS is the tier-1 acceptance of the current statement: this card
cites the grade (`grade.md`) and the report (`report.md`) and asserts no tier
of its own. It applies to the statement field with its Conventions and Scope
paragraphs, [_proof.md](_proof.md) and `evidence/main.py` as they stood on
2026-10-07 after the statement repair of 2026-10-07T21:10:00Z, unchanged
through the review and the grade (2026-10-07T21:44Z); `evidence/_index.md` and
`evidence/verify/` were outside the subject. The tier covers clauses (a), (b),
(c) and (e), with (e) read with the base time s_0 fixed, for every s_0 and
every W, the reading its bound x_{s_0} 2^W P_inf names. With s_0 free, every
orbit would have infinitely many 0-tame times (every even step gives one), and
(e) would assert a conclusion the proof does not give; the review files this
as a wording defect, not a refutation (Finding 1). Adding "fix a base time
s_0" to the statement field would make a new frozen subject that this record
does not cover, so the statement is not edited under this acceptance. Clause
(e) stays conditional on its floor hypothesis; the floor is
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]'s, which the
ledger reads at tier 0, and the Scope paragraph's composition with L683 lies
outside the statement and outside this warrant. The reviewer re-derived the
dyadic bracket in both the finite and the infinite case, the bound and
finiteness in (e), and the logarithm constants with (I1) and (I2); attacked
the free-s_0 reading of (e), proving that every positive orbit has infinitely
many even steps; and ran 17 exact checks with three negative controls
(`review_checks.py`; 236,361 tame pairs). The grader re-derived (a), (b), (c)
and (e) by hand, reran the author evidence (exit 0, 8/8, both modes) and the
reviewer's checks, and added a spot-check on fresh seeds
(`grader_spotcheck.py`; 185,247 tame pairs). The other three findings are
wording only: "exact two-sided constants" means explicit, not sharp, the
optimal upper constant being 1/ln(4/3) = 3.4761... (Finding 2); the strict
"below" in (e) is true, since P_win < P_inf, but the proof does not say why
(Finding 3); x indexes odd points in (a)-(c) and T-clock values in (e), and
every reading is true (Finding 4). The grader also notes that the proof's
(1) <=> (5) display still writes a strict "<" on the left, "strict once the
orbit is nonempty", which fails for a divergent full series; the statement no
longer asserts it and no step uses it, so it is a proof-text overstatement,
not a gap (Roadmap). The reviewer disclosed three exposures, and the grade
rules each immaterial under the content test: the proof's "Gloss at filing",
which recounts Finding 1 of the earlier review (its mathematics is written
into the repaired statement, and the reviewer's attack direction did not
follow it); the Scope paragraph's tier remark on L325(e), which carries no
mathematics; and the file names under `evidence/verify/` seen in a directory
listing, none of them opened. The proof consumes no claim as a premise
(`depends_on: []`), so no premise's later standing can make this acceptance
stale. Tier 2 is declined: the review is not a whole-statement fidelity audit
of `Collatz.L325.claim`, and no non-author clean-checkout Lean gate was run.

Before 2026-10-07 the whole statement survived an independent fresh-context
refutation-charge review as of 2026-09-18T09:03:29Z (reviewer: fresh-context
session, Claude Fable 5.1; verdict **refutation-failed**), graded **PASS** by a
separately spawned fresh-context grader (Claude Fable 5.1), distinct from
author and reviewer; the record is retained under
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths (the statement field
with its Conventions and Scope paragraphs, [_proof.md](_proof.md),
`evidence/_index.md`, `evidence/main.py`, this claim's row of
`wiki/standing.md` and `tools/` at that revision), the reviewer and the
grader by role and model, the dependency rows read, and the extraction's
redactions. The review re-derived every load-bearing step by hand (the
pigeonhole dichotomy under both readings of x_k, the congruence via
2 == -1 (mod 3), the identities (I1)/(I2) from positivity alone, the constants
3 and 18/5 through (5/6) t <= ln(1+t) <= t on (0, 1/3], the window ledger and
the finiteness of tame times, with the quantifier order of (e) checked per
orbit), swept the mod-3 congruence by an independent route over every odd
seed <= 3*10^5 and the full orbits of every seed 3 mod 6 below 10^5, tested
the (c) constants in the claim's own units with exact rational enclosures of
ln(1+t) on ten orbits at every prefix (observed S_p/ln P_p within
[3.0000, 3.0709]; the pointwise supremum 1/ln(4/3) = 3.4761 lies below 18/5),
checked the window ledger on every pair s_0 < k of five T-trajectories
(50,002 pairs; 193,463 tame instances for W in {-3, -1, 0, 1, 5}), reran the
author evidence in both modes (exit 0, 8/8) and planted eight controls on it,
every one caught; the grader re-derived the (c)(1)<=>(2) constants and (e)
by hand, reran the author evidence and both reviewer legs, and added a
spot-check of its own on seeds neither program used. Six findings, none a
counterexample or an unproved load-bearing step. Finding 1, the one real
defect: the dyadic bracket of (c),
sum_j V_j 2^{-(j+1)} < sum_j 1/x_j <= sum_j V_j 2^{-j}, asserts a strict `<`
for full series, but the proof's strictness argument covers finite prefixes
and convergent series only; when sum_j 1/x_j = infinity both members are
+infinity and the strict form fails. It is not load-bearing -- the
equivalence (1)<=>(5) and the contrapositive of (e) use only the non-strict
bracket -- and it has no exhibitable witness (one would be a divergent orbit
with infinite reciprocal sum). The statement's display was not repaired at
filing; [_proof.md](_proof.md) carries a gloss at its (1)<=>(5) paragraph,
marked as not part of the reviewed text, that says so. The other findings are
informational: "Contrapositive" in (e) labels the contrapositive of the
per-orbit implication, which is what the proof proves, and the written
sentence is true (Finding 2); s_0 is a fixed parameter of "W-tame", the only
reading consistent with the bound x_{s_0} 2^W P_inf (Finding 3); "exact
two-sided constants" means explicit, not sharp (Finding 4); the Scope
paragraph's composition sentence with L683 depends on L683's statement,
outside the reviewer's read set, and the grader resolved it (L683's frozen
statement is precisely the floor hypothesis of (e), proved, tier 2 as the
ledger read at the grading of 2026-09-18; L683 reads tier 0 in the ledger, for
want of a graded record of its own) (Finding 5); the bare rerun line in
`evidence/_index.md` presupposes an interpreter with `tools` importable
(Finding 6). That grade's PASS was the tier-1 acceptance of the statement as
it stood before 2026-10-07, citing its `grade.md` and `report.md`. It applies
to the statement field with its Conventions and Scope paragraphs,
[_proof.md](_proof.md), `evidence/_index.md` and `evidence/main.py` as they
stood on 2026-09-18T09:03:29Z, and it does not warrant the corrected
statement, whose tier rests on the second record above. The text of
2026-10-07 differs from that record's reviewed text in five places, the first
four not mathematical: the Scope paragraph's tier remark on L325(e) and the
Conventions paragraph's tier remark on L63, two of the three tier remarks
the commissioning extraction redacted from the reviewer's subject, which read
tier 1 in the current text (the L63 remark since L63's own acceptance was
filed under its `evidence/verify/`), and [_proof.md](_proof.md) carries the
gloss just described, appended on 2026-09-18T12:20:51Z, when this record was
filed; the statement field and `evidence/main.py` are byte-identical to their
text of 2026-09-18T09:03:29Z (still so on 2026-10-02), and every reviewed
sentence of `evidence/_index.md` is unchanged (its `evidence/verify/` link row,
which the extraction omitted, is regenerated). The fourth place, since
2026-10-02: the Scope paragraph's gloss of L683's tier reads tier 0,
kernel-checked, where the reviewed text read tier 2, recording the live standing
of the floor premise that sentence composes with; the gloss is not examined
mathematics, and the grade is not conditional on it. The fifth place: on
2026-10-07 the statement's (c) dyadic bracket was corrected from
"sum_j V_j 2^{-(j+1)} < sum_j 1/x_j" to "<=", the left strict when
sum_j 1/x_j < inf, weakening the display to what [_proof.md](_proof.md)'s
(1) <=> (5) paragraph and its gloss prove (strictness for finite prefixes and
convergent series only), per Finding 1 of the review's `report.md`; the
gloss's closing clause records the correction, and the corrected statement is
the subject of the second record above. That review's dependency reading
likewise classified the mentions of L92, L326, L683 and L63 as none of them
load-bearing.
The filed acceptance of
[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|L647]],
written conditional on six premises standing at tier at least 1, names this
claim among them and reads the record of 2026-09-18; the order is L325, then
L647, recorded on both cards. On 2026-09-05 the Significance and 'Scope and
later progress' paragraphs of this card's body were rewritten to record that
L683 supplies the
reciprocal-sum floor and that clause (e) composes with it to exclude the tame
face; the statement field with its Conventions and Scope paragraphs, the proof
and the evidence were unchanged by that rewrite, which the review of
2026-09-18 postdates.

History by date: the row read tier 1 on 2026-09-17 and was lowered to tier 0
on 2026-09-18T00:26:09Z for want of a retained report or grade; it returned
to tier 1 on the record of 2026-09-18, and since 2026-10-07 the corrected
statement holds tier 1 on the record under
`evidence/verify/refutation_review_2/`. An earlier fresh-context refutation
review, of which only the harness is retained, is described here as having
matched the statement clause-for-clause to the row of record (the deliberate
(d) skip verified against the record's cited-context (d), the dyadic bracket's
right side checked against the canonical section); re-derived every load-bearing
step hostilely (the pigeonhole dichotomy, the mod-3 congruence via
2^{-1} == -1 (mod 3), the telescoping identities (I1)/(I2), the pointwise
inequality t(1-3t)/6 >= 0 on (0, 1/3], the block bracket, and the W-tame
window ledger, with the quantifier order of (e) checked per-orbit); found
both evidence modes green with four external mutation probes convicting red
and fast; audited the doors and the unminted-waypoint consumption rider
against the source lane (the three waypoints named one-for-one, the old
seam-audit flag on the L29(1) frame discharged by the self-contained proof of
(a)); and mounted an original attack the filed evidence never runs -- a
certified log-bracket verification of the (c)(1)<=>(2) constants, exact
Fraction arithmetic with two-sided rational enclosures of e^q on eleven
distinct real orbits and six adversarial synthetic lists including the
boundary x = 1, with a negative control at constant 3.4 (below the true
per-term supremum 1/ln(4/3)) correctly refuted -- that failed to refute the
claim. That harness is retained verbatim under
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier; the
records that do are the two above. The declaration named in the `lean:`
field, `Collatz.L325.claim`, exists in the Lean corpus as the conjunction of
four parts named for clauses (a), (b), (c) and (e), and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide);
the author-recorded statement-correspondence note
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/kernel_correspondence|kernel_correspondence]]
prepares the whole-statement fidelity audit and asserts no tier (its remark
that the ledger row stays `proved | 1 | Collatz.L325.claim` records the row
as it stood when the note was filed; as of 2026-09-17 the row read tier 1).
No independent whole-statement fidelity audit of that rendering is retained, so
the kernel proof does not lift the card above tier 1; the grade declines tier 2
on that ground and names the non-author clean-checkout Lean gate as the other
requirement at that promotion.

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
  [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]; with clause (e)
  it gives the tame-face exclusion recorded in
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post_floor_residual]].
  L325 itself still supplies only the forward implication, with no converse
  proof here.
- [x] Tier 1 for the statement as corrected on 2026-10-07: filed at
  `evidence/verify/refutation_review_2/` -- the subject by date and paths, the
  fresh-context reviewer's report (verdict refutation-failed, four wording
  findings) with its 17 checks, the grader's spot-check, and the grade PASS by
  a grader distinct from author and reviewer, covering (e) read with s_0
  fixed; the claim consumes no premise.
- [x] Tier 1 for the statement as it stood before 2026-10-07: filed at
  `evidence/verify/refutation_review/` -- the subject by
  date and paths, the fresh-context reviewer's report with its
  restatement, twelve attacks and verdict refutation-failed, the reviewer's
  two legs and eight planted controls, the grader's spot-check, and the grade
  PASS by a grader distinct from author and reviewer; L647's conditional
  acceptance reads it, in the order L325, then L647.
- [ ] Tier 2 needs, beside the kernel proof `Collatz.L325.claim`, a retained
  record under `evidence/verify/` of an independent whole-statement fidelity
  audit (subject date, paths, verdict) graded by a separate grader, and
  the non-author clean-checkout Lean gate run at that promotion; the filed
  grade declines tier 2 on this ground.
- [ ] The review's remaining non-blocking repair, an edit to a reviewed byte
  to be disclosed on the standing line when made: say in `evidence/_index.md`
  that the rerun line presupposes an interpreter with `tools` importable
  (Finding 6). It does not affect the verdict. Finding 1's repair of the (c)
  dyadic bracket was made on 2026-10-07 (Standing).
- [ ] Open findings of the second review, none affecting its verdict. The
  grade permits one repair outside the statement field: in
  [_proof.md](_proof.md)'s (1) <=> (5) display, write "<=" on the left and
  replace "(the left inequality is strict once the orbit is nonempty since
  1/x_p > 2^{-(j+1)} strictly)" with "(the left inequality is strict when
  sum_p 1/x_p < infinity, since the positive differences
  1/x_p - 2^{-(j+1)} then sum to a positive finite number)". Made exactly so
  and disclosed on the standing line as where the current text differs from
  the reviewed text, it leaves the acceptance in force. Finding 1's wording
  ("fix a base time s_0" in (e)) would edit the statement field and needs a
  fresh review before it holds a tier; Findings 2 to 4 need no change.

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
