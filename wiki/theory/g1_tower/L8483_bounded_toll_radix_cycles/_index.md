---
name: theory/g1_tower/L8483_bounded_toll_radix_cycles
desc: An explicit integral family reduces unbounded mean loss to sublinear radix length.
tags: []
sources: []
id: L8483
statement: |
  Fix q in {3,5} and an integer h>=1, and put a=q^h,b=2^h,T=floor(2a/b).
  For each integer K>=h with 2^K>2a, let c_end be the unique odd
  integer in (0,2a) congruent to 2^K modulo a. Put
  d_end=v_q(2^K-c_end) and n_0=(2^K-c_end)/q^d_end.
  Starting at n_0, while n>T choose the unique odd c in (0,2a) congruent to b*n
  modulo a, put d=v_q(b*n-c), and replace n by (b*n-c)/q^d.
  This terminates at n_*. Reverse the updates, append the closing
  edge n_0 to 1 with exponents (d_end,K), and prepend 1 to n_*
  with d_start=h and k_start the least k>=h with 2^k*n_*>a.
  This gives a positive integral generalized cycle with banks and
  tolls coprime to 2q, all D_i,K_i>=h and all tolls less than 2q^h.
  If t_h(K) counts its edges and
  mu_h(K)=((99/100)*sum K_i-sum log2 C_i)/t_h(K), then
  .99*K/t_h(K)-(1+h*log2(q)) < mu_h(K)
  <= .99*K/t_h(K)+.99*ceil(h*log2(q)).
  For fixed h, its means are unbounded above if and only if
  K/t_h(K) is unbounded, equivalently t_h(K)=o(K) along a sequence.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# theory/g1_tower/L8483_bounded_toll_radix_cycles

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8483_bounded_toll_radix_cycles/_proof|_proof]]: An explicit integral family reduces unbounded mean loss to sublinear radix length.

***

**Standing.** Author-recorded proof, tier 0. The [argument](_proof.md)
and its finite computational checks have no independent verification recorded.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/_index|generalized-cycle construction sketch]]
explains the target, the remaining period-growth gap, and the scope of this result.

## How to verify

Read the argument and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/_index|exact finite coverage and controls]].
From the repository root, run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/main.py

## Roadmap

The stated result is complete at its fixed scope.
The period-uniform generalized-cycle question remains open; no higher tier is claimed.
