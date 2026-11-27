---
name: theory/g1_tower/L3807_all_cut_alignment_charge
desc: Every prefix cut pays a coupled source-bank and endpoint-alignment charge, leaving a bounded set of large ternary jumps as explicit exceptions.
tags: []
sources: []
id: L3807
statement: |
  Under the finite positive unit-six path and main-case parameter hypotheses
  of L3806, suppose b/r is a proper convergent. Write m=m_j, N=N_j,
  a=log2(3), omega=W/2^N, gamma=max(1,abs(u/d)),
  Lambda=tau+r_minus/r and E_j=log2(U_j/M). Then
   m_e gamma >= C_e(U_e/U_j)m/[3^D_e(1+(m+1)omega)],
   Lambda >= C_e(U_e/U_j)3^(z-D_e)m/[omega(1+(m+1)omega)].
  If W<=2^((1-delta)N) with delta>0, then
   log2(a_next+2)>delta N+min(log2 m,delta N)-a D_e-E_j
                        +log2 C_e+a z-log2 3.
  On a one-source infinite path with C_i^1000<=2^(951K_i) and K_i tending to infinity,
  E_j=o(N_j). If log2 m_j>=delta N_j and D_e<=delta N_j/(2a),
  then log2(a_next+2)>(3delta/2)N_j-o(N_j).
  Under log2(m_j/M)<=(a-1)N_j+c for one finite c there are at most
  (2a/delta)(1+c/(aN_j)) cuts violating this last D_e bound.
  These are necessary conditions and do not supply or exclude such centers.
  [map: shortcut T normalized path]
status: proved
tier: 0
depends_on: [L3798, L3806]
created: 2026-10-28T15:10:00Z
updated: 2026-10-28T15:14:49Z
---

# theory/g1_tower/L3807_all_cut_alignment_charge

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3807_all_cut_alignment_charge/_proof|_proof]]: Every prefix cut pays a coupled source-bank and endpoint-alignment charge, leaving a bounded set of large ternary jumps as explicit exceptions.

***

The [proof](_proof.md) establishes this statement at author standing. No independent review or formal verification is claimed. It does not settle L527 or L3797.

**Dependency roles.** [[theory/g1_tower/L3798_two_boundary_primitive_price/_index|L3798 supplies the main-case boundary inequality]]; [[theory/g1_tower/L3806_partial_content_convergent_price/_index|L3806 supplies the exact joint price and parameter hypotheses]].

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/_index|joint-cut research account]] explains the remaining whole-history gap. Its [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/evidence/_index|finite evidence]] checks controls without asserting an infinite realization.

## Roadmap

The stated implication or construction is closed at author standing. The whole-history arithmetic supplier remains open.
