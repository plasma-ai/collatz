---
name: research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance
desc: |
  Dead route: the premise -- the coset family's anomalous
  small-value supply is exhaustively the planted two-term S-unit
  orbit -- is refuted by the route's own declared kill condition at
  A,K <= 12: 317 of 1126 coset minima below D/(8I) are unplanted
  (unconditional witness m = 35 at D = 18659, 2-3-free), so
  bounding the planted family bounds nothing about the windowed
  coset minimum. The A,K <= 8 survival is small-sample. Brick: the
  probe's exact witnesses; reopening condition on the card.
tags: []
sources: []
status: dead
created: 2026-07-26T07:37:13Z
updated: 2026-10-07T20:47:18Z
---

# research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance

[[research/g2_divergence/coset_minimum_reduction_l419/routes/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance/evidence/_index|evidence/]]: Deterministic bounded D6 probe of the planted-S-unit-avoidance route:
the nine-rung transport ladder and mediant identity rebuilt, both-sign
sweeps run, Euclid remainders factored against the confinement boundary,
A,K <= 12 exhausted. Disclosed A,K <= 8 terrain passes every gate; A,K
<= 12 fails the coset-minimum gate with unconditional witnesses -- the
route's declared kill condition. Route evidence only; exit 0 iff every
gate passes and the obstruction reproduces exactly.

***

**Status: dead.** The route's
own declared kill condition fired, and the evidence leg reproduces it
exactly (its exit 0 requires the obstruction to reproduce; 77 checker
rows): at
A,K <= 12, 317 of 1126 coset minima below D/(8I) are unplanted, with the
unconditional witness m = 35 at D = 18659, 2-3-free — so the premise (the
anomalous small-value supply is EXHAUSTIVELY the planted two-term S-unit
orbit) is false, and bounding the planted family bounds nothing about the
windowed coset minimum: the unplanted supply falls entirely to the
Poisson-bulk leg, which this card itself rates calibration grade. This is a
mechanism kill, not a range kill — the disclosed A,K <= 8 survival is a
small-sample fact (conductors below 6561 with small index; few minima clear
D/(8I) at all). Brick: the probe's exact unconditional witnesses (the
evidence leg reproduces them; theorem-grade). **Reopening condition:** a
supply classification that predicts the unplanted A,K <= 12 minima (an
extension of the planted family covering the witnesses), or a proof that
the planted enrichment persists on a specified infinite conductor family —
either restores a premise the reduction can stand on. Data collected under
a skeptic's brief plus a continued-fraction characterization; the exact
mediant identity and the per-coset index-carrying design rule survive as
instruments below.

**Recorded negative certificate on the reopening condition's first leg
(author-recorded, exact enumeration on the disclosed A,K <= 12 grid).**
The nearest candidate extension -- the signed two-term family
3^v |2^a - 3^b| widened to both signs, 3^v |2^a +- 3^b| -- covers the
unconditional witness m = 35 and 232 of the 317 unplanted minima, but
leaves 85 with no signed two-term representation within the grid.  So the
two-term repair fails the reopening condition's exhaustiveness demand:
a qualifying supply classification needs members outside the signed
family.  The certificate does not test the other two-term S-unit
values |2^a 3^b +- 1| (71 = 2^3 3^2 - 1 lies outside the signed
family), so it does not exclude every two-term family.  The
reopening condition stands unmet; this certificate saves the re-walk.

**The planted supply (author-recorded, exact integers, disclosed
caps).** Over the conductor grid D = |2^A - 3^K|, A, K <= 8 (42
testable conductors): among coset minima below D/(2I) (I the subgroup
index), 87.1 pct are values 3^v |2^a - 3^b| against a 13.9 pct
baseline density (recorded as enrichment x4.6, though 87.1/13.9 is
6.3; the baseline's sample definition is not retained, so neither
figure is corrected here); below D/(8I), 89 of 89; below
D/(32I), 19 of 19. The most repeated minima across conductors (3, 5,
7, 11, 13, 29, 19, 17, 9, 31, 25, 37) are every one a two-term S-unit
value. The mediant identity D_k = |2^{A2} D_1 - 3^{K1} D_2|
(author-verified exact at all nine certified rungs) plants every
earlier-ladder S-unit combination into a determined coset; the worked
rung case is the (27,17) full-period minimum 13 = D_{(8,5)}. After
chain dedup the pooled null survives (author-recomputed, pooled
p = 0.324; per-conductor violators at index >= 3: zero), and the raw
violators are exactly the high-index conductors -- with the index-2
degeneracy structural: at index 2 the nontrivial coset's minimum is
deterministic, so only a per-coset, index-carrying bound is ever
nontrivial (re-deriving the pinned shape from data).

