---
name: theory/g1_tower/L3598_short_reset_phase_mass
desc: A positive fraction of checkpoint depth lies at complete resets that are short relative to the original clock and have a definite ternary phase drop.
tags: []
sources: []
id: L3598
statement: |
  Let alpha=log2(3), p=(alpha-1)/alpha and r=589/576. On one positive
  integer shortcut-T orbit satisfying H1, fix a sufficiently late pd anchor
  and enumerate every subsequent pd anchor. Write d_i for its depth,
  G_i for the complete stretch from its exit to the next anchor, o_i for
  that stretch's odd count, and A_i for its positive odd toll, so
  2^K_i m_(i+1)=3^D_i m_i+A_i, D_i=d_i+o_i, K_i=G_i+d_(i+1).
  Set N_j=sum_(i<j)K_i and L_i=d_i+K_i. Call i good when
  D_i-v3(A_i)>d_i/32. For each fixed epsilon>0, put
  S_j(epsilon)=sum d_i over good i<j with L_i<epsilon N_(i+1).
  Then liminf_(j->infinity) S_j(epsilon)/N_j
  >=(1-1/r)(2/5-p)>0. Consequently there are cofinal good indices i_l
  with L_i_l/N_(i_l+1) tending to zero. Along them D_i-v3(A_i) tends
  to infinity, while K_i, D_i and log2(A_i) are o(N_(i+1)).
  At each good endpoint the final raw toll remains a singleton under
  consecutive inverted-phase toll merging. If an ordered row satisfying
  L3597 is obtained by those merges and an original initial absorption
  q=O_M(1), its final clock gap is K_i. Thus any two-group partition
  on this cofinal sequence retaining Phi>=delta N-O(1), delta>0, needs
  log2(g*)>=(delta/2-o(1))N. A bounded singleton source instead has
  Phi=o(N). A source group containing the final toll has
  Phi<=log2(N+1); any remaining useful source group must also have
  alpha(p_s-p_m)>=delta N-o(N), in L3597's phase notation.
  Here N=N_(i+1)-q, and g*, Phi have L3597's full-content
  definitions. This is a necessary H1 structure, not an existence claim.
status: proved
tier: 0
depends_on: [L1452, L1453, L3597]
created: 2026-10-27T11:05:00Z
updated: 2026-10-27T11:22:17Z
---

# theory/g1_tower/L3598_short_reset_phase_mass

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3598_short_reset_phase_mass/_proof|_proof]]: Complete tolls force geometric growth outside the good resets; a finite selection from the resulting blocks consumes the fixed-term concentration budget.

[[theory/g1_tower/L3598_short_reset_phase_mass/evidence/_index|evidence/]]: Exact complete-word checks and finite controls for the short-reset phase selector; the infinite conclusion rests on the written proof.

***

**Standing.** Author-recorded, tier 0, on the published fixed-dimensional
arithmetic premise used by
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]].
The [proof](_proof.md) uses its bounded-run concentration consequence at
fixed dimension each time. It neither makes that dimension's constant
uniform nor proves L527. No independent whole-statement review is claimed.

**What this supplies.** The
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|pd exit geometry]]
and concentration bound force a cofinal sequence on which the complete last
reset is short relative to the entire original prefix, yet has a ternary
phase drop tending to infinity. Its final toll therefore survives ordered
normalization. The
[[theory/g1_tower/L3597_positive_group_clock_span/_index|two-group span bound]]
then needs no unproved diffuse internal-mesh condition at these cutoffs.

The initial absorption in the ordered-row corollary is explicitly a
hypothesis with a bounded original-source price. No arbitrary intermediate
bank is assigned a bounded cost. The theorem constructs neither useful
common content nor a nonzero auxiliary with small original coefficients.

**Integrality and controls.** The fixed original positive integer keeps the
bank and arithmetic constants in L1452 fixed as selected runs move. Varying
finite realizers and 2-adic words do not provide this premise. For multiplier
five, its corresponding concentration threshold exceeds two fifths, so the
positive margin used here disappears. Positive-toll estimates are not
transferred to the signed map.

**How to verify.** Read the complete proof and run
`uv run --no-sync python wiki/theory/g1_tower/L3598_short_reset_phase_mass/evidence/main.py`.
The finite checks are supplements, not evidence of an infinite H1 orbit.

## Roadmap

The selector and depth-mass estimate are complete at author standing. At the
selected cutoffs, a useful two-group compression still needs exponentially
large actual common outside content; a nonstationary auxiliary still needs
its full coefficient cost and actual-root escape. Those arithmetic suppliers
remain open.
