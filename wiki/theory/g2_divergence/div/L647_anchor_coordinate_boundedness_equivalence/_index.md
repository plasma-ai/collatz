---
name: theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence
desc: |
  L647 (anchor-coordinate boundedness equivalence): the moved-corner kill
  {Div and NT and H2 and convergent ledger} = empty is EQUIVALENT to the
  computable word law "no corner word keeps the anchor coordinate Phi_j
  bounded along a subsequence": Phi_j <= B infinitely often stabilizes the
  cylinder-minimum ladder to one positive realizer, which NT drives
  divergent; conversely B1 pins Phi_j on every realized divergent orbit.
  Proved; tier 0: graded acceptance out of force while L683 and L115
  read 0.
tags: []
sources: []
id: L647
statement: |
  CONVENTIONS (the moved-corner residue pincer's anchor-block frame,
  L577's coordinates, restated in-statement). Positive shortcut
  orbit T(x) = (3x+1)/2 (x odd), x/2 (x even); plus lane. A block
  word is a sequence of blocks (d_j, g_j), d_j >= 1 odd steps then
  g_j >= 1 even steps (j = 1, 2, ...); D_j = sum_{i<=j} d_i,
  N_j = sum_{i<=j} (d_i + g_i); 2^{rho_j} = 3^{D_j}/2^{N_j} exact.
  The word constant c_j -- the compounded +1 carries, c <- 3c + 2^k
  at the odd step at elapsed time k -- obeys the deposit recursion
  c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j}(3^{d_{j+1}} - 2^{d_{j+1}}),
  c_0 = 0. If a positive integer n follows the word for j blocks
  then, exactly (Terras vocabulary; L10(a'), tier 1, and L115(i),
  tier 0, read live), (MASTER) 2^{N_j} x_{r_j} = 3^{D_j} n + c_j at the odd
  anchors x_{r_j}, and the seeds following the j-prefix form exactly
  one residue class mod 2^{N_j} -- the prefix CYLINDER, one class
  per prefix, nested in j. n_min(j) is the least positive member of
  the j-prefix cylinder. The ANCHOR COORDINATE is
  Phi_j := rep_{3^{D_j}}(c_j 2^{-N_j}) / 2^{rho_j}, rep the least
  positive representative at the power-of-three conductor. CORNER
  WORD (V >= 0 fixed throughout) = NT (rho_j -> infinity) +
  convergent ledger (sum_j 2^{-rho_j} < infinity) + H2_V-word
  (cofinally 3 d_{j+1} <= 2 g_j + 5V). HYPOTHESES BANK, carried at
  the cited live tiers: (A1, storage identity, tier-0 candidate)
  rep_{3^{D_j}}(c_j 2^{-N_j}) 2^{N_j} = 3^{D_j} n_min(j) + c_j,
  equivalently Phi_j = n_min(j) + Gamma_j with Gamma_j = c_j/3^{D_j}
  > 0, increments exactly 2^{-rho_j}(1 - (2/3)^{d_{j+1}}) > 0;
  (FORCED PACKAGE, tier-0 compositions riding L379's f-bracket and
  L325, both tier 1 read live, and L577(C)(D), tier 1 read live,
  over L683 FLOOR, tier 0) on every divergent positive T-orbit:
  finite bank P_inf < infinity, NT, convergent ledger, and the exact
  anchor factorization x_{r_j} + 1 = (n+1) 2^{rho_j} P_j with P_j
  the even-step bank product, prod over even steps of (1 + 1/(x_i+1)),
  increasing to P_inf; (B1, pinch, tier-0 candidate, conditional on
  the finite bank) (n+1) P_j < 2^{N_j} with the anchor factorization
  gives 0 < x_{r_j} < 3^{D_j}, so the residue is its own positive
  representative -- past J with 2^{N_J} > (n+1) P_inf the threshold
  holds for every j >= J, no asymptotics. CLAIM (the equivalence, in
  the anchor coordinate and free of the coherence lemma): the kill
  {Div and NT and H2_V and sum_j 2^{-rho_j} < infinity} = empty is
  EQUIVALENT to "no corner word keeps Phi_j bounded along a
  subsequence". Mechanisms, part of the claim: (a) for any word,
  Phi_j <= B infinitely often forces ONE positive integer to realize
  the whole word -- A1 plus the nesting of the prefix cylinders
  makes n_min(j) a nondecreasing integer ladder bounded along an
  infinite index set, hence eventually constant, and the stabilized
  value lies in every cylinder; indeed Phi_j is strictly increasing
  on every word (n_min nondecreasing, Gamma strictly increasing), so
  liminf Phi_j = lim Phi_j unconditionally, and on NT words
  bounded-infinitely-often and bounded-eventually coincide -- the
  criterion carries no i.o./all slack; under NT that realizer
  diverges (the even-step bank P_j >= 1 turns NT into divergence);
  (b) conversely B1 keeps Phi_j <= (n+1) P_inf on every realized
  divergent orbit, whose word is a corner word a fortiori (L577(C)/
  the freeze's transfer, tier 1 read live). SCOPE: plus lane only (no twin
  FLOOR) -- the deposit stream is strictly positive on the plus lane
  and FLOOR's calibration is plus-lane-only; on the twin the
  deposits alternate and the bank runs below one (the realized 3x-1
  cycle 5 -> 7 -> 10 -> 5 is an NT word with a convergent ledger,
  bank (8/9)^j < 1, realized and non-divergent) -- both break sites
  named with exhibits. [map: T, shortcut clock; anchor-block
  coordinates (L577); q = 3^{D_j} conductor face; plus lane only]
status: proved
tier: 0
depends_on:
  - L10
  - L115
  - L325
  - L379
  - L577
  - L683
created: 2026-07-31T09:11:32Z
updated: 2026-10-07T20:49:42Z
---

# theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_proof|_proof]]: Candidate proof of L647: the ladder-stabilization direction (A1,
cylinder nesting, bounded-infinitely-often to eventually-constant,
the stabilized value in every cylinder), strict Phi monotonicity
(no i.o./all slack), NT-to-divergence through the even-step bank,
and the B1 converse -- each step extracted from the
moved_corner_residue_pincer route page.

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/_index|evidence/]]: Machine evidence for L647: A1, cylinder nesting, the
nondecreasing n_min ladder, and strict Phi monotonicity
exhaustively on 28,602 block-word prefixes; the CA/CB corner
grammar (256 codes, 4,096 prefixes, Thue-Morse calibration);
ladder stabilization on 12 realized words (206
blocks) with the stabilized integer in every prefix cylinder; the
B1 converse display on all 147/140 transient blocks; two mutation
controls, all counts pinned. Exact int/Fraction arithmetic; stdlib
only; exit 0 = green.

