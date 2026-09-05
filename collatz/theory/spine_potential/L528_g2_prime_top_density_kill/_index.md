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
  divergent orbit is there a depth bound V such that beyond every
  index K some pd time k >= K has v2(T^k(n)+1) <= V. [map: T]
status: open
lean: Collatz.L528.statement
depends_on: [L527, L529]
created: 2026-07-23T20:35:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L528_g2_prime_top_density_kill

[[theory/spine_potential/_index|..]]

***

**Significance.** The G2' front of the campaign: the top-density shape of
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
subsequence shape. The `O(log N / N)` density pinch on bounded-depth pd
times is a proved consequence that a G2' killer consumes as ammunition;
it is deliberately NOT part of the target shape, so that a kill of this
claim kills exactly the horn and not an artifact of the pinch's
constants.

**Standing.** Open. The Lean statement shell is the declaration named in
the `lean:` field; it passes the axiom audit, and no tier rides a
statement shell. The mathematics of this front lives in the
[[theory/g2_divergence/_index|g2_divergence area chapter]] -- the divergence
corpus this shell names as its target.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the decomposition's top-density front (G2'): a
kill shell open by design, whose mathematics lives in the divergence
corpus it names]].

## Roadmap

- [x] Statement shell kernel-held: `Collatz.L528.statement` passes the
  axiom audit; the horn shape is deliberately qualitative (the density
  pinch is ammunition for a killer, not part of the target); no tier
  rides a statement shell.
- [x] Tape-form face adopted:
  [[theory/spine_potential/L686_tape_form_g2p_horn/_index|L686]] (tier 0, read
  live) states this horn's kernel-held tape-form equivalent
  (`Collatz.L601.l528_iff_l528TapeForm`) — an alternate statement face
  a killer may land through, maintained event-driven by this front as
  the owning terrain; the statement module and its fidelity audit are
  the root's. A future kill through the tape face must spend the +1 at
  L601's carry recurrence; the equivalence alone licenses nothing
  (L686's own roadmap note).
- [x] Walled:
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/twisted_continuant_invariant/_index|twisted_continuant_invariant]];
  dead with certificates:
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/forced_window_reduction/_index|forced_window_reduction]]
  (both pointwise deciders of the windowed coset-minimum reduction refuted —
  scale, anchor coincidence, realizability; reopening condition, three
  clauses on the route card: a non-finitary divergence-only family cut whose
  functional is neither value-comparable nor linear-corridor-triggered).
- [ ] Map of record:
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/div_face_direct_kill/_index|div_face_direct_kill]]
  (rank 0 — the front's live chain: L315 held → the face split HELD at the
  adopted global freeze (clearance contingency named) → the direct DIV-face
  kill {Div∧CT∧H2}=∅, reduced to the H2 cap SC_HIRC by
  [[theory/g2_divergence/div/L581_supercritical_count_escape/_index|L581]]'s
  clause-(ii) theorem → the CARRY face), with the
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/mantissa_center_dictionary/_index|mantissa_center_dictionary]]
  lead carrying its orientation (depth = commitment to the −1 core;
  supercritical centers sign-repelled; the realizability fence). Second
  live map, adopted with the scope repair:
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/board_composition_path/_index|board_composition_path]]
  (FLOOR-priced DIV + the board's CARRY lanes; shares the CARRY face with
  the map of record). The shelf ranking lives on
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|routes/]].
- [ ]
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/div_ks_mass/_index|div_ks_mass]]
  (DIV face): DISCHARGED by another instrument -- the DIV face closes on the
  recorded L683 (tier 2) + L325(e) (tier 1) composition at
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post_floor_residual]],
  whose claim-card mint is the owed act; the KS-mass composite is superseded
  as a purchase, its mathematics recorded on the door.
- [ ]
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/carry_four_gaps/_index|carry_four_gaps]]
  (rank 1, CARRY face): kill(CARRY) reduced to four named gaps on the
  depth-split carrier.
- [ ]
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/coset_minimum_gate/_index|coset_minimum_gate]]
  (rank 3, the center gate): one repulsion increment pays three programs at
  once.
- [ ]
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/zeta_splice/_index|zeta_splice]]
  (rank 4, the G2'-Z lane): the priced composed closure over the proved
  balanced-word kill.
- [ ] Dormant backlogs:
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_div_carry/_index|unexplored_leads_div_carry]],
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_shallow_hover/_index|unexplored_leads_shallow_hover]].

**Next:**

1. The direct DIV-face kill on the map of record, at its reduced form: the
   H2 cap SC_HIRC(V, W+1) — H2's cofinal depth-≤V pd resets bound the
   supercritical mass S along the (W+1)-tame times of an escaping germ
   (clause (ii) is
   [[theory/g2_divergence/div/L581_supercritical_count_escape/_index|L581]]'s
   theorem; the fences and program record live on the
   [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|door]]).
2. Fresh-context adversarial verification of L581 and of the relevant
   anchor-clearance clauses supporting L527.
3. Mint the post-floor residual claim card -- the recorded L683 + L325(e)
   composition closing the DIV face -- and pose the synchronized-collision
   census against it in the CARRY regime; the kill(FD) cell rides the same
   floor through L393(a), licensed when L393(a) grades to tier >= 1.
4. Work the CARRY face's four gaps, the three bounded-branch gaps
   first.
5. Any increment on the coset-minimum center gate -- the hardest and
   highest-leverage single purchase on the front, now priced against the
   non-finitary fence on
   [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|the
   windowed_minimum_bound door]].
6. Pay down the zeta splice's priced closure: the verification debt,
   the rotation-constant budget, the open full-family leg.

## Research

Approaches and exploratory work concerning L528 are collected in
[[research/spine_potential/g2_prime_top_density_kill_l528/_index|its research collection]].
