---
name: spine_potential/L528_g2_prime_top_density_kill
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
updated: 2026-07-29T12:52:39Z
---

# spine_potential/L528_g2_prime_top_density_kill

[[spine_potential/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/doors/_index|doors/]]: The
top-density front's ranked ways in, per the DIV/CARRY working decomposition: the
KS-mass closing composite (kill(S)'s single object, with the floor factorization
behind it), the CARRY four-gap reduction on its carrier, the coset-minimum
center gate (one increment pays three programs), and the generating-function
splice's priced closure.

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|routes/]]: Routes of L528: the face-freeze anchor form -- the H2 face freeze
written on the anchor stream, where global cofinal tameness
localizes losslessly to a slope condition and H2 to cofinal
clearance resets, with the two-layer CARRY fence (ledger inert,
finite-precision mantissa inert) and two posed sub-problems.

***

**Significance.** The G2' front of the campaign: the top-density shape of
divergence, in which some fixed depth bound is met by pd checkpoints
beyond every index. Together with the tower kill
([[spine_potential/L527_g1_tower_kill/_index|L527]]) it exhausts
divergence ([[spine_potential/L529_no_divergent_orbit/_index|L529]]),
since the horns partition classically (H1 is literally not-H2,
kernel-proved as `Collatz.L527.h1_iff_not_h2`); that is how it enters the
[[spine_potential/L315_reaching_one_iff_kills/_index|L315]]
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
[[g2_divergence/_index|g2_divergence area chapter]] -- the divergence
corpus this shell names as its target.

**Area frame.** [[spine_potential/_index|The spine_potential chapter
frames this claim as the decomposition's top-density front (G2'): a
kill shell open by design, whose mathematics lives in the divergence
corpus it names]].

## Roadmap

- [x] Statement shell kernel-held: `Collatz.L528.statement` passes the
  axiom audit; the horn shape is deliberately qualitative (the density
  pinch is ammunition for a killer, not part of the target); no tier
  rides a statement shell.
- [x] Walled:
  [[spine_potential/L528_g2_prime_top_density_kill/doors/twisted_continuant_invariant/_index|twisted_continuant_invariant]].
- [ ]
  [[spine_potential/L528_g2_prime_top_density_kill/doors/div_ks_mass/_index|div_ks_mass]]
  (rank 1, DIV face): the KS-mass closing composite, kill(S)'s single remaining
  object.
- [ ]
  [[spine_potential/L528_g2_prime_top_density_kill/doors/carry_four_gaps/_index|carry_four_gaps]]
  (rank 2, CARRY face): kill(CARRY) reduced to four named gaps on the
  depth-split carrier.
- [ ]
  [[spine_potential/L528_g2_prime_top_density_kill/doors/coset_minimum_gate/_index|coset_minimum_gate]]
  (rank 3, the center gate): one repulsion increment pays three programs at
  once.
- [ ]
  [[spine_potential/L528_g2_prime_top_density_kill/doors/zeta_splice/_index|zeta_splice]]
  (rank 4, the G2'-Z lane): the priced composed closure over the proved
  balanced-word kill.
- [ ] Dormant backlogs:
  [[spine_potential/L528_g2_prime_top_density_kill/doors/unexplored_leads_div_carry/_index|unexplored_leads_div_carry]],
  [[spine_potential/L528_g2_prime_top_density_kill/doors/unexplored_leads_shallow_hover/_index|unexplored_leads_shallow_hover]].

**Next:**

1. Land the KS-mass composite -- closing the DIV face on all divergent
   orbits, with the same purchase paying the kill(FD) cell through the
   exact factorization.
2. Work the CARRY face's four gaps, the three bounded-branch gaps
   first.
3. Any increment on the coset-minimum center gate -- the hardest and
   highest-leverage single purchase on the front.
4. Pay down the zeta splice's priced closure: the verification debt,
   the rotation-constant budget, the open full-family leg.
