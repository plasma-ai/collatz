---
name: theory/spine_potential/L528_g2_prime_top_density_kill
desc: |
  L528 (G2' top-density kill): no divergent positive T-orbit has a
  bounded-depth pd subsequence -- the top-density horn of
  divergence, qualitative form. One of the three fronts of the L315
  decomposition. Open; map: T.
tags: []
sources: []
id: L528
statement: |
  With pd times and checkpoint depths as in L527: no divergent
  positive T-orbit has a bounded-depth pd subsequence -- for no
  n >= 1 with a divergent T-orbit is there a depth bound V such that
  beyond every index K some pd time k >= K has v2(T^k(n)+1) <= V.
  [map: T]
status: open
lean: Collatz.L528.statement
depends_on: [L527, L529]
created: 2026-07-23T20:35:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/spine_potential/L528_g2_prime_top_density_kill

[[theory/spine_potential/_index|..]]

***

**Significance.** The G2' front of the program: the top-density shape of
divergence, in which some fixed depth bound is met by pd checkpoints
beyond every index. Together with the tower kill
([[theory/spine_potential/L527_g1_tower_kill/_index|L527]]) it exhausts
divergence ([[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]),
since the horns partition classically (H1 is literally not-H2,
kernel-proved as `Collatz.L527.h1_iff_not_h2`); that is how it enters the
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]
decomposition. The pd vocabulary (D3, pd times, depths) is L527's; the
divergence notion is L529's.

**Qualitative by design.** H2 here is the qualitative bounded-depth
subsequence shape. The `O(log N / N)` bound of
[[theory/wall/wallb/d1/L304_end_to_end_map/_index|L304]] AF(ii) is a
one-sided bound on the signed defect of the odd-step density over a
window between pd times, not a count of pd events and not a supplied
exclusion mechanism; it is deliberately NOT part of the target shape, so
that a kill of this claim kills exactly the horn and not an artifact of
the bound's constants.

**Standing.** Open. The Lean statement shell is the declaration named in
the `lean:` field; it passes the axiom audit, and no tier rides a
statement shell. The mathematics of this front lives in the
[[theory/g2_divergence/_index|g2_divergence area chapter]] -- the divergence
corpus this shell names as its target.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the decomposition's top-density front (G2'): a
kill shell open by design, whose mathematics lives in the divergence
corpus it names]].

**A residence pattern excluded for every divergent orbit.**
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 (tier 1, conditional on a published Subspace theorem) bounds how long an orbit with distinct values can stay in separated bands of width a factor 4]]:
for large X, not for about `sqrt(X)` consecutive odd steps of which all
but a fraction `10^-10` have their value in such bands below X. This
holds for every divergent orbit, whatever its depths, so it applies to
the bounded-depth shape of this claim and to the other shape alike. It
is not a conjunct of this claim, and no reduction of this claim to
residence in bands is on file. A divergent orbit with a bounded-depth pd
subsequence escapes it by rising above X before about `sqrt(X)` odd
steps have passed, or by leaving the bands more often than the
tolerance allows. The result is asymptotic, its threshold is not
effective, and it gives nothing at any explicit size.
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1, conditional on the same theorem and on an exact finite count) gives the same exclusion for bands of width five]],
with the same limits, and for bands of width eight only for stretches
longer than about `X^0.6204`.
[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0), clause (b1), proves that at width eight such a stretch must hold a fixed share of pd values of depth one: among `N >= c sqrt(X)` pairwise distinct consecutive odd values of an orbit, with at most `delta N` of them outside bands `[L, 8L)` below X whose lower edges are a factor 16 apart, more than `lambda N` are pd of depth one, for every `lambda < 0.0585...`, some `delta > 0` and every large X]].
Clause (b1) rests on an exact finite count and uses no other claim;
clauses (b2), (c1) and (c2) of L13569, and (c3) for `n >= 65`, rest
on L328. No threshold is computed.

## Roadmap

- [x] Statement shell kernel-held: `Collatz.L528.statement` passes the
  axiom audit; the horn shape is deliberately qualitative (the density
  pinch is ammunition for a killer, not part of the target); no tier
  rides a statement shell.
