---
name: theory/g1_tower/L3814_positive_partition_source_position
desc: Positive full-prefix partitions pay a source-position bound and require an explicit large outside gcd for a fractional saving.
tags: []
sources: []
id: L3814
statement: |
  For a positive prime-to-six integer path 2^K_i m_(i+1)=3^D_i m_i+C_i with
  positive integer exponents, put N=sum_(i<j)K_i, S=sum_(i<j)D_i,
  M=m_0, m=m_j, U=2^N*m/3^S and D_max=max_(i<j)D_i. Partition the full identity
  2^N m=3^S M+sum_i 3^(S-S_(i+1))2^N_i C_i into r>=2 positive groups.
  Let Y0 contain the source term, g be the full group gcd, beta=v2(g),
  alpha=v3(Y0), g_o=out(g), and B_prim=beta+sum_G log2 out(Y_G/g).
  Then B_prim>=N-log2(3)*alpha-log2(U/M), and with
  B_raw=beta+sum_G log2 out(Y_G), B_raw>=log2 M+log2(3)*S-log2(3)*(r-1)*D_max
  and B_prim=B_raw-r log2(g_o). On one fixed infinite path with K_i tending
  to infinity and C_i<=2^((1-rho)K_i), rho>0, log2(U/M)=o(N).
  On its slow-clock actual-word branch, for fixed r and delta>0,
  B_prim<=(1-delta)N requires r log2(g_o)>=log2(m)+delta*N-o(N).
  The proof gives the exact two-color continuation gcd law. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3810]
created: 2026-10-28T19:40:50Z
updated: 2026-10-28T19:52:06Z
---

# theory/g1_tower/L3814_positive_partition_source_position

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3814_positive_partition_source_position/_proof|_proof]]: Positive full-prefix partitions pay a source-position bound and require an explicit large outside gcd for a fractional saving.

***

The [proof](_proof.md) is author-recorded. No independent verification or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/_index|The complete-word and joint-center sketch]] explains the remaining cofinal price obligation. Its [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/evidence/_index|finite exact evidence]] tests the stated formulas on complete positive integer histories; the universal deductions are the written proof.

**Dependency role.** [[theory/g1_tower/L3810_actual_word_phase_windows/_index|L3810 bounds D_max by neighboring binary clocks in the slow actual-word consequence]]. The finite partition identities do not require a word realization.

## Roadmap

The stated result is closed at author standing. A cofinal supplier on one fixed integer path remains open; these necessary restrictions and exact constructions do not supply it.
