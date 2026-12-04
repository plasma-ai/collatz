---
name: theory/g0_cycles/L2703_literal_target_full_phase_displacement
desc: "Every legal periodic half target avoids both normalized source tracks at every phase; a carry leaving any source-minimum phase fixed cannot succeed."
tags: []
sources: []
id: L2703
statement: |
  Let e be a primitive positive exponent word of length 2t and sum 2a,
  D=2^a-3^t>0, with closed positive rational unit phases x_i. Define
  h_i=sum_(j=i)^(i+t-1)e_j-a, ell_i=max(-h_i,0), r_i=max(h_i,0),
  H_i=abs(h_i), alpha_i=e_i-ell_(i+1)+ell_i,
  P_i=2^ell_i*x_i, Q_i=2^r_i*x_(i+t), B_i=min(P_i,Q_i), U_i=P_i-Q_i.
  For every periodic q with 0<=q_i<=H_i and
  alpha_i+q_(i+1)-q_i>=1, let R be the unique rational periodic solution
  of 2^alpha_i*R_(i+1)=3R_i+2^q_i. Then R_i differs from both P_i
  and Q_i at every phase. Equivalently, k_i=R_i-B_i belongs to neither
  {0,abs(U_i)}. In particular, if t>=2, changing the minimum forcing
  only by L_0->L_0-3k and L_(t-1)->L_(t-1)+2^alpha_(t-1)*k,
  where L_i=2^alpha_i*B_(i+1)-3B_i, cannot produce legal power forcings.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:50:10Z
updated: 2026-10-27T23:57:30Z
---

# theory/g0_cycles/L2703_literal_target_full_phase_displacement

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2703_literal_target_full_phase_displacement/_proof|_proof]]: Exact valuations make coincidence with either source track propagate through the incompatible half seam.

***

The [proof](_proof.md) uses exact rational valuations and determinism.
**Standing:** author-recorded, tier 0. Neither ordinary source integrality
nor target integrality is assumed, so this is a necessary structural
restriction rather than a source-conditioned existence theorem.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence]]
checks the seam identity and all 6,502 targets in the retained small native
strips used for this test. The general statement rests on the written proof.

## Roadmap

[[theory/g0_cycles/L2687_periodic_minimum_carry/_index|L2687 gives the periodic minimum carry equation]].
The present restriction applies at every phase, including after rotating the
cut. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/full_phase_carries|Full-phase carries and arbitrary cuts]]
retain the open target-selection problem and distinguish source-relative
displacements from corrections relative to a different periodic path.