- [x] Tape-form face recorded:
  [[theory/spine_potential/L686_tape_form_g2p_horn/_index|L686]] (tier 0) states
  this horn's kernel-held tape-form equivalent
  (`Collatz.L601.l528_iff_l528TapeForm`) — an alternate statement of the same
  horn through which a proof may land; the statement module and its fidelity
  audit are this claim's. A proof through the tape face must consume the +1
  at L601's carry recurrence; the equivalence alone establishes nothing about
  the horn (L686's own roadmap note).
- [x] Walled:
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/twisted_continuant_invariant/_index|twisted_continuant_invariant]];
  dead with certificates:
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/forced_window_reduction/_index|forced_window_reduction]]
  (both pointwise deciders of the windowed coset-minimum reduction refuted —
  scale, anchor coincidence, realizability; reopening condition, three
  clauses on the route card: a non-finitary divergence-only family cut whose
  functional is neither value-comparable nor linear-corridor-triggered).
- [ ] Primary end-to-end sketch:
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/div_face_direct_kill/_index|div_face_direct_kill]]
  — the chain L315 (held, tier 2) → the face split at the cofinal-tameness
  clock (held at route level, tier 0, through
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form]]; its
  clearance reading rides L577) → the direct DIV-face kill {Div∧CT∧H2}=∅,
  reduced to the H2 cap SC_HIRC (clause (iii) of the windowed-minimum door's
  bar) by
  [[theory/g2_divergence/div/L581_supercritical_count_escape/_index|L581]],
  which carries the bar's clause (ii), with the
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/mantissa_center_dictionary/_index|mantissa_center_dictionary]]
  lead carrying the DIV kill's orientation (depth = commitment to the −1
  core; supercritical centers sign-repelled; the realizability fence) → the
  CARRY face. Since the
  floor L683 with L325(e) puts every divergent orbit on the not-tame side,
  the live obligation is the unsplit {Div∧H2}=∅. Second sketch:
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/board_composition_path/_index|board_composition_path]]
  — the DIV side closed by the floor, the CARRY side composed from the
  reductions L565 to L568 over L343, L393, and L396; it shares the CARRY face
  with the primary sketch. The ranking of all sketches is on
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|routes/]].
- [ ] Bounded-depth-returns sketch:
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|bounded_depth_returns reduces the whole H2 target to one joint certificate supplier]]
  — induce on every shallow pd anchor of a hypothetical divergent positive H2
  orbit, keep both endpoint banks of each return, and read the full tape's unique
  two-adic seed, which is the orbit's own n; a nonzero integer form `A_r n+B_r`
  whose dyadic precision outruns its height then contradicts itself. The open link
  (its GAP 1) is constructing such forms nonzero at that same n on the same
  indices.
  [[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014 shows the unrestricted wordwise certificate condition equivalent to L528 itself]],
  so that condition is no weaker keystone;
  [[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_index|L1011's primitive Hankel forms are unboundedly nonvanishing at the same seed]]
  without the needed height estimate, and
  [[theory/g2_divergence/L1020_complementary_return_certificates/_index|L1020's complementary-return cancellation supplies the forms on specified bounded-depth and deep-excursion classes]],
  with coverage of the hypothetical integer orbit still open. These claims are
  proved at tier 0, author-recorded; the sketch claims no referee confirmation.
- [ ]
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/div_ks_mass/_index|div_ks_mass]]
  (DIV face): superseded -- the DIV face closes on the composition of L683
  (tier 0, kernel-checked) with L325(e) (tier 1), recorded at
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post_floor_residual]],
  whose statement still owes a claim card; the KS-mass composite is no longer
  needed for this face, and its mathematics stays recorded on the door.
