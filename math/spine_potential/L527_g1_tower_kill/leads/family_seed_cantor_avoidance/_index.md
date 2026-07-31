---
name: spine_potential/L527_g1_tower_kill/leads/family_seed_cantor_avoidance
desc: |
  Lead: the free-filler family's 2-adic seed set is an explicitly
  addressed positive-dimension self-affine Cantor set, and the demanded
  entropy-side integrality law, restricted to one schedule, IS the
  digit-avoidance statement "the family seed set avoids the nonnegative
  integers". The choice-tree embedding is isometric by the parity-vector
  bijection; the seed map is the address map of the affine IFS
  {2x, (2x-1)/3}; the only printed computational handle for exact seeds
  on structured word classes is the Lopez-Stoll series. A three-step
  test program is posed, opening with a census that would produce the
  first subword-entropy-axis realizer-floor data. Tier 0.
tags: []
sources:
  - "J. Lopez, P. Stoll, The 3x+1 conjugacy map over a Sturmian word, INTEGERS 9 (2009), #A13, 141-162; Theorem 1 + Corollary 2 pp. 144-145"
status: open
created: 2026-07-31T00:39:57Z
updated: 2026-07-31T00:39:57Z
---

# spine_potential/L527_g1_tower_kill/leads/family_seed_cantor_avoidance

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

***

**Lead, tier 0 (author-recorded).** Fix an admissible schedule `(D_i)`
of [[spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/_index|collision_firing_boundary]]'s
entropy wall. The free-filler family is parametrized by choice
sequences `c ∈ {100,010}^∞` over the filler slots. By the parity-vector
bijection ([[wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1),
tier 2 per its ledger row), two family words first differing at letter
`n` have 2-adic seeds agreeing mod `2^n` and differing at bit `n` — so
`c ↦ ν(w(c))` embeds the choice tree isometrically in `Z_2`, and the
family's seed set `S[(D_i)]` is an explicit Cantor set with free digit
addresses at the filler positions (lower box dimension at least the
branching density, one choice bit per three-letter filler group over a
positive filler fraction — `≳ 0.18`). The seed map is the address map
of the affine IFS `{2x, (2x−1)/3}`, so `S[(D_i)]` is an explicit
IFS image.

Restricted to the family, TIF\* (per
[[g1_tower/L601_tape_infinitude_form/_index|L601]], read live) is the
avoidance statement `S[(D_i)] ∩ Z_{≥0} = ∅`: along every branch the
monotone residue stream lifts infinitely often. This is the
break_ledger_rate bar's demanded entropy-side law instantiated at its
minimal terrain — one schedule, one self-affine 2-3 set, one countable
target set.

Lens: the archimedean side enters only through membership (DIV\*/H1
fixed family-wide); all pricing is 2-adic digit data. The `+1` enters
at the carry chain: sibling words' carries differ by exact computable
differentials at choice sites (the odd IFS branch carries the `−1/3`),
and subword entropy couples to the `+1` as the density of free
carry-differential addresses. Ghost-killer: the branching differential
`C_N(c) − C_N(c′)` — the ghost is one distributional word with no
siblings. Non-collision (no envelope-vs-complexity read); H1 in the
TENDING form throughout.

## Test program (graded steps; steps 1–2 largely discharged in closed form)

The census-and-series halves of this program are now obtained as law on
[[spine_potential/L527_g1_tower_kill/routes/band_return_seed_floors/_index|band_return_seed_floors]]:
the realizer floors are closed-form —
`M ≥ F_i = ((2^{D_i}−1)2^{r_i} − T_{r_i})/3^{O_i}` at every block head,
band-pinned to `log₂F_i ∈ (D_i − γ, D_i]` — and they are ENTROPY-BLIND:
rigid and rich branches carry identical floors on the same schedule, so
the floor distribution does NOT depend on choice-set entropy at fixed
density (the answer to step 1's posed question is a law, not a data
table; on fast schedules the floors diverge and exclude every branch
unconditionally). The carry differentials at choice sites are exact
single monomials: flipping filler slot `j` of a block `(D, m)` changes
the block carry by `2^{D+1+3j}·3^{m−1−j}` — step 2's deliverable
without the series.

1. **Census (residual scope).** The subword-entropy axis is dead at the
   floor level (entropy-blind law above); what remains census-worthy is
   the LINGERING face only (`D_i ≲ log₂r_i`), where the floors stall
   and branch-wise least-representative data is still the first data of
   its kind.
2. **Structure (residual scope).** The Lopez–Stoll-type exact series
   for `ν(w(c))` remains the printed handle for the full 2-adic seed
   (the floors bound realizers, never compute seeds); choice bits enter
   as the monomial differentials above.
3. **Law candidate.** "No branch is eventually integer-compatible" as a
   rigidity statement about the explicit IFS, testable branch-by-branch
   to finite depth in exact arithmetic — on the fast face this is now
   the audited form of the band-return floor law; on the lingering face
   it remains open. Honest price: a slice of the
   open half of the Bernstein–Lagarias periodicity territory (per
   [[spine_potential/L527_g1_tower_kill/leads/phi_conjugacy_dictionary/_index|phi_conjugacy_dictionary]]);
   the value is the minimal terrain, the printed handle, and the new
   data axis, never a claimed shortcut.

## Owner's grade (G1 front)

**ADOPTED.** The IFS/address framing is the set-level home for the
family-kill records now accumulating: the theta-family and block-height
kills ([[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/_index|ramp lead]],
[[spine_potential/L527_g1_tower_kill/leads/surplus_demand_law/_index|surplus_demand_law]])
are proved seed-irrationality instances on schedule slices of exactly
this Cantor set — first entries for the census step of the three-step
program posed here. The census itself stays scout/spawn material.
