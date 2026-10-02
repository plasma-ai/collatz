---
name: g2_divergence/div/L341_spray_window_census
desc: |
  L341 (the (S)-spray window-census theorems): first-return
  excursion windows below B_j are pinned (2^{E+1} > 3^g), word-rigid
  (same word => exits congruent mod 2^E, per-word count
  <= 2^max(j-E,0) + 1), and censused (Theorem T3); cheap windows
  have E confined to three values; the mid band closes at the
  summable cap shape (T3a); dip dichotomy (Lemma F) and assembly
  (R3, reading carried by the corset-pivot claims) complete the
  census. Adopted row of record; census core re-verified in-tree.
  Map: T.
tags: []
sources: []
id: L341
statement: |
  Setting as in L329/L330: T(x) = (3x+1)/2 for odd x, x/2 for even
  x; odd points in Syracuse form with step x -> (3x+1)/2^v,
  v = v_2(3x+1); B_j = [2^j, 2^{j+1}). A DOWN-WINDOW at level j is
  a maximal excursion below B_j: an odd x in B_j whose Syracuse
  step lands below 2^j, followed to its first return to B_j; its
  GAP g is the number of Syracuse steps exit -> re-entry, its
  valuation sum E = v_1 + ... + v_g, its WORD the valuation tuple
  (v_1, ..., v_g). For a positive T-orbit with pairwise distinct
  values, N_j(g,E) counts its lifetime down-windows at level j with
  gap g and sum E; distinct windows have distinct exit points, so
  N_j(g,E) is capped by the orbit-free census W_j(g,E) over all
  exits x in B_j. CENSUS CORE: (i) PIN (the "17(f) pin") -- every
  returned down-window satisfies 2^{E+1} > 3^g. (ii) WORD RIGIDITY
  (Lemma T congruence) -- exits realizing the same word are
  congruent mod 2^E; per word, the number of exits in B_j is
  <= 2^max(j-E,0) + 1. (iii) THEOREM T3 (window census) -- for all
  j, g, E: N_j(g,E) <= W_j(g,E) <= C(E-1,g-1) (2^max(j-E,0) + 1)
  (compositions of E into g positive parts times the per-word cap).
  (iv) E-CONFINEMENT -- a CHEAP window (excess D = E - g log2 3
  < 2) has E in exactly {floor(g log2 3), floor(g log2 3) + 1,
  floor(g log2 3) + 2}, by the pin from below and cheapness from
  above. ANALYTIC CLAUSES (recorded at source standing, not
  re-derived in-tree): (v) certified Chernoff decay
  N_j(g, cheap) <= 2^(2.768 + j - 0.07839 g) + 2^(4.768 + 1.50658 g)
  for g >= 8, including the certified entropy-drift constant
  log2 3 - 1.50658 >= 0.07838 bits per gap-step; (vi) COROLLARY
  T3a -- the mid band of cheap down-return gaps
  [G_eps(j) ~ 12.76(2+eps) log2 j + O(1), Theta_eps(j) -> j/1.50658]
  closes at the summable cap shape (per level <= 2^j/j^(2+eps),
  floor-weighted lifetime sum <= zeta(1+eps) - 1; verbatim for
  up-exit windows); (vii) LEMMA F (dip dichotomy) -- every
  down-window dips below 2^m (count <= 2^(m-1) per level,
  floor-summable at m = j - ceil((3+eps) log2 j)) or is
  corridor-confined; (viii) THEOREM R3 (assembly) -- all closed
  channels carry floor-weighted sum < 4.31 (eps = 1); a DIV-face
  realization with finite hover mass must ride up-exits, cheap
  down-bounces with gap < G_eps(j) = O(log j), or corridor
  excursions (gap > Theta_eps(j), excess < 2, top O(log j) levels)
  -- a reading carried by the in-tree corset-pivot claims L533 and
  L534 at their tier-0 standing; the reading's finite-hover-mass
  antecedent is unconditionally satisfied, the hover channel of
  every distinct-values orbit carrying mass at most 787/98 < 9 by
  L343(a)-(b). Errata riders of record: capacity crossing ~0.6642 j
  (entropy 1.50563); the corridor band is "not closable by
  counting" at measured + arithmetic strength, not proved strength.
  [map: T; odd points in Syracuse form; blocks and runs per L329's
  setting]
status: proved
tier: 0
depends_on:
  - L329
  - L343
  - L533
  - L534
created: 2026-07-24T11:55:00Z
updated: 2026-07-26T08:12:12Z
---

# g2_divergence/div/L341_spray_window_census

[[g2_divergence/div/_index|..]]

[[g2_divergence/div/L341_spray_window_census/evidence/_index|evidence/]]:
Machine evidence for L341's census core: exhaustive orbit-free per-block
down-window census at j = 10, 12 (--full adds j = 14), exact integers -- the
pin, word rigidity and the per-word cap, the Theorem T3 bound, cheap-E
confinement, and the no-skip return, checked on every returned window.

***