- [ ]
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/carry_four_gaps/_index|carry_four_gaps]]
  (rank 1, CARRY face): L566 (tier 0, refuted as stated and re-scoped in
  place) is a conditional two-branch sufficiency template split on the
  carrier depth d_i = v_2(x_i + 1) -- IF a proved SAT package kills the
  bounded branch and a proved DEEP inventory, the L548-to-L568 weld, and a
  consumer-strength windowed-minimum inequality kill the unbounded branch,
  THEN the CARRY face is empty. Its four doors (three on the bounded branch,
  the fourth the DEEP windowed-minimum obligation) are named obligations
  inside those hypotheses; closing them instantiates the SAT hypothesis and
  part of the DEEP hypothesis, and no theorem on record makes them exhaust
  either branch.
- [ ]
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/coset_minimum_gate/_index|coset_minimum_gate]]
  (rank 3, the center gate): a lower bound on windowed coset minima at S-unit
  conductors; such a bound would advance the CARRY-DEEP residual, the kernel
  pointwise gap, and the deep funnel only through a transfer that
  [[theory/g2_divergence/L567_deep_funnel_identification/_index|L567]] (refuted
  as stated, re-scoped in place) makes conditional on an unproved
  inventory/transport theorem; no one-object identity is on record.
- [ ]
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/zeta_splice/_index|zeta_splice]]
  (rank 4, the G2'-Z lane): composing the continued-fraction lock's per-face
  verdicts into a closure over the proved balanced-word kill; the composition
  still owes independent verification of its pieces, the rotation-constant
  bound, and the open full-family leg.
- [ ]
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/steady_drift_lift_forcing/_index|steady_drift_lift_forcing]]
  (the steady-drift door): closing its bar P5 -- no positive integer
  realizes an infinite unit-gap depth-{2,3} germ -- would exclude exactly
  the unit-gap depth-{2,3} `(2+ε_j, 1)` sub-family of the horn's
  bounded-run corner words at `V = 3` (one named sub-shape of H2, not the
  horn itself), and its rung (ii) would establish that exclusion only on
  a named germ class, inside the sub-family, that strictly contains the
  steering counterfamily's germs.
- [ ] Dormant:
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_div_carry/_index|unexplored_leads_div_carry]],
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_shallow_hover/_index|unexplored_leads_shallow_hover]].

L581 remains author-recorded at tier 0; the anchor-clearance reduction L577
is author-recorded at tier 0 too, the independent grade of its review being
void.

**Next:**

1. The live DIV-side obligation is the unsplit {Div∧H2}=∅, equivalently
   PF-H2-minus (item 2): L683 (tier 0, kernel-checked) with L325(e)
   (tier 1) gives that every divergent orbit is never cofinally tame, so
   the cofinally-tame DIV face {Div∧CT∧H2}=∅ is closed and the floor is
   held. The H2 cap SC_HIRC(V, W+1) is therefore no longer an obligation of
   this face -- clause (ii) stays
   [[theory/g2_divergence/div/L581_supercritical_count_escape/_index|L581]]'s
   theorem, and the fences and record stay on the
   [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|door]]
   -- and the KS-mass results (L565, a conditional cashing lemma at tier 0)
   keep whatever independent value they have but are not progress toward
   this face. The composition itself still owes its claim card (item 2).
2. State the
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post-floor residual]]
   as a claim card -- L683 and L325(e)
   force (F) and NT on divergent orbits, leaving PF-H2-minus open and
   equivalent to L528 -- and pose the synchronized-collision
   census against it in the CARRY regime; the kill(FD) cell rides the same
   floor through L393(a) and inherits L393(a)'s verification standing.
3. Work the named obligations inside L566's hypotheses -- the three
   bounded-branch (SAT) doors first, then the DEEP windowed-minimum
   obligation; closing them supplies the template's SAT hypothesis and part
   of its DEEP hypothesis, and no theorem on record makes them exhaust
   either branch.
4. Any increment on the coset-minimum center gate -- the hardest and
   highest-leverage single step on the front, measured against the
   non-finitary fence on
   [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|the
   windowed_minimum_bound door]].
5. Complete the zeta splice's closure: independently verify its spliced
   pieces, bound the rotation constant, and close the open full-family leg.

## Research

Approaches and exploratory work concerning L528 are collected in
[[research/spine_potential/g2_prime_top_density_kill_l528/_index|its research collection]].
