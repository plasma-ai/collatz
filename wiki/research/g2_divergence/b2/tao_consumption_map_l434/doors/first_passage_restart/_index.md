---
name: research/g2_divergence/b2/tao_consumption_map_l434/doors/first_passage_restart
desc: |
  Open door [GAP-FP]: the first-passage/restart implication -- the
  one row of the consumption map with no class-level proof. Prove
  that the law of (first-passage value, next itinerary letters) at
  the stopping time tau matches rotated F x geometric words with
  error summable over the epoch sequence; consumes Ax5 at m' >= 1
  plus Ax2 drift above the floor.
tags: []
sources: []
status: open
created: 2026-07-23T22:45:00Z
updated: 2026-10-07T22:31:29Z
---

# research/g2_divergence/b2/tao_consumption_map_l434/doors/first_passage_restart

[[research/g2_divergence/b2/tao_consumption_map_l434/doors/_index|..]]

***

**The gap ([GAP-FP]), stated exactly.** Prove at class level: for an
A+ member, a scale y, and the population {x : y <= s(x) <= y^2}
filtered by Ax5-boxes, the law of the pair (first-passage value below
y^(1/2) of the orbit of x, its next k' itinerary letters), at the
stopping time tau(x) := min{t : s(T^t x) < y^(1/2)}, matches
(rotated F_(m') x geometric words) within an error summable over the
epoch sequence y -> y^(1/2) -> y^(1/4) -> ... -> B.

**What breaks relative to T1.** tau is a STOPPING TIME, so the
fixed-depth cylinder partition behind T1's Step 1 no longer matches
level sets of tau; Tao's mechanism handles this with its
first-passage analysis. The class version consumes Ax5 at m' >= 1 --
joint starting boxes: the sub-population selected by a residue class
must retain 2^(-k)-cylinder frequencies, which is literally Ax5 --
plus Ax2 drift with the C1-slop absorbed above a floor
B >= B_0(C1).

**Why it is the whole distance.** With [GAP-FP] proved and
[IMPORT-CS] adopted for the class variables (see the
character_sum_import door), the epoch iteration of Tao's argument
would run at class level and TaoCC would follow from Ax1-Ax5; the
claim page proves every other row of the map. Conversely, nothing on the claim page attempts this
implication: the fallback deliverable -- the map plus the compliance
verdicts -- is complete without it.

**Order of attack.** Any future attempt on this door should FIRST
check [IMPORT-CS]'s quantifiers against the scales it needs: the
source quantifiers are pinned at Proposition 1.17 of the held
arXiv:1909.03562v7 (see the character_sum_import door), while their
adoption for the class variables -- the identification of F_m^1(G)
with the source law and the beta transfer -- stays open. The
first-passage analysis consumes the character-sum decay at specific
frequency scales, and an attack that discovers mid-proof that the
import's quantifiers do not cover those scales has wasted its effort.
