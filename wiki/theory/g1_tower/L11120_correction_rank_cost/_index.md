---
name: theory/g1_tower/L11120_correction_rank_cost
desc: Occupied frequency classes force complete energy cost, while actual growing covariance corrections leave a tested smaller lattice but retain positive full-return increments.
tags: []
sources: []
id: L11120
statement: |
  Let Z_N=sum_(t<N)s^t chi(v_t) with v_t>0, let L be a finitely
  generated subgroup of Z x Q_(>0), and let C_N(L) count the occupied
  cosets (t,v_t)+L. For every time-Hardy multiplier h with spectrum
  in L and integral log|h_0|>=0, its complete energy satisfies
  E_N(h)>=1+C_N(L). For actual shortcut heads and
  d_+(L)=rank<2,a,spatial projection of L>, the rank r_B of the first
  B distinct heads contained in the prefix satisfies r_B<=d_+(L)+C_N(L). Using exactly
  L3757's stated published unit-equation bound gives
  E_N(h)+d_+(L)>=log2(B-1)/18+1/2 for B>=2.
  For source 871, set A=1-s chi(3/2), R_N=A Z_N and let P_N be
  the strictly positive-time part of |A|^2+|R_N|^2. At cuts
  76,84,91 the full Gram minima of h=A(1+sum_i alpha_i P_(N_i)),
  using only cuts N_i already reached, are respectively
  6563842/141607, 527194251242/10659438475,
  21422715495351010/396702907077989. All have h_0=1.
  The cut-84 value is below L11118's entire enlarged-lattice lower
  bound. Adding at each cut the square of the time-one/two part of P_N
  strictly improves all three prices, but its successive complete
  increments exceed 3.08 and 4.50. No bounded cumulative H1 estimate
  or unrestricted optimum in this enlarged class is asserted.
status: proved
tier: 0
depends_on: [L3752, L3757, L11118]
created: 2026-10-29T01:30:58Z
updated: 2026-10-29T01:36:20Z
---

# theory/g1_tower/L11120_correction_rank_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11120_correction_rank_cost/_proof|_proof]]: Orthogonal cosets give a complete normalization floor; exact full-source Grams certify a growing correction and its positive net return prices.

***

Author-recorded, tier zero. The [proof](_proof.md) separates an
elementary universal coset floor, a rank consequence conditional on the
published input in L3757, and exact finite polynomial constructions.
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence/_index|the complete exact evidence]] regenerates every claimed Gram, optimizer and full product.
It does not accept stored successful prices as a replacement for that expansion.

**Dependency roles.**
[[theory/g1_tower/L3752_shifted_character_consumer/_index|L3752 supplies the complete block residual and distinct native head classes]].
[[theory/g1_tower/L3757_head_rank_and_depth_scope/_index|L3757 supplies the explicitly imported published unit-equation rank bound]].
That published theorem is not re-proved here. The elementary coset floor
and the finite Gram constructions do not need it.
[[theory/g1_tower/L11118_quartic_complete_prices/_index|L11118 supplies the all-degree smaller-lattice comparison used to certify escape]].

## Roadmap

The stated inequalities and finite constructions are complete. [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/_index|the cumulative source-price problem]]
needs a uniform bound on cumulative complete forcing minus the actual signed
savings. Growing rank is necessary under the stated imported premise;
it is not sufficient to pay that cost.
