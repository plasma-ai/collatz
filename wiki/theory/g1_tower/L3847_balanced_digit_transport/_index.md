---
name: theory/g1_tower/L3847_balanced_digit_transport
desc: Balanced digit blocks give a nondegenerate unit-subtotal signed transport with exact norm and full original-source lifts.
tags: []
sources: []
id: L3847
statement: |
  All logarithms are base two. For q=3 (or q=5 where explicitly
  stated), out_q(n) removes every factor of 2 and q from |n|. For nonzero
  integer inputs x_i of nonzero sum z, include -z, divide by the full gcd g,
  and set H=max |x_i/g| including the endpoint, W=product out_q(x_i/g)
  including the endpoint, R=H/W and Phi=log R. Nondegenerate means that
  the full zero relation has no nonempty proper zero subsum.

  Let q=3 or 5, b>=2, N>=1, T=2^N, r=N+3. Partition the
  balanced-base-q digits of 2^b-1 into consecutive blocks and let D_j
  be their nonzero signed positioned values. Then the row
  (q^r D_j)_j,-2^b q^r,T+q^r sums to T, has gcd one and no
  proper zero subsum after adjoining -T, and the subtotal before
  T+q^r has outside part one. Put H_*=max(2^b,max |D_j|),
  W_*=product out_q(D_j). Its exact ratio is
  R=(H_*/W_*)/(1+T/q^r), and log H=r log q+log H_*.
  Width-one blocks give R>2^(b-1) with O(b) coordinates and O(N+b)
  log height; no sublinear coordinate bound is asserted.
  L3846 lifts every such row, scaled to the same original endpoint,
  from a primitive unit-toll-ideal source. For positive input endpoint
  G T every lift has expanded mass ratio V_M/V_0>=2^b q^r/T.
  The completed deep fixture b=9771,N=10290,width=1024 has seven
  blocks and Phi>30 versus original Phi<5. The completed CRT
  fixture b=417,N=1312,width=256 has two blocks and
  8<R_first_split<16<R_digit<32. These finite witnesses preserve
  their positive baseline norms but do not bound cofinal tree or rank costs.
status: proved
tier: 0
depends_on: [L3846]
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:53:11Z
---

# theory/g1_tower/L3847_balanced_digit_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3847_balanced_digit_transport/_proof|_proof]]: Proof, finite scope and open application of L3847.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
retains the construction, its hypotheses and its limits. No independent
verification or proof of L527 is asserted.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/_index|coherent transport sketch]] explains its role in
the remaining whole-target gap. The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/evidence/_index|exact evidence]]
regenerates the finite witnesses and checks both control charts.

## Roadmap

The stated result is complete at author standing. Cofinal preservation
with a useful upper consumer and a ranked source assignment remain open.