**Significance.** This is the counting backbone of the spray program: it prices
the excursion windows that the run reformulation of
[[g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]] leaves as the
surviving obstruction. The block-and-run vocabulary every clause is stated in is
[[g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]]'s in-block
rigidity setting, consumed as definitions. The census core (i)-(iv) is what the
live door
[[g2_divergence/div/L325_divclose_equivalence_package/doors/spray_chain_pinning/_index|spray_chain_pinning]]
consumes as its return-gap pin and per-word rigidity, and Corollary T3a is the
mid-band closure that the source program's later verification estate (its
L382/L383/L390 rows, recorded in that door's frontier paragraph) built on. The
claim is filed so those consumers cite a claim of this corpus rather than an
unfiled registry id.

**Proof shape (census core).** (i) A down-window's product form is
x_return = (3^g x_exit + carry)/2^E with x_return >= 2^j and
x_exit < 2^{j+1} (exit's Syracuse image is below 2^j, so
x_exit's own value is in B_j but its image starts the excursion);
return to B_j from below forces 3^g/2^E to exceed 1/2 up to the
carry, giving 2^{E+1} > 3^g exactly as in the source derivation.
(ii) The valuation word of g Syracuse steps is determined by the
starting point mod 2^E (each v_i reads finitely many dyadic digits),
so equal words force congruence mod 2^E; an arithmetic progression
of modulus 2^E meets B_j (length 2^j) in at most 2^{j-E} + 1 points
(one point when E >= j). (iii) is (ii) summed over the C(E-1,g-1)
compositions of E into g positive parts. (iv) The pin gives
E > g log2 3 - 1, i.e. E >= floor(g log2 3); cheapness D < 2 gives
E < g log2 3 + 2, i.e. E <= floor(g log2 3) + 2. The evidence leg
re-checks all four clauses exhaustively at small j; the analytic
clauses (v)-(viii) are adopted at their source standing (below).

**Statement notes (fidelity).** The source row of record is the
window-census row of the source program's spray pod (its registry
id L341, alias night2_P06_window_census). Its census definitions
are reproduced here exactly as its own exhaustive census program
computed them (down-exit from B_j, first return, orbit-free cap
via distinct exits). Its errata riders (capacity crossing
~0.6642 j, corridor counting-closure downgrade) are folded into
the statement rather than appended, per this corpus's
timeless-prose law. The divergence-forcing reading of (viii) rests on
[[g2_divergence/div/L533_corset_pivot_partial_floor/_index|L533]] and
[[g2_divergence/div/L534_corset_pivot_enemy_form/_index|L534]], claims of
this corpus at tier 0; its finite-hover-mass antecedent is unconditionally
satisfied on distinct-values orbits by
[[g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a)-(b). What the
tree cannot warrant is unchanged: L533/L534 stand at tier 0 (provisional
standing propagates), and this claim's own analytic clauses (v)-(vii) remain
at source-recorded standing.

**How to verify.** `evidence/main.py` runs the exhaustive
orbit-free census at j = 10 and 12 (`--full` adds j = 14): for
every odd x in B_j with a downward Syracuse step it follows the
excursion to first return and checks, with exact integer
arithmetic, the pin (i) on every returned window, word rigidity
and the per-word cap (ii), the T3 bound (iii) per (g,E) cell, and
cheap-E confinement (iv). Exit 0 = all checks pass; runtime
seconds (quick) / under a minute (full).

**Area frame.** [[g2_divergence/_index|The g2_divergence chapter frames
L341 as the counting backbone of its spray frontier: the down-window
census whose pin and word rigidity the chain-pinning attack consumes]].

**Standing.** Census core (i)-(iv) proved by the elementary
argument sketched above and re-verified exhaustively in-tree at
small j; analytic clauses (v)-(viii) adopted from the source row
of record, which carries two independent fresh-context adversarial
verifications THERE -- standing this tree records but cannot
warrant. Recorded by the filing author (tier 0); the reading of
(viii) is expressed through the in-tree claims L533/L534 and
carries no warrant beyond their tier-0 standing and this claim's
own source-recorded clauses (v)-(vii).

## Roadmap

- [ ] Tier 0 only: the source's two adversarial verifications are
  recorded but cannot be warranted by this tree -- an in-tree
  independent verification is open.
- [ ] Clauses (v)-(viii) are not re-derived in-tree; an independent
  in-tree audit of the analytic clauses is open.
- [x] The corset-pivot inputs of (viii) stand in-tree as L533/L534
  (tier 0), and the finite-hover-mass antecedent is discharged by
  L343(a)-(b); what remains open above is standing, not location.

**Next:**
1. Charge the in-tree independent verification: the census core is consumed by
   L325's
   [[g2_divergence/div/L325_divclose_equivalence_package/doors/spray_chain_pinning/_index|spray_chain_pinning]]
   door, so the claim is load-bearing and the tier floor applies.
2. Re-derive the analytic clauses in-tree, starting with Corollary
   T3a -- the mid-band closure the spray frontier builds on.
