---
name: theory/g2_divergence/div/L341_spray_window_census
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
  N_j(g, cheap) <= 2^(2.768 + j - 0.07838 g) + 2^(4.768 + 1.50658 g)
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
updated: 2026-10-07T21:09:41Z
---

# theory/g2_divergence/div/L341_spray_window_census

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L341_spray_window_census/evidence/_index|evidence/]]: Machine evidence for L341's census core: exhaustive orbit-free
per-block down-window census at j = 10, 12 (--full adds j = 14),
exact integers -- the pin, word rigidity and the per-word cap, the
Theorem T3 bound, cheap-E confinement, and the no-skip return,
checked on every returned window.

***

**Significance.** This is the counting backbone of the spray program: it prices
the excursion windows that the run reformulation of
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]] leaves as the
surviving obstruction. The block-and-run vocabulary every clause is stated in is
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]]'s in-block
rigidity setting, consumed as definitions. The census core (i)-(iv) is what the
live door
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
consumes as its return-gap pin and per-word rigidity. Corollary T3a is the
mid-band closure the chain-suffix visit cap
[[theory/g2_divergence/L539_chain_suffix_visit_cap/_index|L539]] consumes,
while the corridor middle-band wedge kill
[[theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/_index|L537]]
and the far-band window cap
[[theory/g2_divergence/div/L538_far_band_window_cap/_index|L538]] take their
blocks, windows and lifetime counts from this card (all three recorded in that
door's frontier paragraph). The claim is filed so those consumers cite a claim
of this corpus.

**Proof shape (census core).** (i) A down-window's product form is
x_return = (3^g x_exit + carry)/2^E with the carry positive: it is
the affine accumulator sum_{i<g} 3^{g-1-i} 2^{v_1+...+v_i}, so
x_return 2^E = 3^g x_exit + carry exactly.  The pin rides the pair
x_exit >= 2^j and x_return < 2^{j+1}.  The second half is a no-skip
lemma: from any odd u < 2^j the next odd point is at most
(3u+1)/2 < 2^{j+1}, so the first point at or above 2^j lies in B_j.
Then 2^{j+1} > x_return > 3^g x_exit/2^E >= 3^g 2^j/2^E, i.e.
2^{E+1} > 3^g, strict because the carry is positive.  The
complementary pair -- x_return >= 2^j read against
x_exit < 2^{j+1} -- yields instead the lower estimate
3^g > 2^{E-1} - carry/x_exit: a true fact about returned windows,
but not this pin, and not the derivation of it.
(ii) The exact valuation word (v_1,...,v_g) pins its exit to a
single residue class mod 2^{E+1}: v_2(3x+1) = v_1 holds exactly on
one class mod 2^{v_1+1}, and each further exact letter refines the
class by 2^{v_i}.  Equal words therefore force congruence mod
2^{E+1}, hence a fortiori mod 2^E as the clause states -- the
implication runs from the pinned class to the congruence, not from
"determined by the starting point mod 2^E".  An arithmetic
progression of modulus 2^E meets B_j (length 2^j) in at most
2^{j-E} + 1 points (one point when E >= j), so the clause's cap
holds with at least a factor of two of slack, the true class
modulus being 2^{E+1}. (iii) is (ii) summed over the C(E-1,g-1)
compositions of E into g positive parts. (iv) The pin gives
E > g log2 3 - 1, i.e. E >= floor(g log2 3); cheapness D < 2 gives
E < g log2 3 + 2, i.e. E <= floor(g log2 3) + 2. The evidence leg
re-checks all four clauses exhaustively at small j; the analytic
clauses (v)-(viii) are adopted at their source standing (below).

**Statement notes (fidelity).** The source row of record is the
window-census row of the earlier record's spray family. Its census
definitions are reproduced here exactly as its own exhaustive census
program computed them (down-exit from B_j, first return, orbit-free cap
via distinct exits). Its errata riders (capacity crossing
~0.6642 j, corridor counting-closure downgrade) are folded into
the statement rather than appended, per this corpus's
timeless-prose law. The divergence-forcing reading of (viii) rests on
[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/_index|L533]] and
[[theory/g2_divergence/div/L534_corset_pivot_enemy_form/_index|L534]], claims of
this corpus author-recorded at tier 0; its finite-hover-mass antecedent is
unconditionally satisfied on distinct-values orbits by
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a)-(b), also
author-recorded at tier 0. The statement's gloss "at their tier-0 standing"
on L533 and L534 records the standing as of 2026-07-26; both read tier 1 from
2026-07-28 through 2026-09-17, read tier 0 again in the live ledger (lowered,
with L343, for want of a retained report and distinct grade), and are
consumed at the standing on their own cards. What the tree cannot warrant
has narrowed to this claim's own analytic clauses (v)-(vii), which remain
at their recorded standing.