***

**Standing.** Proved (see [_proof.md](_proof.md)); author-recorded
(tier 0): the graded independent review's acceptance, written conditional
on its premises' tiers, is out of force while L683 and L115 read tier 0; the card
cites the grade and asserts no tier of its own. The record is retained under
[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]:
as of 2026-09-17T18:18:48Z the reviewer (fresh-context session, Claude
Fable 5.1; `report.md`) attacked the whole statement and proof -- A1's
storage identity, proved unconditionally by a negative-seed route; the
nested-cylinder stabilization; strict Phi monotonicity; both directions;
the plus-lane scope; the six premises; the five-leg gate, with two
runnable legs under `legs/` and eleven planted controls -- and returned
**refutation-failed** ("The frozen statement of L647 and its proof survive
the commissioned attacks"); the grader (separately spawned fresh-context
session, Claude Fable 5.1; `grade.md`) graded the report **PASS** and
asserted tier 1 for L647 at that revision, holding "only while every row
stands at tier at least 1 with no stale mark" for the six premises L10,
L115, L325, L379, L577 and L683. At filing the live ledger read L10, L115
and L379 at tier 0 (lowered on 2026-09-17T20:31:07Z for want of retained
records of their own; as of 2026-09-17T18:18:48Z all six read tier at least
1), and the report consumes L10(a')/L115(i) for the prefix cylinders and
L379's per-hop factor for the forced package. The grade was written
conditional on those tiers, so the condition governed: the acceptance stayed
out of force while any named premise read tier 0, and the card stayed
author-recorded through 2026-09-18T09:03:29Z; the filing page records the
six rows read. By 2026-09-18 L10, L115 and L379 had returned to tier 1,
each with its own
record filed under its `evidence/verify/` (L115 on the review as of
2026-09-18T04:19:12Z, filed under its card as
`evidence/verify/refutation_review_3/`, its tier moving in the order L47,
L48, L498, L497, then L115). L325, lowered to tier 0 on 2026-09-18T00:26:09Z
on the same ground (as of 2026-09-17T23:05:53Z it read tier 1), returned to
tier 1 at the landing of 2026-09-18 on the graded fresh-context
refutation-charge review as of 2026-09-18T09:03:29Z (verdict
refutation-failed; grade PASS asserting tier 1) filed under its card at
`wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/`.
Checked against the live table at that landing (2026-09-18), the grade's
condition 2 (every one of the six rows at tier at least 1 with no stale
mark) held on all six as of that landing on 2026-09-18: L10 tier 1, L115
tier 1, L325 tier 1, L379 tier 1,
L577 tier 1 and L683 tier 2, and none of the six carried a stale mark (the
table's stale rows are L302 and L303); the grade's filing conditions (the
legs filed and rerun green, the card reconciled, the reviewed bytes named,
roles by model only) were met at filing. A grade written conditional on a
premise's tier is governed by its condition, so the acceptance came into
force at that landing, the premises first and then L647 -- in the order
L10, L115, L325, L379, L577, L683, then L647 -- and the row stood at tier 1
citing `grade.md`. L683 reads tier 0 in the live ledger, kernel-checked and
author-recorded: its non-author fidelity audit is ungraded, with no
non-author clean gate and no grader or decider asserting a tier, and the
six-rung review and grade its card describes are not retained. On 2026-10-07
L115 also returned to tier 0: its statement was corrected that day, and its
fourth review's governing grade asserts no tier. The same condition
therefore takes the acceptance out of force, and this row stands at tier 0,
asserting nothing of its own, until L683 and L115 both read tier at least 1
again with no stale mark.
The statement's mathematics is unchanged since the reviewed revision (the
lowering of 2026-09-17T20:31:07Z changed only standing prose); its text
differs from the reviewed text only in the L683 tier gloss corrected on
2026-10-07 (below), and `_proof.md` differs from the reviewed text only in
its opening standing paragraph: that lowering changed its tier gloss on
L10(a')/L115(i) to tier 0; on 2026-10-07 the gloss was set to the
ledger's tier 1 and the label "candidate proof awaiting adversarial audit"
was replaced by the row's tier-0 standing; and on 2026-10-13 that standing
named L115 beside L683 and the gloss was set to L10(a') tier 1 and L115(i)
tier 0, the proof steps unchanged.
MASTER and the prefix
cylinders consume
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]]/[[theory/models_computation/L115_bounded_excess_fragments/_index|L115]],
each consumed at the standing on its own card; the statement's glosses on
L10(a') and L379 record the standing as of 2026-09-17T18:18:48Z, the
reviewed date, and on 2026-10-07 its gloss on L115(i) was set to the
ledger's tier 0, L115's corrected statement holding no tier; the finite-bank/anchor package consumes
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]],
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]],
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] and
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] at the
standings recorded in the live ledger; the statement's gloss "L683 FLOOR,
tier 1" was corrected on 2026-10-07 to "tier 0", the live ledger's tier, with
the mathematics unchanged, and its gloss
"L325, both tier 1 read live" records the standing as of
2026-09-17T18:18:48Z and reads so again (L325 read tier 0 from
2026-09-18T00:26:09Z, lowered for want of a retained record of its own,
until the landing of 2026-09-18). A1 and B1 are local mechanisms re-derived
in the filed report rather than unverified external premises.

