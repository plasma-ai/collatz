---
name: research/g2_divergence/b1/asymptotic_size_floor_l83/doors/cycle_root_effective_branch
desc: |
  Dormant door: extend the effective leg (c) to the B = B_cyc-only
  world, where the S_V witness may be a nontrivial T-cycle minimum
  and Thm 2.2's infimum excludes exactly that target. Known routes:
  a no-cycles theorem above V (kills the branch), an effective
  general-target literature bound without cycle exclusion, or an
  off-cycle re-anchoring of the bridge.
tags: []
sources: []
status: dormant
created: 2026-07-23T21:12:00Z
updated: 2026-10-07T20:58:38Z
---

# research/g2_divergence/b1/asymptotic_size_floor_l83/doors/cycle_root_effective_branch

[[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/_index|..]]

***

The hole this door faces: part (c) is conditional on B_div nonempty
because Thm 2.2's infimum phi ranges only over targets NOT in any
T-cycle. In the world where B is nonempty but consists of nontrivial
cycles only (B = B_cyc), the S_V witness supplied by L9(d) may be a
T-cycle minimum; m'' = C^2(m) then lies IN a T-cycle and the
effective input excludes exactly that target. General B keeps only
the ineffective leg (b) -- Thm 6.1 carries no cycle condition. The
caveat is live: the verified cycle-exclusion state does not exclude
nontrivial cycles above V.

Routes recorded, all unworked (hence dormant, not walled -- no
theorem closes them):

- **No-cycles theorem above V.** Any proof that no nontrivial
  C-cycle exists above the verification floor collapses B into
  B_div, and (c) becomes unconditional-on-shape wholesale. This is a
  major open problem, not a door-sized task; recorded because it is
  the cleanest closure.
- **Effective input without cycle exclusion.** An effective general-target
  predecessor floor for map T with no cycle condition would substitute directly
  into Step 5. The in-tree certified floors (consumed by
  [[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]] and
  [[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]]) are exactly this
  shape -- C-native, cycle-root-inclusive, effective -- at weaker exponents; the
  door's substance is raising such a floor toward 0.84, which coincides with the
  ladder route on
  [[research/g2_divergence/b1/power_law_size_floor_l81/doors/theta_ladder/_index|L81's
  theta_ladder door]].
- **Off-cycle re-anchoring.** In the B_cyc world every bad orbit is
  eventually periodic, but a cycle of length L above V has L
  distinct values and an infinite predecessor tree hanging off it;
  anchoring the T-count at a non-cycle tree vertex (a T-predecessor
  of the cycle, off the cycle itself) would restore Thm 2.2's target
  hypothesis IF such a vertex exists in B -- it does (predecessors
  of B-elements lie in B, and every value has off-cycle
  predecessors: 2v is a C-predecessor of v and a finite cycle
  cannot contain all doublings). The unresolved obligation is
  arithmetic: certifying that the chosen off-cycle anchor is
  == 2 (mod 3), the residue class of Thm 2.2's printed system (3 not
  dividing it is not enough, as L83's literature interface records),
  which the m''-arithmetic no longer supplies for free. This
  route is original to this page rather than a recorded prior
  attempt; it is the one genuinely door-sized task here.
