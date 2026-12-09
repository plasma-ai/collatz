---
name: theory/g1_tower/L11694_slow_phase_source_escape
desc: |
  Complete-window separation excludes one logarithmically growing-phase
  native grammar and forces its canonical original residues to escape.
tags: []
sources: []
id: L11694
statement: |
  Put d_i=16+floor(log2(floor(log2(i+3)))), P_0=K_0=0,
  P_N=sum_(i<N)d_i and, for N>=1,
  K_N=floor(log2(3^P_N/(N+2)^2)). Set
  k_i=K_(i+1)-K_i, g_i=k_i-d_(i+1), A_i=2^g_i-1,
  C_0=0 and C_(i+1)=3^d_i C_i+2^K_i A_i.
  Every finite prefix has a positive odd native source realizing its
  complete raw rows. No one positive integer realizes all rows.
  The canonical residues rho_N=-C_N(3^P_N)^(-1) modulo 2^K_N,
  chosen in [0,2^K_N), tend to infinity.
status: proved
tier: 0
depends_on: [L11693]
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11694_slow_phase_source_escape

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11694_slow_phase_source_escape/_proof|_proof]]: A polynomial bank envelope and repeated complete windows force an
unbounded lower bound on the one original positive source.

***

The complete [proof](_proof.md) is author-recorded, tier 0. It uses
[[theory/g1_tower/L11693_complete_window_source_separation/_index|L11693]]
and elementary estimates only. The
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/evidence/_index|exact evidence]]
reconstructs finite sources through 4098 rows and independently executes
their native parities. Finite checks are illustrations, not premises of
the all-order argument.

The prescribed phase grows like 2 log2 N, rather than remaining bounded.
The conclusion excludes this one grammar. General H1 orbits may have
many shallow letters between deep anchors, and their complete carries
need not have the small alphabet used here. The
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/carry_extension|carry extension]]
records that remaining obstruction. L527 is not settled.

## Roadmap

The stated exclusion of the logarithmically growing-phase grammar is closed at author standing (tier 0; no independent review or Lean formalization). Handling general H1 orbits with shallow letters between deep anchors and larger carry alphabets in [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/carry_extension|the carry-extension analysis]] remains open.
