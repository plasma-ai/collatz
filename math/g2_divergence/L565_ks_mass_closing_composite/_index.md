---
name: g2_divergence/L565_ks_mass_closing_composite
desc: |
  L565 (conditional KS-mass cashing lemma -- refuted as stated by
  the pool2 pooled verification, re-scoped in place): under five
  named financing hypotheses (exhaustive window-class allocation,
  per-class charge/count caps, an all-levels up-exit tail,
  convention routing, dominance over sum_j j R_j 2^{-j}) the
  charged beyond-threshold window mass is finite, and L343(c) +
  L330(a) cash finite run mass and the reciprocal-sum floor. No
  unconditional DIV closure. Map: T / Syracuse odd points.
tags: []
sources: []
id: L565
statement: |
  Setting as in L325/L343: T(x) = (3x+1)/2 for odd x, x/2 for even
  x; distinct-values positive T-orbits (all divergent orbits).
  N^bT_j is the orbit's lifetime count of non-dipping
  beyond-threshold level-j windows under the pinned convention,
  g*(j) + 1 is Lemma ST's per-window dwell charge, and R_j is the
  level-j run count. (CONDITIONAL KS-MASS CASHING LEMMA): fix a
  distinct-values positive T-orbit and one pinned corridor/window
  convention. For a returned window W let c(W) be its pinned number
  of chained run segments, and put C_j = floor((66j+100)/100), so
  c(W) <= C_j is exactly c(W) <= 0.66j+1. Assume: (1) the orbit's
  level-j entries admit an
  exhaustive disjoint allocation into the stated window classes,
  with the stated visit-to-run multiplicities; (2) writing the
  non-dipping beyond-threshold windows as the free priority
  trichotomy (i) the pinned Lemma-ST class / (ii) outside (i) with
  c(W) <= C_j / (iii) outside (i) with c(W) > C_j — the trichotomy
  itself is definitional (complementary inequalities) and carries
  no hypothesis content; the priced hypotheses are the three
  count/charge bounds — (i) O(j) charge and an eventual O(2^j/j^3)
  count; (ii) charge at most (2L*(j)-1)c(W)=O(j^2) and an eventual
  O(2^j/j^4) count; (iii) the same per-run factor 2L*(j)-1=O(j)
  and weighted count sum_W c(W)=O(2^j/j^3). Clause (iii)'s
  weighted count is a named hypothesis, not a filed theorem — and
  no filed row carries clause (ii)'s j^-4 count either (the
  graved-leg section on the financing route records that the
  L341(iii) census cannot supply either count shape on this
  class); (3)
  the up-exit class satisfies such a bound at ALL sufficiently
  large levels, not merely through 10^5; (4) the exact threshold
  functions and the pinned convention route every relevant window
  into one of these classes; and (5) the resulting charged-window
  sum dominates sum_j j R_j 2^{-j}. Then every one of (2)(i)--(iii)
  contributes O(j^-2) to the level-j charged mass after multiplication
  by 2^-j, so the total charged-window sum is finite. Consequently
  sum_j j R_j 2^{-j} < infinity, so L343(c)
  and L330(a) imply finite run mass and the reciprocal-sum floor
  on this orbit. This is a conditional theorem schema, not an
  unconditional claim about any Collatz orbit.
status: proved
tier: 0
depends_on:
  - L325
  - L330
  - L343
created: 2026-07-27T12:52:50Z
updated: 2026-08-01T01:59:00Z
---

# g2_divergence/L565_ks_mass_closing_composite

[[g2_divergence/_index|..]]

[[g2_divergence/L565_ks_mass_closing_composite/doors/_index|doors/]]: The composite's honest gaps as doors: the composed write-up
(G1), the up-window tail past the exact-certificate range (G2),
the Lemma ST statement import (G3), and the threshold/convention
pin (G4).

[[g2_divergence/L565_ks_mass_closing_composite/evidence/_index|evidence/]]: Machine evidence for L565: the composition's convergence
arithmetic verified exactly with the financing caps as named
hypotheses -- threshold comparison, the ST and low-chain routes'
summability (termwise integer bounds + telescoping closed
forms), the analytic tail's geometric domination via integer
certificates, and the below-threshold constant. The high-chain
weighted interface is not separately instantiated by this driver.

[[g2_divergence/L565_ks_mass_closing_composite/leads/_index|leads/]]: The claim's
lead folder: durable graded observations on the KS-mass composite and its
up-window tail -- the volume-register duplication reading of the G2 door. Tier-0
by construction; one directory per idea.

[[g2_divergence/L565_ks_mass_closing_composite/routes/_index|routes/]]: The claim's
route folder: researched, actionable approaches to the composite's open doors --
currently the strip-face occupancy reformulation purchased from the lambda ledger's
linear cone. Tier-0 by construction; one directory per idea.