**How to verify.** `evidence/main.py` runs the exhaustive
orbit-free census at j = 10 and 12 (`--full` adds j = 14): for
every odd x in B_j with a downward Syracuse step it follows the
excursion to first return and checks, with exact integer
arithmetic, the pin (i) on every returned window, word rigidity
and the per-word cap (ii), the T3 bound (iii) per (g,E) cell, and
cheap-E confinement (iv). Exit 0 = all checks pass; runtime
seconds (quick) / under a minute (full).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L341 as the counting backbone of its spray frontier: the down-window
census whose pin and word rigidity the chain-pinning attack consumes]].

**Standing.** Census core (i)-(iv) proved by the elementary
argument sketched above and re-verified exhaustively in-tree at
small j; analytic clauses (v)-(viii) adopted from the source row
of record, which carries two independent fresh-context adversarial
verifications THERE -- standing this tree records but cannot
warrant. Recorded by the filing author (tier 0); the reading of
(viii) is expressed through the in-tree claims L533/L534 and
carries no warrant beyond their in-tree standing and this claim's
own source-recorded clauses (v)-(vii). On 2026-10-07 the
statement's clause (v) first-term decay coefficient was corrected
from 0.07839 to 0.07838, a weakening: 0.07839 exceeds the certified
drift log2 3 - 1.50658 in [0.07838, 0.07839) that the clause itself
names (the constants leg L8 of
[evidence/verify/main.py](evidence/verify/main.py)).

**Independent grading record (report pass; promotion blocked).**
The commissioning manager graded the contract-complete report of
the isolated fresh-context verifier against
the whole displayed row frozen on 2026-07-27.  The census core came
through a structurally disjoint recount: a backward 3-adic preimage
census reproduced the forward census exactly on j in [8, 14] over
2,261 windows, matching the recorded counts 103, 251 and 1,088 at
j = 10, 12, 14.  The report verdict is **refutation-failed** -- no
displayed sentence was falsified -- and the commissioner grades the
report **pass**.  The adopted independent harness is preserved at
[[theory/g2_divergence/div/L341_spray_window_census/evidence/verify/_index|evidence/verify]].
The row nevertheless stays at tier 0, on three independent grounds.
First, at the pin the page's derivation of clause (i) cited the
bounding pair that yields the opposite estimate and then asserted
the pin's inequality -- an earliest proof gap -- and a second
inverted justification stood behind clause (ii), whose statement is
true and strictly slack (same-word exits are congruent mod 2^{E+1}).
Both displayed derivations are repaired on this page rather than
carried, each repair being exactly the verifier-certified argument;
the page as repaired has not itself been through a fresh whole-row
pass.  Second, clauses (v)--(viii) carry the earlier record's
standing and are not re-derived in-tree, so no in-tree pass can
warrant them; the verifier audited them at that standing and flagged
that clause (v)'s first-term coefficient 0.07839 exceeds the
certified drift bracket [0.07838, 0.07839), which the row's own
`>= 0.07838` assertion survives.  Third, clause (viii)'s reading
consumes L533/L534, promoted ahead of this record in the same
filing but tier 0 when this verdict filed, and tier 0 again in the
live ledger.  The first two grounds outlive any dependency motion: a
fresh pass over the repaired census core, and either re-deriving
(v)--(viii) in-tree or splitting them off, are what a promotion of
this row needs.

## Roadmap

- [x] The in-tree independent fresh-context verification ran on the
  whole row and the row survived it; the grading record above holds
  the disposition.
- [ ] Tier 0 still: the census-core derivations of clauses (i) and
  (ii) were repaired on this page at the grade (the inverted
  originals are not carried), so the page as displayed awaits a
  fresh whole-row pass, and clauses (v)-(viii) remain recorded at
  source standing rather than re-derived in-tree.  Both are
  prerequisites for a promotion.
- [x] The corset-pivot inputs of (viii) stand in-tree as L533/L534,
  and the finite-hover-mass antecedent is discharged by L343(a)-(b);
  all three read tier 0 in the live ledger (author-recorded; L533
  and L534 read tier 1 from 2026-07-28 through 2026-09-17), so the
  reading of (viii) carries their tier-0 standing, and what remains
  open above is this page's own argument, not location.

**Next:**
1. Charge the fresh whole-row pass the grading record requires: the census
   core is consumed by L325's
   [[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
   door, so the claim is load-bearing and the tier floor applies.
2. Re-derive the analytic clauses in-tree, starting with Corollary
   T3a -- the mid-band closure the spray frontier builds on.