An earlier fresh-context verification of this claim as of
2026-07-31T10:06:08Z attacked A1's wrap condition, the nested-cylinder
stabilization limit, strict Phi monotonicity, both directions, the plus-lane
scope, all five evidence legs, and every dependency, and returned
refutation-failed; its report is not retained (the verifier's tracked
`report.md` as it stood on 2026-07-31T15:08:23Z, the sections headed L647,
was removed from the tree on 2026-09-05), no grade was filed, and it is
history, not the warrant for any standing. Its verdict section read:
“refutation-failed — A1's wrap condition, the nesting/stabilization limit,
strict Phi monotonicity, both implications, the plus-lane scope, the
five-leg gate, and every load-bearing dependency survived the attacks.” The
reviewer of the `refutation_review/` record disclosed reading this whole
card, including the standing prose that then named that earlier cycle's
attack surfaces and quoted its ruling, the significance paragraph and the
roadmap; the grader weighed the exposure as immaterial -- "this does not
defeat independence": the standing prose "is what checklist item 'Verifier
quotations are claims' requires the reviewer to check, and the reviewer did
check it (finding 6)"; "The fact that L647 already stood at tier 1 was in
allowed material regardless: the frontmatter `desc` ('Independently
survived; tier 1'), `tier: 1`, `status: proved`, and the allowed
`standing.md` row"; and "Nothing in the report could only have
come from excluded material" -- and the record's filing page states the
ruling.

**Significance.** The corner kill becomes a computable word law with
no orbit quantifier remaining: boundedness of one word-computable
functional, on one word class, decides the face — and the criterion
carries no i.o./all slack because Phi_j is strictly increasing on
every word. The row is free of the route's coherence lemma (iii),
which is refuted as stated and open for the corner class. Rendering
note: the route page writes the kill set with H2 unsubscripted; V is
carried here as the fixed corner-word parameter, and neither direction
of the equivalence consumes H2 — it rides both hypothesis banks at the
same V.

**What this claim does NOT assert.** No repulsion: it does not prove
`Phi_j -> infinity` (equivalently `n_min` unbounded) on any corner
word — that is the route's open gap 5, untouched, and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] is not
advanced at the ledger level. No mantissa-scale statement: the
equivalent mantissa criterion and the RATE lever stay on the route
page. The twin is out of scope by construction (both break sites are
named in-statement with the 3x-1 cycle exhibit); the constant-stride
ghost (L34, bare id) has no residues and no FLOOR — the chain consumes
exact plus integrality at every hop.

## Roadmap

- [x] Minted from the moved_corner_residue_pincer route page's audited
  equivalence paragraph; the cited audit is the batch
  identity audit (of 2026-07-31T03:21:52Z), carried on the route page.
  Tier 0; machine gate green.
- [x] Composition recorded on
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]:
  that route's item-5 DICT dictionary (tier 0, candidate proof)
  proves the bounded-depth IFF in this claim's coordinate — at
  globally bounded depth Phi_j -> infinity iff Z_j -> infinity — with
  the exact caution that the route's augmented minimum n_min^+(j)
  differs from this claim's plain n_min(j) by exactly t_j 2^{N_j}.
  The composition did not itself discharge the verify debt, and the
  earlier fresh-context verification as of 2026-07-31T10:06:08Z
  described in Standing has no retained record; the review as of
  2026-09-17T18:18:48Z does.