***

**Significance.** This is kill(S)'s recorded closing shape, carried at its
warranted strength: a conditional cashing lemma. After the dwell-cap theorem
[[g2_divergence/div/L343_dwell_cap_theorem/_index|L343]] closed the
hover channel, the DIV face's floor program reduced to the spray
residual (S) -- entry counts across blocks -- and this row records the
cashing arithmetic for it: IF a charged mass bound on beyond-threshold
windows is financed leg by leg (the five hypotheses), THEN the
window-to-run conversion and the run-mass ledger
([[g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a))
deliver the reciprocal-sum floor on that orbit. The unconditional
composite this id once asserted -- KS-MASS as a theorem on every
distinct-values orbit, closing the (S)-leg and the DIV face outright --
is refuted as stated; the defect record below carries the exact
witnesses, and no DIV-face closure is asserted on this page.

**Area frame.** [[g2_divergence/_index|The g2_divergence chapter frames
L565 as the closing composite of its spray frontier: the KS-mass
bound financed leg by leg, whose two-band closure would pay both
cells of the floor]].

**Standing (refuted as stated; re-scoped in place).** Recorded by its author;
tier 0. The row's original unconditional statement was **refuted as stated** by
independent pooled fresh-context verification charged to refute it -- the pool2
steward, whose report is committed at
`.fractal/main.collatz.g2p.verify_g2p_pool2/REPORT.md` (lot 1), with its
runnable countermodel harness beside it at
`.fractal/main.collatz.g2p.verify_g2p_pool2/harness/l565/`. The statement now
carried is the re-scoped warranted clause set: a conditional cashing lemma
whose five hypotheses name exactly what the refutation showed missing. The
original statement is superseded -- retained in git and quoted whole in the
report's lot-1 restatement -- and, per the L416--L419 precedent, a superseded
statement stays citable, never relied on. What survives, warranted: the
primary arithmetic implication (O(j) charge against an eventual
O(2^j/j^3) count); the low-chain ST-free implication (O(j^2) charge against
an eventual O(2^j/j^4) count); the high-chain weighted implication
((2L*(j)-1)=O(j) against sum_W c(W)=O(2^j/j^3)); in all three cases the
normalized level mass is O(j^-2). Also surviving: the proxy
threshold arithmetic 0.6637 j > 0.6309 j + 1 <=> j >= 31 for integral j -- a
statement about the rounded leading slopes only, NOT a comparison of the exact
functions Theta_eps(j) and r(j) + 1; and the conditional cashing through
[[g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](c) and
[[g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a), both tier
1, with L343 already discharging the hover channel. No unconditional bound on
the actual lifetime counts N^bT_j, no exhaustive partition of actual runs, and
no DIV closure survives. The exact-arithmetic author leg (`evidence/main.py`,
the caps as named hypotheses) and the independent pool2 leg both support the
surviving arithmetic; the pool2 leg additionally supplies logical
countermodels proving that finite certification plus quoted slopes does not
entail the universal orbit assertion.

**Three-way clause-(2) adjudication (candidate proof, tier 0).** Give the
Lemma-ST class priority, and partition its complement by the exact integer
test `100c(W)<=66j+100`. This is disjoint and exhaustive by trichotomy, with
no asymptotic inference. On the low side,
`c(W)<=C_j<=0.66j+1=O(j)` and L343(a)'s per-run cap
`2L*(j)-1=O(j)` give O(j^2) charge per window; the filed j^-4 count
hypothesis makes its normalized level contribution O(j^-2). On the high
side no pointwise chain-factor bound survives. Its exact replacement is the
explicit weighted-count hypothesis
`sum_W c(W)=O(2^j/j^3)`; multiplying by the same O(j) per-run cap and by
`2^-j` again gives O(j^-2). The ST side is the original O(j) by j^-3
calculation. Summing `sum_j O(j^-2)` proves the conditional cashing
conclusion once hypotheses (1), (3)--(5) route and dominate the same windows.
The high-chain hypothesis is the unfinanced residue, not a result smuggled
from the census.

The exact finite census that forced this split is deliberately weaker than
an asymptotic theorem. Under proxy A, its low/high counts at j=10,12,14 are
`8/38`, `16/0`, `86/17`; under proxy B they are `5/38`, `10/0`, `70/17`.
The corresponding HIGH chain-weighted sums are `578,0,217` under either
proxy (the HIGH sets coincide at these sampled levels).
The first high-chain witness is j=10, exit 1029, return 1079, gap 29,
valuation sum 46, with 18 chained segments >7.6. Exact Theta_eps is unpinned,
so these are only the two registered proxy classes. In particular the data
neither prove nor refute either asymptotic count hypothesis. Scope of the
forcing, two-sided (the extended census on the financing route,
evidence/extended_levels): the registered non-dipping filter excludes
nothing at any enumerable level (the operational corridor class coincides
with the unfiltered class there, proven by exhaustive enumeration through
j = 30, where the display fails at every level 16-30 with 25-40%
violation share), while the asymptotic corridor restriction itself is
untestable by any feasible census — the census decides the display
question on the operational class and cannot engage the corridor
hypothesis beyond it.

This high-chain residue is distinct from the narrow **threshold sliver**
`Theta_eps(j)<gap<g*(j)` recorded on the route: that threshold sliver has a
definitional `runs<=gap` financing once its exact thresholds are pinned. The
new residue is classified by actual chain count after the ST-priority split.
The source-level statement and scope of Lemma ST (cross-horn entry 6) remain
an explicit dependency debt.

**Sign-site.** This bookkeeping preserves the charged identity's quartet:
the movable convention `+1` at the charge/share endpoint, and the three
nonmovable theorem signs `2^{E+1}>3^g` (positive affine carry from `3x+1`),
L330(c)'s `#up=#down+1`, and carry positivity. The split provides no
sign-blind kill; it is only a conditional financing schema.

**Defect record (pool2, lot 1).** The exact defects of the superseded
statement, each with the audit's witness or missing-warrant citation:

| Defect | Location / type | Audit witness or missing warrant |
|---|---|---|
| G1, composed write-up | Missing entailment | No disjoint/exhaustive allocation of every entry R_j to the charged window classes; L539 merely quotes the all-other-classes conclusion. |
| G2, up-window tail | Infinite-family gap | The exact range stops at j = 100000. The pool2 countermodel N_j = 0 up to 100000, N_j = floor(2^j/j) afterward satisfies the finite-range package and has every charged term at least 83/250. |
| G3, Lemma-ST scope | Quantifier/scope gap | ST is stated for crossing windows; the superseded statement applied it to every beyond-threshold non-dipping window. The j^4 fallback is only conditional until its cap covers the same exhaustive class. |
| G4, convention/threshold pin | Definition gap | The superseded statement substituted rounded leading slopes for the exact functions. The exact countermodel Theta-hat(j) = ceil(6637 j / 10000), R-hat(j) = floor(6309 j / 10000) + 2 has equality at j = 40. |
| Source caps | Contract-(e) and content gap | L536--L539 are tier 0 and their own evidence expressly does not prove the cocycle/Paley-Zygmund theorem, hidden-factor count, far-band asymptotic, visit cap, or class partition. |
| Consequence language | Overclaim | "(S)-leg closes" and "DIV face closes" were asserted unconditionally while G1--G4 stand open. |

**Ranking note.**
[[g2_divergence/L585_regular_variation_capacity_package/_index|L585]], the
regular-variation capacity package, stands at tier 1 on the live ledger and
ranks into this lane as FENCE plus prosecution target: its floor and resolvent
clauses fence the weight-design space (no positive regularly varying weight is
both summable and uniformly strictly sub-duplicating, so every witness of bare
sub-duplication is irregular at some scale), and its Theorem R converts
level-uniform content feasibility into finite-antichain packing -- prosecutable
on the pinned beyond-Theta tube family, exactly the window family this row's
hypotheses charge. Its tier-1 standing is read live from the ledger; the
countersign is the root's.

**What this claim does NOT assert (G5).** FLOOR additionally needs
kill(FD) -- delivered only through
[[g2_divergence/L393_exact_factorization/_index|L393]](d), whose
reduction rides the corridor weld at recorded standing; that link
is outside this lemma and stays flagged there. Nothing here
touches kill(CARRY) or the G2' sufficiency rider (G2' <=> kill(DIV)
AND kill(CARRY) remains working advice, not a theorem). No claim is
made that the financing legs' certificates transfer to this corpus
without re-verification, and none of hypotheses (1)--(5) is asserted
to hold on any orbit.

## Independent target discharge

L565 remains a valid conditional theorem schema: none of its five hypotheses
or implications is retracted.  Its stated conclusion
`sum_j j R_j 2^{-j}<infinity` is the target of L651 (tier read live), which
supplies it on every divergent positive orbit using the per-window census and
run injection with none of L565's clauses.  **Grading of record (pool9 pooled
verification, lot a):** the retirement of the five-clause financing program
rode L651's pinned sharp-route proof chain and is refuted-as-stated at that
chain; L651's proof is restated in place at the conservative census exponent
(139/140), and the retirement re-arms only when that restatement survives a
fresh adversarial audit.  Until then the retirement is not of record; the
fenced reading (no carry-flatness/DECAY route charges those clauses merely to
re-buy the ledger L651 targets) stands as working advice at L651's tier-0
standing, and the window classification remains usable only for a separately
named non-ledger payoff.

## Roadmap

- [x] Refuted as stated by the pool2 pooled verification (lot 1) and
  re-scoped in place onto the warranted conditional clause set; the defect
  record above carries the exact witnesses.
- [x] Adopted onto the owning front's working board at tier-0 standing,
  with the price note of record: this row's target ({divergent and
  cofinally tame} empty, via FLOOR) buys MORE than the frozen DIV face
  needs — the H2 conjunct is unspent here, and the H2-restricted
  alternative (the strict-candidate program on the
  [[g2_divergence/L568_coset_minimum_reduction/doors/windowed_minimum_bound/_index|windowed_minimum_bound
  door]], clause (ii) carried by
  [[g2_divergence/div/L581_supercritical_count_escape/_index|L581]])
  attacks a smaller cell with one more hypothesis in hand. Both prices
  stand on the shelf; neither retires the other.
