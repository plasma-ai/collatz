---
name: theory/g0_cycles/nonlinear_supported_generation/L9113_rotation_splice_barrier/_proof
desc: "Whole rotations spread any nontrivial splice, and contracting whole-cycle blocks cannot lower every constituent maximum."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9113_rotation_splice_barrier/_proof

***

Let block t have affine map B_t(x)=rho_t*x+c_t, rho_t!=1, and fixed
point f_t. In a closed concatenation, let z_t be its actual entry and put
e_t=z_t-f_t. Then

    z_(t+1)-z_t=-(1-rho_t)*e_t,
    sum_t (1-rho_t)*e_t=0.

At every interior position, actual and fixed-point-orbit values differ
by a positive prefix multiplier times e_t. For whole rotations of one
source, all rho_t=rho and every fixed-point block has the same extrema
m,M. Thus sum e_t=0. If any e_t is nonzero there are both positive and
negative displacements. Their blocks cross strictly above M and below m.
If all vanish, z_(t+1)=z_t=f_t, so successive fixed points agree. A
source orbit has distinct phase states by hypothesis, so every block is
the same phase and the splice repeats that source presentation.

For the general contracting assertion, all weights 1-rho_t are positive,
so some e_t>=0. That block lies at or above its fixed-point orbit at all
positions, including a position with value at least M. This permits
different constituent clocks. In particular each positive ordinary
rational cyclic word is contracting: its carry and positive fixed point
give 1-rho>0. Mixing whole image cycles already above M cannot lower M.
Arbitrary fragments do not satisfy the whole-cycle premise.

**Controls and verification.** The proof does not use positivity for its
equal-slope part, so native3x-1 and negative ordinary controls are covered.
The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|exact evidence]] replays all pairs and triples
of nonidentical rotations on positive1, negative1/M5/M17, native M5/M17,
and the three retained5x+1 cycles. The proof, not those finite tests,
establishes the unrestricted statement. Author-recorded, tier0.