**The convergent reading of the same structure.** Below the Legendre
line, every small windowed event is a multiple of a continued-fraction
convergent of D_k/D_{k-1} whose Euclid remainder is 2-3-smooth; the
author-recorded scan of all eight consecutive conductor pairs finds
smooth remainders ONLY in the trailing ladder-unwind segment of each
Euclid chain (the unwound base errors), never mid-chain. So the
chain-dedup of the pinned statement shape is this structure -- dedup
chains are the smooth multiples of convergents, least chain heads the
convergents -- and the missing repulsion localizes to: **no ACCIDENTAL
early smooth remainder in the Euclid chain of consecutive
conductors**, a per-rung-pair finite certificate (Euclid is O(log D)
steps, indifferent to the factoring wall). The evidence leg proves
that this certificate is vacuous where a kill could fire: every smooth
Euclid remainder r_i <= D' < D induces an offset with 2^t < D, the
transport window, so no smooth remainder ever reaches the fireable band
(2^t >= D, t <= A), and the equivalence with planted window avoidance
holds there with both sides empty.

**The avoidance congruence.** A windowed lower bound is, at the data
level, the conjunction of (A) Poisson-bulk avoidance -- calibration
grade, what the deduped null already certifies on average -- and (B)
planted-value window avoidance: no small 3^v (2^a - 3^b) satisfies
3^v (2^a - 3^b) ≡ ±3^c D_prev^{-1} 2^t (mod |2^A - 3^K|) with t in the
wall-relevant window. (B) is pure conductor arithmetic in 2-3
exponents: lower-bounding its least solution is a three-term S-unit /
linear-forms-in-two-logs problem -- the Baker carve-out of the fence of
[[theory/g2_divergence/L417_carry_four_gap_reduction/_index|L417]] (refuted
as written; the carve-out is used as a premise, not a warrant;
ride-termination stays fenced). A residual 3-cycle-level lower-tail
deficit (pooled p ≈ 0.04, N = 170 cycles) survives full dedup --
weak, on a sample whose definition is not retained (the evidence leg's
parity-correct null on its own samples keeps a weaker deficit), but
the only repulsion-shaped statistical residue on record; a
candidate mechanism is a gap principle: two planted values cannot both
be small unless CF-rung-separated, with the spacing supplied by
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]]'s certified rungs
(tier 0), and cross-rung coincidences gapped by effective S-unit gap
theorems (Tijdeman-class) whose per-prime transfer must be stated
honestly (the joint <2,3> counting lane is L545's, whose aggregate
calculus bounds no pointwise minimum).

**The (B)-clause bridge and its obligations.** The published engine: for the
integers 1 = n_1 < n_2 < ... composed of a fixed set of primes,
Tijdeman's 1974 paper (Compos. Math. 28, 159-162) RECORDS the
effective lower gap n_{i+1} - n_i > n_i/(log n_i)^{C_1} by
attribution to its own reference [3], and its NEW theorem is the
complementary effective upper gap n_{i+1} - n_i < n_i/(log n_i)^{C_2}
-- for this route the lower direction is the useful one, and it
holds as recorded-and-attributed. Both are ARCHIMEDEAN statements
about consecutive positive S-units; they say nothing directly about
a congruence class modulo an S-unit difference. The exact conversion:
a planted value q = 3^v |2^a - 3^b| <= D/2^z gives, with
M = 3^v min(2^a, 3^b), the elementary chain

    0 < |a log2 - b log3| <= q/M <= 2^{-z} D/M,

