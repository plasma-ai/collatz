---
name: theory/g1_tower/L3831_paid_toll_normalization
desc: Consecutive toll blocks can be put in strictly decreasing normalized phase order while charging each complete raw coefficient once.
tags: []
sources: []
id: L3831
statement: |
  Let j>=1 and T_i=2^N_i*3^p_i*A_i for 0<=i<j, with
  nonnegative integer N_i,p_i and positive odd integers A_i,
  integer G_i>=1, o_i>=0, and internal depths d_(i+1)>=D>=2.
  Assume N_(i+1)-N_i=G_i+d_(i+1),
  p_i-p_(i+1)=d_(i+1)+o_(i+1), and A_i>=2^(G_i-1).
  Merge adjacent consecutive blocks whenever the left block sum
  has ternary valuation at most that of the right block sum,
  rechecking boundaries after each merge. The procedure terminates
  with strictly decreasing block valuations. Every block [r,s]
  produced has sum 2^N_r*3^q*C, where q>=p_r and C is positive
  and prime to six, and C<=(1-2*(2/3)^D)^(-1)*product_(i=r..s)A_i.
  In particular the product of m final block coefficients is at
  most 9^m*product_(i<j)A_i. All block sums and their ordered
  original-index ancestry are retained exactly.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:51:15Z
---

# theory/g1_tower/L3831_paid_toll_normalization

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3831_paid_toll_normalization/_proof|_proof]]: An invariant on the first raw phase and a geometric estimate pay for every normalization cascade without repeated coefficient charges.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is algebraic;
it includes ties and cascades. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/_index|finite evidence]]
checks the termwise geometric bound, actual complete rows, the integral
reversal family, and every triple of odd coefficients through 81 in a
specified free algebraic model.

Complete positive shortcut stretches end with an even letter. Its toll
contribution is 2^(G_i-1), proving the lower coefficient hypothesis.
Arbitrary small odd reset coefficients do not have that guarantee.
The original bank never participates in a merge. This supplies the
paid repair of the phase-order failure in
[[theory/g1_tower/L3830_integral_phase_reversal/_index|L3830]].

For the primitive height/outside-product functional Phi, the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/_index|complete-prefix application]]
retains its positive H1 margin at a cost at most m log2(9).
Strict phase order alone gives no bound uniform in m, no ranked source
packing, and no bound on a group that includes the source bank. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/grouping_interface|bounded original-source absorption]]
adds actual positivity and integrality to pay that source excess with a
fixed original outside price; the growing-term upper bound is still open.

## Roadmap

The stated normalization is proved at author standing. The open link is
a fixed-source upper estimate for its resulting equations as the number
of blocks grows; the construction does not supply that estimate.
