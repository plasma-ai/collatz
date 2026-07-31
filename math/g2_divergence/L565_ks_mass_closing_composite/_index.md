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
  convention. Assume: (1) the orbit's level-j entries admit an
  exhaustive disjoint allocation into the stated window classes,
  with the stated visit-to-run multiplicities; (2) every
  non-dipping beyond-threshold class satisfies either (i) the
  Lemma-ST O(j) charge and an eventual O(2^j/j^3) count, or (ii)
  the ST-free O(j^2) charge and an eventual O(2^j/j^4) count; (3)
  the up-exit class satisfies such a bound at ALL sufficiently
  large levels, not merely through 10^5; (4) the exact threshold
  functions and the pinned convention route every relevant window
  into one of these classes; and (5) the resulting charged-window
  sum dominates sum_j j R_j 2^{-j}. Then
  sum_j (g*(j) + 1) N^bT_j 2^{-j} < infinity in the primary case
  (and the corresponding ST-free charged sum is finite in case
  (ii)). Consequently sum_j j R_j 2^{-j} < infinity, so L343(c)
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
updated: 2026-07-31T12:32:45Z
---

# g2_divergence/L565_ks_mass_closing_composite

[[g2_divergence/_index|..]]

[[g2_divergence/L565_ks_mass_closing_composite/doors/_index|doors/]]: The composite's honest gaps as doors: the composed write-up
(G1), the up-window tail past the exact-certificate range (G2),
the Lemma ST statement import (G3), and the threshold/convention
pin (G4).

[[g2_divergence/L565_ks_mass_closing_composite/evidence/_index|evidence/]]:
Machine evidence for L565: the composition's convergence arithmetic verified
exactly with the financing caps as named hypotheses -- threshold comparison,
both charge routes' summability (termwise integer bounds + telescoping closed
forms), the analytic tail's geometric domination via integer certificates, and
the below-threshold constant. Exit 0 = green.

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
statement stays citable, never relied on. What survives, warranted: the primary
arithmetic implication (if g(j) + 1 <= C j and N_j <= C' 2^j/j^3 for all
sufficiently large j, then sum_j (g(j) + 1) N_j 2^{-j} < infinity, by
comparison with C C' sum j^{-2}); the ST-free implication (charge at most
C j^2 per charged window against eventual counts N_j <= C' 2^j/j^4); the proxy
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
- [ ]
  [[g2_divergence/L565_ks_mass_closing_composite/doors/composed_write_up/_index|composed_write_up]]
  (G1 -- discharges hypothesis (1)),
  [[g2_divergence/L565_ks_mass_closing_composite/doors/up_window_tail/_index|up_window_tail]]
  (G2 -- discharges hypothesis (3)),
  [[g2_divergence/L565_ks_mass_closing_composite/doors/lemma_st_scope/_index|lemma_st_scope]]
  (G3 -- discharges hypothesis (2)(i)'s scope),
  [[g2_divergence/L565_ks_mass_closing_composite/doors/threshold_pinning/_index|threshold_pinning]]
  (G4 -- discharges hypothesis (4)) -- the recorded defects as doors.

**Next:**

1. up_window_tail (G2) -- the sharpest single purchase left on the
   DIV face: extend the exact far-band certificate past
   j = 100000, or prove the analytic ~2^{0.9502 j} law as a
   theorem; the pool2 countermodel shows nothing weaker closes
   hypothesis (3).
2. composed_write_up (G1) -- write the window-to-run-to-mass
   bookkeeping as ONE verified argument delivering hypothesis (1)'s
   exhaustive disjoint allocation; it is also the
   orbit-run-decomposition object the source program's kernel spine
   needs.
3. lemma_st_scope (G3) -- prove ST on the beyond-threshold
   non-dipping class, or route around it via the ST-free charge on
   the j^4-shaped caps at the same exhaustive scope.
4. threshold_pinning (G4) -- pin one wedge-kill variant and one
   window convention through every leg, comparing the exact
   functions rather than the rounded slopes (the exact countermodel
   in the defect record marks the trap).