- [x] The financing legs stand as live tier-0 filings with source
  provenance retained: L358 -> [[g2_divergence/div/L536_corridor_entrance_band_package/_index|L536]],
  L382 -> [[g2_divergence/div/L537_corridor_middle_band_wedge_kill/_index|L537]],
  L383 -> [[g2_divergence/div/L538_far_band_window_cap/_index|L538]], and
  L390 -> [[g2_divergence/L539_chain_suffix_visit_cap/_index|L539]].
  The re-scoped statement consumes none of them: hypotheses (1)--(5) name
  what a financed instantiation must prove, and the defect record prices
  why the current filings do not prove it.
- [x] Conclusion financing named via
  [[g2_divergence/div/L651_ks_ledger_power_saving/_index|L651]] (tier read
  live): the target sum_j j R_j 2^{-j} < infinity is supplied on every
  divergent positive orbit with none of hypotheses (1)--(5) -- the
  independent-target-discharge section above, which carries the pool9
  grading of record: the retirement re-arms only when L651's conservative
  restatement survives a fresh audit. L565 itself is neither refuted nor
  stale.
- [ ]
  [[g2_divergence/L565_ks_mass_closing_composite/doors/composed_write_up/_index|composed_write_up]]
  (G1 -- discharges hypothesis (1)) -- retained for its named non-ledger
  consumer: the exhaustive window-to-run allocation is also the
  orbit-run-decomposition object the source program's kernel spine needs.
  The remaining doors --
  [[g2_divergence/L565_ks_mass_closing_composite/doors/up_window_tail/_index|up_window_tail]]
  (G2 -- discharges hypothesis (3)),
  [[g2_divergence/L565_ks_mass_closing_composite/doors/lemma_st_scope/_index|lemma_st_scope]]
  (G3 -- discharges hypothesis (2)(i)'s scope),
  [[g2_divergence/L565_ks_mass_closing_composite/doors/threshold_pinning/_index|threshold_pinning]]
  (G4 -- discharges hypothesis (4)) -- financed only the ledger
  conclusion, which L651 supplies; they are owed again only when a
  non-ledger consumer names them.

**Offered-import note (from an out-of-area survey digest; tier-0
digest-grade intake).** An l2 fair-share supply chain -- a Fejer
majorant/minorant dictionary plus a Plancherel floor -- is offered as a
digest-grade import serving the up-window tail (the G2 door): supply at
band length T needs Phi_u(M/T) < |A|, which is easier for longer bands,
and an l2 fair share of the twisted prefix implies that all but
4\*C2\*2^(kL)/T of band translates carry at least half the expected
supply. The proof sketch is off-branch; the pointer stays plain text
until a merge lands the pages.

**Averaged-regime scope note (tier-0 digest-grade).** In the
dyadically-AVERAGED regime this row's mass sum consumes, the averaged
literature genre (the twist-uniform orbit-l2 line) is disqualified only
for L568's per-row constant, NOT for this row's tail -- the recorded
easy/hard polarity inverts in the averaged regime.

**Board-adoption docket** (first named item; owned here, not yet
executed):

- [ ] Pressure-certificate condition check: whether the up-window count
  2^{0.9502 j} is a transfer-operator/matrix-product quantity; if it
  is, the per-j certificate treadmill collapses to one strict
  spectral-radius inequality (interval arithmetic, one finite
  computation).

**Context (published frontier map; tier-0 digest-grade, off-branch).**
Density and twist have never been published in one theorem; the l2 fair
share is the minimal import filling that gap.

**Next:**

1. composed_write_up (G1) -- the one clause with a named non-ledger
   consumer: write the window-to-run-to-mass bookkeeping as ONE verified
   argument delivering hypothesis (1)'s exhaustive disjoint allocation;
   it is the orbit-run-decomposition object the source program's kernel
   spine needs. No other door is owed for the KS ledger itself --
   [[g2_divergence/div/L651_ks_ledger_power_saving/_index|L651]] supplies
   that conclusion without any of hypotheses (1)--(5).
