---
name: theory/g1_tower/L12403_complete_class_window_counterexample/_proof
desc: Complete saturated kernels and exact Gram witnesses certify the narrow-window failure and its paid finite repairs.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12403_complete_class_window_counterexample/_proof

***

## Exact finite definitions

The complete literal source and formal two-adic seed are those of
[[theory/g1_tower/L12400_translated_reset_obligations/_index|L12400's arbitrary-swap family]].
The three forcing sequences are zero, the indicator of positive powers
of two, and the parity of the number of ones in the binary expansion of n.
All coefficients before the declared contact order are included.

At grade G=n, the old metric embeds every coefficient with weight 2^n
and retains the exact image 3^n(Q(2/3),R(2/3)). The binary class is
f_C=2^t modulo 2^(t+1), and its difference lattice is the entire
f_C=0 class modulo the same modulus. Using any integer representative
of C modulo a larger certified power of two gives exactly these
classes. No choice of an infinite ordinary realization is assumed.

## Complete integral kernel

The contact equations are the entire matrix

    T_(i,j)=c_(i-j),  n<=i<N, 0<=j<=n,

with negative-index coefficients zero. Compute its rational RREF and
write every pivot coordinate in terms of free coordinates. Integral
kernel points have integral free coordinates. Start with their full
integer lattice and impose the exact denominator congruence of every
pivot coordinate in turn. A unimodular gcd transform of a congruence
row, followed by multiplying its one nonzero coordinate by d/gcd(d,g),
takes its entire preimage of zero modulo d. Thus this procedure gives
ALL integral points of the rational nullspace.

The resulting basis annihilates the full matrix and has the rational
nullity. Its Smith invariants are all one, separately checking that
it is saturated in the ambient integer lattice. For each Q, set
R=[QF]_<n. The binary character is imposed by its exact integer value
ideal, then the full difference basis is reduced unimodularly.
Fifteen smaller cases agree exactly in row HNF with the prior full
unimodular-kernel construction. This is a computationally cheaper
constructor for the same lattice, not a restricted family.

## A full odd-dual upper bound

At(n,N,t)=(656,1302,1532) for power-of-two forcing, the difference
rank is11 and the contact value ideal has binary order 1528. Let b_i
be the reconstructed full reduced basis, G=(<b_i,b_j>) and
alpha=2(<tau,b_i>)G^(-1). All alpha_i are integral. The intrinsic
dual with evaluations e_i on the full basis is admissible whenever
alpha_i is odd; its squared norm is(G^(-1))_ii.

The retained exact calculation takes i=8, numbered from zero, and
checks that its twice-phase is odd and

    2^(2(t+1)) (G^(-1))_(8,8) < 2^(-68).

Therefore Theta<2^(-34), an upper bound on the ENTIRE minimum.
The same complete Gram matrix also has

    det G > 2^(2*11*(t+1)).

By Hadamard every full basis has maximum norm greater than 2^(t+1).
This independently obstructs the positive full-basis certificate;
the explicit odd dual proves the stronger complete-class failure.

At the same original N,t but n=G=661, the full difference rank is21.
Recomputing the complete basis and its new coefficient and image
weights gives t+1-log2(max||b_i||)>=339. The lower bound of
[[theory/g1_tower/L12402_weighted_complete_prefix_transport/_index|L12402 pays every direction of the complete basis]].
No free change of grade or metric is used.

## Weighted certificates and ordinary prefix witnesses

For a primitive image (a,b), its bit margin is
v2(aC+b)-bit_length(|a|+|b|). Image content is removed completely
before computing either term.

In L12402's weighted metric the finite bounds and selected primitive
images are:

| Source | n,N,t | Full-basis log2 Theta lower bound | Primitive value order | Primitive height bits | Bit margin | Image content |
|---|---|---:|---:|---:|---:|---:|
| power-of-two | 656,1302,1532 | 80 | 1537 | 1450 | 87 | 1 |
| Thue-Morse | 447,884,1036 | 140 | 1038 | 889 | 149 | 41 |
| zero | 209,408,474 | 144 | 475 | 317 | 158 | 6 |

Every auxiliary coefficient pair is primitive. Its unweighted coefficient
l1 bit length is respectively 927,540,167. The weighted norm is never
reported as an unweighted bound. In particular, conversion of the
first 80-bit certificate to the old metric can lose more than 383 bits,
consistently with the negative full-class bound above.

The complete coefficient rows are retained in the three weighted witness
JSON files under the shared evidence owner's assets directory. The
checker reconstructs their original contacts and both image coordinates,
takes the entire image gcd, and verifies the displayed primitive
valuation and height. Nonzero residue modulo the declared larger power
of two certifies the exact finite valuation.

A second check builds the first 35 literal stages, of total length 4095,
and directly solves their ordinary parity cylinder. It iterates that
one positive integer through every specified odd/even step, reconstructs
the source coefficients from the trajectory, and rechecks the entire
contact and primitive image. The original C has 4092 bits for power-of-two
forcing and 4095 for the other two sources. These fixed finite integers
pay the integer consumer. They are not cofinal realizers.

## Verification record and limitations

Author-recorded finite exact argument. The
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/_index|shared entry point]] reconstructs the full lattices and rational Gram witness rather than reading cached success. It independently checks the retained coefficient inputs against literal integer trajectories.
No independent tier is claimed. The counterexample refutes the specified
uniform narrow rule n=ceil(N/2)+5 at this reset. It refutes neither
an eventual adaptive window rule nor a cofinal weighted supplier.
L527 remains open, with one ordinary integer required in every
cofinal contact and final nonzero value.
