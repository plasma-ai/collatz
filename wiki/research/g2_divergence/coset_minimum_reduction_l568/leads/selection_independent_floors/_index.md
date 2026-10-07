---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/selection_independent_floors
desc: |
  Two selection-independent floors beside the budget-reach lemma of
  anchor_transport_inventory: the per-slab supply cap (at most
  2|Lambda| offsets per lift-bit slab s >= 2 carry any anchor, for
  every selection functional; exactly 28/1705 per slab 9..60 at
  (19,12)) and the covering cardinality/height floors (>= P/W anchors;
  bounded-exponent families exponentially tall).  They close
  bounded and scale-matched selection; the surviving shape is
  full-density described selection.  Lead language throughout.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T17:30:00Z
updated: 2026-10-07T20:47:51Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/selection_independent_floors

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/selection_independent_floors/evidence/_index|evidence/]]: One exact driver plus a separate verifier for the two floors: the
full (19,12) slab census (1705 offsets by 36 labels, slabs 0..60,
slab 0 = 176, every slab 9..60 exactly 28/1705, first omitted
replica at 1689 bits, cap 2|Lambda| = 72) and the exact rational
cardinality floors at (46,29) and (84,53) with the two-exponent
sqrt scales.

***

**Status: open.**  On 2026-10-07 Floor 1 was restricted to slabs
`s >= 2`: its own census exceeds the per-label bound at slabs 0 and 1,
and the evidence checks the cap only from slab 2 on.  Two floors on the
selection layer of
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s
conditional-inventory clause, filed beside the budget-reach lemma of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_transport_inventory/_index|anchor_transport_inventory]]
(item 5, the canonical copy of the lift-budget pincer): the budget-reach
lemma bounds what a LIFT-BUDGETED inventory reaches; the floors here
bound what ANY selection functional -- lift-reading or not -- must
carry.  Read with the budget-reach pincer of
[[research/g2_divergence/coset_minimum_reduction_l568/routes/full_class_inventory_no_go/_index|full_class_inventory_no_go]],
they upgrade its no-go seam to selection-independence.

**Floor 1 (scale-slice supply).**  At rung `k`, coset `j`, for every
lift-bit slab `s = bit_length(|lambda|) >= 2`: each licensed label `w`
contributes at most 2 offsets to slab `s` (the service exponents whose
lift lands in a dyadic scale form at most two runs, by the closed-form
lift of the three-field coordinate), so at most `2|Lambda_{k,j}|`
offsets per slab carry ANY anchor -- for every selection functional,
because the bound is on supply, not on what the functional reads.
Measured exactly at `(19,12)` (36 labels of the plus hover coset, all
1705 offsets): slab 0 contains 176 offsets (the `B = 0` collar of the
budget-reach lemma, same figure; up to 16 per label, so the per-label
bound fails there) and slab 1 contains 41 (up to 4 per label); every
slab `s = 2..60` meets the cap, every slab `s = 9..60` contains
exactly 28 of 1705 (1.64%, against the cap `2|Lambda| = 72`), and the
first omitted replica has smallest bit length 1689, so no replica enters
the probed range.  Reading: the recorded lattice's per-slab supply is
`|Lambda|`-linear while the offsets are period-many -- a scale-matched
non-lift functional (one that licenses by lift scale without reading
exact lifts) is slab-starved exactly as the budgeted one is
collar-confined.

**Floor 2 (counting pincer).**  Let `Lambda` be any finite label set and
a licensed anchor a pair `(w, t)` landing at offset `ell(w) + t
(mod P)`.  If the licensed landing set meets every cyclic window of
length `W` in `Z/P`, then it contains at least `P/W` anchors; if
moreover the licensed exponents satisfy `t <= T`, then
`(T+1)|Lambda| >= P/W`, i.e. `T >= P/(W|Lambda|) - 1`, so the family
contains anchor integers of height `>= 2^{P/(W|Lambda|)-1}`.  No lift,
budget, or height is read in the hypothesis.  Exact floors at the
recorded rungs (`W = rho_k`, all-coset label counts -- an over-count,
hence a weaker, still valid floor): `T >= 3,303,690` bits at `(46,29)`
and `T >= 20,173,760,239,158,637` bits at `(84,53)`.  For a
two-free-exponent family (`2^t 3^beta`, both unbounded) the floor is
box-area, minimized at heights of order `sqrt(P log2 3 / W)` bits --
the scale `sqrt(P log2 3 / (2W))` the evidence computes is 21,343.7
bits at `(46,29)` and `2.60358e9` bits at `(84,53)`:
relaxing the label grammar gains exactly a square root and no more, and
the coarse information-wall form `log2 H >~ sqrt(1.52 P)` is
conservative since `log2 3 = 1.5849... > 1.52`.

**What the floors force.**  The budget was never the binding constraint:
cardinality alone closes every covering-shaped selection functional with
bounded description-by-enumeration -- at `(46,29)` any covering family
carries `>= 5.7e8` anchors, the coset-enumeration scale up to the factor
`W`.  The one shape left open is full-density DESCRIBED selection:
period-many licensed anchors under an `O(1)` description, which is
exactly the congruence cover of
[[research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|nonlift_congruence_cover]]
-- that route pays these floors rather than evading them.

**Lens.**  Both floors are `+1`-blind by construction, declared: they
bound anchor supply and cardinality, never orbit events, and consume no
sign.  Nothing here is a kill instrument; the floors serve the
selection-layer bookkeeping of the conditional clause.

**What would sharpen this.**  The slab census at a second rung (the
`(27,17)` label set is small enough for the same exhaustive sweep); the
per-coset (non-over-counted) `|Lambda|` floors; and the composed
statement "every inventory meeting C1 at rung k carries anchors of
height `>= f(k)`" as a stated hypothesis-side lemma for the door.

**What is not claimed.**  No orbit-demand statement and no inventory
theorem; no refutation of L568's clause (the floors are lower bounds on
what covering selection must carry, not impossibility statements); no
statement about targeted (non-covering) selection; no divergence or
cycle statement; no Collatz implication.
