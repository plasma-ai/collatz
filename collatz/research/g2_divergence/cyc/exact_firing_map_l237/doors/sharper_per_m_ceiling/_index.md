---
name: research/g2_divergence/cyc/exact_firing_map_l237/doors/sharper_per_m_ceiling
desc: |
  Re-price the firing map against a per-m band ceiling instead of
  the printed constant 1.4784 (its m = 91 band-edge value): the
  literature's per-m form decreases in m between champion
  denominators, so every X_fire(m) would drop (weakly), firing rows
  at lower floors. The current map is exact for the band form the
  corpus pins and conservative for the truth. Dormant -- a
  refinement, not a repair.
tags: []
sources: []
status: dormant
created: 2026-07-23T22:50:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/cyc/exact_firing_map_l237/doors/sharper_per_m_ceiling

[[research/g2_divergence/cyc/exact_firing_map_l237/doors/_index|..]]

***

**The route.** Fire is defined against target(m) = 1.4784 delta^m,
where 1.4784 is the PRINTED band constant of the ceiling
K < 1.4784 m delta^m (Simons--de Weger 2005, Theorem 3(d)) -- the
constant's value at the band edge m = 91. The same paper's finer
apparatus (its Lemma 16 K_2(m) form) gives a per-m constant that
decreases in m between champion denominators of the continued
fraction. Substituting the per-m ceiling into the firing predicate
lowers target(m) for every m > 91, which weakly lowers n_req(m) and
hence X_fire(m): every row of the table would fire at the same or a
lower floor. The structure lemma survives unchanged (its proof uses
only that the target is positive, strictly increasing in m, and
irrational), so the re-priced map would still be a step function,
strictly monotone, with the same closed form over the new n_req.

**Why dormant.** The corpus pins the band form: L235's exclusion is
stated and certified against 1.4784, so this map prices exactly that
mechanism -- the conservative direction is the honest one (X_fire as
filed is an upper bound on the true firing floor; every kill it
certifies is real). Re-pricing is worth doing only if a consumer
needs the cheaper floors (e.g. a cascade argument that misses by less
than the per-m slack, like the m = 98 row at ratio 0.9527); until
then the refinement buys nothing the pinned form does not already
certify. Reopening cost: restate the per-m ceiling as a named
external input with its exact citation, recompute n_req and the
table, and rerun the both-sides battery.
