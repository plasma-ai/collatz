---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover
desc: |
  The non-lift selection hatch answered on its cover component: a
  congruence covering functional -- license anchors by the residue
  of their service exponent against a certified divisor of the
  period -- covers every offset with CRT-exact window counts, O(1)
  queries, sigma carried, sound at deep witnesses because it never
  reads lift.  Exact full-period record at two rungs; demand layer
  posed special-family-only.  Posed sub-problem: the rung-uniform
  cover theorem.  Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-31T17:30:00Z
updated: 2026-10-07T21:00:05Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover

[[research/g2_divergence/coset_minimum_reduction_l568/routes/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/evidence/_index|evidence/]]: One exact driver plus a separate certificate verifier for the
congruence cover: the (27,17) full-period engine (four cosets of
period 1,001,140, partition at multiplicity one, all 475 Zone-II
heads licensed, quarter-period deletion mutation) and the (19,12)
five-class witness battery with deletion control and split/merged
sigma checks.

***

**Status: open.**  A route on the selection/carriage layer of
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s
conditional-inventory clause: the non-lift selection functional named as
the open hatch by
[[research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_transport_inventory/_index|anchor_transport_inventory]]
(item 5) exists on its cover component, with exact records at two rungs;
what remains open is the demand layer and the ladder-uniform statement.

**The functional.**  Two layers, `F = F_cover ∪ F_demand`; this route
carries the cover.  Per rung `k` choose a certified divisor `m | P_k`
and in-coset labels `w_1, ..., w_r`; assign residues `a_i` in `Z/m`;
license the anchor `(sigma, q, beta, t)` iff its label is some chosen
`w_i` and `t ≡ a_i (mod m)`.  Choosing `a_i = (c_i - d(w_i)) mod m` with
`{c_i}` covering `Z/m` makes the landed offsets cover all of `Z/P_k`:
the offsets of a licensed `w_i`-anchor run over the full class
`c_i mod m`, since `m | P_k`.  Sub-covering designs trade density for
width -- any class set hitting every length-`W` cyclic pattern serves all
`W`-windows at density `|classes|/m`, and the composed count is
CRT-exact (measured: the 3-of-5-class design misses zero 2-windows and
its per-5-window licensed count is exactly 3 at every one of the 1705
starts -- no analytic loss).  Queries are `O(1)` (compare `t mod m`);
design time is `O(sqrt m)` multiplications by BSGS in the
order-`m` quotient, trivial at `m <= 9`, which the recorded
covering-modulus table gives at every recorded rung including `(149,94)`
(the table is not re-run by this entry's evidence; the first probe below
verifies it).  Sigma is an explicit label atom: at split sheets membership
forces it (`-1 notin <2> mod 7153`), at merged sheets (`2^6 = -1 mod
13`) the `q, beta` atoms distinguish the colliding labels.  No lift and
no archimedean-size predicate is ever read -- which is exactly why the
functional is sound at deep witnesses: it licenses them because it
cannot see them.

**The two-rung record.**  At `(19,12)`, the explicit five-class design
`(w,a) = (1,0), (3,4), (9,3), (13,3), (27,3)` partitions all 1705
offsets and licenses all four recorded Zone-II witnesses (`25@261`,
`47@1690`, `73@779`, `75@973`, minimal lifts 21/29/53/22 bits over every
licensed label); deleting target class 4 misses `73@779`.  At `(27,17)`
(`D = 5077565`, `P = ord_D(2) = 1001140`), four labels per coset with
landed classes `0,1,2,3 (mod 4)` partition the full period of each of
the four cosets at multiplicity exactly one; the `v >= 12` census
contains exactly `136 + 128 + 109 + 102 = 475` distinct Zone-II heads
and all 475 are licensed; deleting target class 3 misses 110 of them and
exactly one quarter-period in every coset.  The separate verifier passes
14 checks including both sigma controls.

**The floors this cover pays.**  Every covering-shaped selection
functional -- lift-reading or not -- is priced by the selection-independent
floors of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/selection_independent_floors/_index|selection_independent_floors]]:
a covering family needs `>= P/W` licensed anchors, and bounded-exponent
families need exponentially tall anchors.  The congruence cover pays the
cardinality floor in the only way left open: period-many licensed
anchors under an `O(1)` description -- described, never enumerated.  The
floors close bounded selection; they are why the cover's shape is forced.

**The demand layer, posed special-family-only.**  The cover licenses
positions; it does not say which licensed anchors the orbit demands.
The generic demand law -- the orbit's anchor demand is ladder-arithmetic
at generic heads -- is refuted by the exact full-period census recorded
on
[[research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|import_triviality_frontier]]
(330 distinct argmin exponents over the 475 heads; one ladder-union hit;
the canonical copy of that record lives there).  What survives is N5's
proved special event, so the demand layer is posed special-family-only:
a demand law for a pre-registered special family, never a generic one.

**Ghost pricing and lens.**  The cover by itself is parity-blind by
construction: read as a divergence instrument it would be ghost-adjacent;
read as what it is -- the selection/carriage layer of an inventory -- it
asserts no divergence statement for the ghost test to void.  The `+1`'s
carry ledger enters at the composition point: the consumer applies the
run-closing read (one modexp -- is `[a_j 2^o]_D` odd with double below
`D` -- an admitted class-(iv) atom whose input the ghost lacks, having no
conductor residues at all).  The composed count "licensed run-closers
per window" is exactly the surviving head-count question of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/_index|zone_ii_statement]]
relativized to progressions -- open, and not easier.  Sigma is carried
correctly across the twin separator by the label atom (both sheet
species verified).  The cover's deliverable is strictly positional
exhaustiveness with exact counts, sigma carried, decidable,
witness-sound -- and nothing more.

**Posed sub-problem (the route's rung).**  The rung-uniform cover
theorem: at every recorded rung a covering modulus exists among the
certified small parts of `P_k` (`m <= 9` suffices through `(149,94)` on
the recorded table), with an `r <= 9` congruence-pair design covering
`Z/P_k`; state and prove the ladder-uniform version -- moduli from
certified orders, design size bounded, CRT-exactness of composed window
counts carried as a stated contract clause for the consumer's
run-closing read.  Landing gives the conditional-inventory clause its
selection layer at every rung, reducing the open ground to the demand
layer and the lift leg.  First probe: instantiate the exact full-period
battery at a third rung and verify the covering-modulus table at all
recorded rungs (design-time BSGS at `m <= 9` is trivial everywhere).

**What is not claimed.**  No inventory theorem and no discharge of any
clause of L568's conditional inventory (the cover is one layer of one
clause); no statement about which licensed anchors close runs (the
demand layer is open, posed special-family-only above); no divergence or
cycle statement; no Collatz implication; no claim at rungs beyond the
recorded table; and no analytic estimate anywhere -- every count in the
record is exact.
