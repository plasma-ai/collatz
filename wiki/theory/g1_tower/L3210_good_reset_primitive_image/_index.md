---
name: theory/g1_tower/L3210_good_reset_primitive_image
desc: A good reset determines the full original affine gcd and a nonvanishing primitive row, but its slope still pays the complete prefix.
tags: []
sources: []
id: L3210
statement: |
  At successive pd anchors of one positive shortcut-T orbit, write
  F_i(s)=3^J_i s+B_i=2^c_i(x_(c_i)(s)+1), e_i=c_i+d_i,
  F_(i+1)=3^D_i F_i+2^e_i A_i, with positive odd complete toll A_i.
  If nu_i=v3(A_i)<D_i, the full coefficient gcd of F_(i+1) is 3^nu_i.
  Its primitive image z_i=(a_i,b_i) has odd a_i divisible by three,
  b_i not divisible by three, positive coefficients, and exact
  v2(a_i M+b_i)=e_(i+1) at the same original integer M.
  At every normal cut of L3200 its unique rational preimage has cost
  h_n(z_i)>=a_i=3^(J_(i+1)-nu_i); least integral clearing L has full
  image gcd L and divided cost h_n(z_i). In a complete expansion through
  reset s the raw toll phases p_i=sum_(h=i+1..s)D_h+nu_i satisfy
  p_i-p_j>=D_j-nu_j for i<j whenever nu_j<D_j.
  In particular, on the formal SG1 words with gaps one and depth
  increments in {1,2}, even crediting the exact valuation of each raw
  anchor form gives gain tending to zero, at every choice of normal cut.
  This conclusion is restricted to those raw forms, not the full kernel.
status: proved
tier: 0
depends_on: [L3200]
created: 2026-10-27T13:27:35Z
updated: 2026-10-27T13:27:35Z
---

# theory/g1_tower/L3210_good_reset_primitive_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3210_good_reset_primitive_image/_proof|_proof]]: Distinct ternary valuations determine the whole affine gcd; the triangle inequality retains the original slope cost.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) keeps the
complete original prefix, every shallow letter, and the entire coefficient gcd.
It does not establish a useful cofinal gain or settle L527.

**Dependency role.**
[[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|L3200 supplies the unique rational preimage and the exact divided coefficient cost]].
The recurrence, gcd and phase comparisons below are elementary.

The phase condition \(D_i-\nu_i>d_i/32\) supplied by
[[theory/g1_tower/L3598_short_reset_phase_mass/_index|the short-reset selector]]
implies this claim's strict inequality. That selector is an application,
not a premise of the algebraic statement. The resulting raw rows lie in the
source frontier at any horizon at most their exact valuation; their coefficient
cost still contains the whole prefix slope.

**Integrality and controls.** The character \(3\mid a,\ 3\nmid b\) prevents an
integer root. Positivity separately makes the displayed raw root negative.
The actual seed-seven root \(9(s-7)/4096\) remains a zero at seven; after full
primitive division its slope is one, so it fails the character guard. The
signed and multiplier-five versions of the local gcd identity do not give H1
for their bounded cycles.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/evidence/_index|complete-prefix evidence]],
which compares negative raw gain with positive complete paired gain and checks
the sign and multiplier controls at actual integer seeds.

## Roadmap

The full raw gcd and cost obstruction are proved at author standing. A useful
combination of growing numbers of phases still needs the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/_index|uniform complete coefficient estimate]].