so (B) produces a Baker-sized two-log form only after a height
anchor controls the loss D/M -- and the congruence does not itself
imply that height comparison: small planted values can come from
exponents far below the conductor scale. The named obligations:

- **PSU-HEIGHT (anchored-window to Archimedean smallness).**
  Uniformly for every chain-head solution of (B), a stated lower
  bound 3^v min(2^a, 3^b) >= D/L with loss L = L(D, I, J) small
  enough that the available two-log lower bound contradicts the
  chain at the target z; all exponent-box cases stated. Without it,
  the lower gap is inapplicable.
- **PSU-CONG (spacing-to-congruence transfer).** Convert two
  chain-distinct solutions of (B) in one anchored window into two
  CONSECUTIVE {2,3}-units, or prove a lower-gap theorem directly for
  the modular three-monomial relation
  D_prev 3^v 2^a - D_prev 3^{v+b} - σ 3^c 2^t = hD: the coefficient
  D_prev and the unknown multiple hD are absent from the classical
  consecutive-S-unit theorem, and the transfer must bound them
  rather than calling the equality a consecutive pair.
- **PSU-CF-SEP (certified pair separation).** For two distinct
  planted hits surviving chain dedup, with exponent difference
  (Δa, Δb), |Δb| >= 2: prove the sharp Legendre-scale inequality
  0 < |Δa log2 - Δb log3| < log2 / (2 |Δb|), which is EQUIVALENT
  to Legendre's hypothesis for Δa/Δb against log2(3) (divide by
  |Δb| log2) -- then Δa/Δb is forced onto the continued-fraction
  ladder. After simultaneous sign orientation, the |Δb| = 1 case is disposed by
  inspection: the strict inequality is log2(3) - 1/2 < Δa <
  log2(3) + 1/2, so the unique integer is Δa = 2, and 2/1 is a
  convergent. Within the certified range the possible rungs are
  checked against L261's ten exact convergents (tier 0), never
  re-derived, and the statement exposes the finite ceiling
  |Δb| <= 15601: beyond 24727/15601, L261 supplies no certified
  rung. Finally, every allowed rung difference is either the same
  trailing Euclid-unwind chain or separated beyond the window. This
  is the "two small planted values imply CF-rung-separated" lemma in
  falsifiable form.
- **PSU-PRIME (per-prime honesty).** Prove the above separately for
  the 2-ledger and 3-ledger windows; the joint <2,3> minimum cannot
  be used -- L419 records that joint cap as trivial at every
  demonstration conductor.

These obligations sit beside, and do not replace, the route's posed
sweeps below.

**Posed sub-problem.** (i) Membership sweep:
which planted values land in the hover cosets at (46,29) and (65,41),
and at which offsets. (ii) Derive the two-log gap principle: no
planted value below D/2^z enters the first-W offsets -- equivalently
the no-early-smooth-remainder law, a Zaremba-flavored statement whose
tail structure the step identity already gives. (iii) Extend the
conductor grid (A, K <= 12) and re-test the residual cycle deficit:
sharpen or kill. Sweep (iii) has run in the evidence leg, and the kill
condition fired there (the status paragraph above).

**Sign-site.** The congruence in (B) IS the digit recurrence's state
equation at offset t at the conductor D = |2^A - 3^K| -- both named
+1 sites.

**Fences.** Offset-windowed, per-prime, index-carrying, chain-deduped
by construction; survives the principality pin (the planted element 1
at rung (19,12) sits period-deep, outside every A-scale window --
window avoidance, not coset avoidance, is claimed); no Fourier
object; Baker only at conductor arithmetic.

**What would kill it.** An unplanted coset element below D/(8I) at
larger conductors (the caps above are disclosed); or a planted value
INSIDE a wall-relevant window at any rung (author-recorded scans
found none through window 2e5, four seeds per rung, rungs through
(149,94)) -- either kills the reduction-to-avoidance and materializes
the counterexample silhouette instead. The first condition HAS fired
at the probed range: the evidence leg records the unplanted minima at
A,K <= 12, leaving A,K <= 8 as the surviving terrain -- a small-sample
fact, as the status paragraph above records.