- [x] Independent review filed: the fresh-context refutation-charge review
  as of 2026-09-17T18:18:48Z (verdict refutation-failed) and its PASS
  grade asserting tier 1 are retained under
  `evidence/verify/refutation_review/` with the reviewer's two
  legs. The report of 2026-07-31T15:08:23Z (verdict refutation-failed as
  of 2026-07-31T10:06:08Z) is not retained and ungraded.
- [ ] Tier 1 in force: the grade was written conditional on L10, L115,
  L325, L379, L577 and L683 all standing at tier at least 1 with no stale
  mark, so the condition governs; L10, L115 and L379 read tier 0 in the live
  ledger at filing and returned to tier 1, each with its own record filed
  (L115 last in the order L47, L48, L498, L497, then L115; L115 reads tier
  0 again from 2026-10-07, its corrected statement holding no tier, so the
  condition is not met), and L325 read
  tier 0 from 2026-09-18T00:26:09Z (as of 2026-09-17T23:05:53Z it read tier
  1) until its graded review as of 2026-09-18T09:03:29Z was filed under its
  card; all six read tier at least 1 with no stale mark at the landing of
  2026-09-18, and the row stood at tier 1 citing the grade, in the order
  L10, L115, L325, L379, L577, L683, then L647. L683 reads tier 0 for
  want of a graded record of its own, and L115 again reads tier 0, so the
  acceptance is out of force and the row is author-recorded until L683 and
  L115 both read tier at least 1 again with no stale mark. The open mathematical gap remains repulsion/unboundedness of
  Phi on every corner word, not verification of this equivalence.

## Research

Approaches and exploratory work concerning L647 are collected in
[[research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/_index|its research collection]].
