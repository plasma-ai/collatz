---
name: theory/g1_tower/L10587_proportional_gap_low_block_derivative/_proof
desc: "Two retained flat inputs produce a low linear block whose derivative loses the original-bank precision because the full output has a nonzero lower coefficient."
tags: []
sources: []
created: '2026-10-30T00:00:00Z'
updated: '2026-10-30T00:00:00Z'
---

# theory/g1_tower/L10587_proportional_gap_low_block_derivative/_proof

***

Let U0,U1 be the first two rows, in their stored order, of the
complete h=6,a=3,d=15,g=36 basis in
[[theory/g1_tower/L10583_proportional_gap_full_flat_price/_index|the finite flat-lattice certificate]].
Its required asset is
`wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/assets/flat_lattice/full_flat_h6_d15_g36.json.gz`.
Write their scalar outputs as F_i,G_i and their nonzero integral
constants as c_i. Thus F_i=c_i+u^36 T_i. Define the complete integer
degree-16 tuple

    U=c1*u*U0-c0*U1.

Linearity preserves every
[[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|formal descent identity]].
Its scalar outputs are

    F=c1*u*F0-c0*F1=c0*c1*(u-1)+u^36*(c1*u*T0-c0*T1),
    G=c1*u*G0-c0*G1.

The low polynomial c0*c1*(u-1) has order one at 1. Direct exact
evaluation gives F(1) nonzero. The checker reconstructs the full input,
substitutes it into all source equations and verifies every coefficient
of the displayed middle gap.

Apply the entire normalization 2*3^508 supplied by
[[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|the paid coefficient theorem]]
to both values at 1 and both first derivatives. All four numbers are
integers. With the original bank, the zeroth pair's value has valuation
821 and the derivative pair's value has valuation 93. Both valuations
are determined exactly by residues modulo 2^4096, since they lie below
that precision. The common required floor is 814. Negating eta negates
G and the bank and preserves both valuations; this is checked directly.

The invalid step would discard the additional term in

    (F rho-G)'(1)=F'(1)rho(1)-G'(1)+F(1)rho'(1).

The low polynomial vanishes at 1, but the actual F does not. Small
real size does not give exact vanishing and cannot remove this term.
This does not contradict the first-actual-order result of L10572.

The failed repair was to use a nonzero low block of dimension b instead
of a single constant, followed by a quadratic coefficient gap. At input
degree O(h), a rational low-jet rank gain b would give a homogeneous
avoidance bound log H=O(h^3/b); choosing h much smaller than b and b
much smaller than h^2 could make this cost subquadratic. The uniform
rank premise is unproved, and the proposed derivative consumer already
fails in the displayed actual source input. Requiring the low block's
value at 1 to be nonzero restores a distinguished value-selection
condition. Forcing the lower derivatives of the full F to vanish instead
requires another paid height estimate. Neither repair is asserted here.

The counterexample changes neither the bank nor the integer input
normalization. It makes no cofinal impossibility claim for other
source-sensitive block constructions and no a=5 height inference. The
bounded-depth control cycles remain outside this increasing-depth tape.
