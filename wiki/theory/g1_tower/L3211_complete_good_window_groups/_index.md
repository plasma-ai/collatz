---
name: theory/g1_tower/L3211_complete_good_window_groups
desc: Fixed-term concentration extends short-good depth mass to every clock and supplies disjoint complete groups between cofinal normal cuts.
tags: []
sources: []
id: L3211
statement: |
  On one positive integer shortcut-T orbit satisfying H1, use the
  complete-reset notation of L3598, e_i=c_i+d_i, N_j=e_j-e_0,
  L_i=d_i+K_i and nu_i=v3(A_i). Put p=log_3(3/2),
  c=(13/589)(2/5-p), rho=1-(5/2)p, kappa=13/376960 and
  R=ceil(8/kappa)=231976. For each fixed epsilon>0, let S_epsilon(T)
  sum d_i over good i with N_(i+1)<=T and L_i<epsilon N_(i+1).
  Then liminf N_j/N_(j+1)>=rho>1/16 and
  liminf_(T->infinity) S_epsilon(T)/T>=c*rho>kappa.
  For every positive sequence epsilon_l tending to zero and every
  unbounded sequence of normal-cut horizons, a subsequence H_l
  admits sets I_l of pairwise disjoint complete windows [c_i,e_(i+1)]
  contained in [H_(l-1),H_l]. Writing B_l=H_l-H_(l-1), they satisfy
  L_i<=R*d_i, max_(i in I_l)L_i<epsilon_l*B_l,
  sum_(i in I_l)d_i>=kappa*B_l/8 and
  sum_(i in I_l)(D_i-nu_i)>kappa*B_l/256.
  Also |I_l|>kappa/(8*epsilon_l) tends to infinity and
  sum_(i in I_l)log2(d_i+1)=o(B_l).
  Without the disjointness and length/depth restrictions one may instead
  retain depth mass kappa*B_l/2 and phase mass greater than kappa*B_l/64.
  No coefficient-norm or affine-independence conclusion is asserted.
status: proved
tier: 0
depends_on: [L1452, L1453, L3598, L3200]
created: 2026-10-27T13:27:35Z
updated: 2026-10-27T13:27:35Z
---

# theory/g1_tower/L3211_complete_good_window_groups

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3211_complete_good_window_groups/_proof|_proof]]: A one-run concentration bound controls clock jumps; prefix removal, a two-straddler bound and parity extraction give complete disjoint groups.

***

**Standing.** Author-recorded proof, tier 0, inheriting the fixed-dimensional
published arithmetic premise used by L1452. The [proof](_proof.md) never
requires its constant to be uniform in a growing number of selected runs.
No independent verification or proof of L527 is claimed.

**Dependency roles.**
[[theory/g1_tower/L3598_short_reset_phase_mass/_index|L3598 supplies short-good depth mass at exit clocks]].
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 at one selected run bounds the next depth relative to its exit clock]].
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 bounds each intervening exit-clock increment]].
[[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|L3200 supplies cofinal normal cuts]].
The extraction itself applies to any prescribed unbounded set of clocks.

**What this supplies.** The construction tolerates arbitrary shallow bursts
and arbitrarily long gaps between normal cuts. It supplies growing numbers
of complete, disjoint windows with bounded length/depth ratio and a positive
linear phase budget. The raw phases are separated by
[[theory/g1_tower/L3210_good_reset_primitive_image/_index|the complete-prefix phase identity]].
It does not put each individual raw form in the frontier at the right cut,
bound any rational coefficient preimage, or make all raw tolls survive merging.

**Integrality and controls.** The fixed original positive integer is essential
in L1452. Formal words and changing finite realizers do not supply that input.
The formal cubic-depth example in L1453 violates its one-run bound and
therefore does not contradict the all-clock conclusion here. For multiplier
five, the analogous concentration threshold exceeds two fifths, destroying
the required positive margin. The positive-bank premise is not automatically
available for the negative-offset map; its bounded cycles fail H1.

**How to verify.** Read the written proof and the consumed statements. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/evidence/_index|finite evidence]]
checks compressed-clock extraction and counterword constants. These checks
do not replace the infinite selection proof or exhibit an H1 integer orbit.

## Roadmap

The occurrence and logarithmic-loss budget are proved at author standing.
The remaining
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/_index|complete original-source coefficient estimate]]
must use this budget with constants uniform in the number of retained rows.
