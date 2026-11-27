---
name: theory/g1_tower/L3721_timed_affine_source_grams/source_budget
desc: Exact affine fibres and signed Schur transport preserve one original integer, the whole multiplier norm and all product tails; cumulative H1 compensation remains open.
tags: []
sources: []
created: 2026-10-27T17:58:00Z
updated: 2026-10-27T18:05:42Z
---

# theory/g1_tower/L3721_timed_affine_source_grams/source_budget

## Exact source fibres

Use the affine labels from the [proof](_proof.md). For every finite
Laurent polynomial q in (s,v,u), actual specialization obeys

    ||q(s,u^n,u)||^2
      =sum_(t,d) |sum_(An+B=d) q_(t,A,B)|^2.            (1)

One sums signed coefficients inside a fibre before taking its square.
The difference from the independent-label norm is the sum of its
signed cross terms. Apply (1) separately to h and h Ftilde. There
is no general norm contraction under specialization.

A small actual bidisk witness makes the source dependence explicit.
At n=9,N=11, x_8-x_0=x_10-x_2=1. The two lifted difference
labels are (-52,1492) and (-39,1375), with equation -13n+117=0.
The actual correction h=1-s^8 u/6 has

    ||h||^2=37/36,       ||hF_11||^2=383/36,
    E=35/3,             last product time=18.           (2)

Its lift using the first difference has independent-label energy 12,
so (2) is a paid gain of 1/3. The source 1033=9+2^10 realizes the
same ten parity steps and the same affine labels but has differences
-51 and -38 instead. Its specialized energy is 12. This second source
is a separately labelled control, not a replacement for the original n.

The collision also disproves a local pinning shortcut. At starts 0 and
2 of source 9, the odd cores are respectively 5 modulo 16 and 1 modulo
4, both pinned by their next mixed return, but the repeated lag-eight
difference appears before any repeated state. In general, if a ternary
depth-d run of core z is followed by a gap of length g, containing o
odd steps and affine toll C, then a next core z' of depth d' satisfies

    2^(g+d')z'=3^(d+o)z+C+2^g-3^o.                     (3)

Equation (3) pins z modulo 2^(g+d'); the condition 0<z<2^(g+d')
makes that residue the exact core. A strict bitlength margin suffices
but is not necessary. This local pinning does not preclude mixed-source
correlations of the same original integer.

## The full signed Schur budget

In a fixed finite profile basis with its constant coefficient fixed to
one, let G0 be the independent-label Gram, G1 the actual Gram,
Delta=G1-G0, and h0 the reference minimizer. Let B1 be the tangent
block of G1 and P restrict a coefficient vector to tangent coordinates.
If the specialized profiles are independent, completing the square gives

    E1=E0+delta-S,
    delta=h0* Delta h0,
    r=P Delta h0,
    S=r* B1^(-1)r>=0.                                 (4)

Stars denote conjugate transposes. The normal equations in the reference
space remove its tangent gradient. The full actual minimizer has tangent
coefficients h0_tan-B1^(-1)r, proving (4). If specialization introduces
dependencies, first remove them in the actual polynomial space. If new
directions are admitted, use r=P_new G1 h0. Replacing this by only
P_new Delta h0 would lose the old gradient in the new coordinates.

For the auxiliary positive metric Gtheta=G0+theta Delta, let htheta
be its normalized minimizer and Btheta its tangent block. Differentiating
the normal equations and the optimized quadratic form gives

    E'(theta)=htheta* Delta htheta,
    E''(theta)=-2(P Delta htheta)* Btheta^(-1)(P Delta htheta).

Thus S in (4) is the integral of twice the displayed nonnegative
quadratic expression against (1-theta) on [0,1]. This interpolation
is between metrics, not between original integers. Concavity does not
remove the initial signed cost delta.

## Complete returns and growing supports

Fix the profile space selected at a final cut N. When a complete block
B of source terms is appended to F, let h and hnew be the successive
minimizers in that same space. Direct expansion and stationarity give

    Enew=Eold+delta_return-S_return,
    delta_return=||hB||^2+2 Re<hF,hB>,
    S_return=||hnew-h||^2+||(hnew-h)(F+B)||^2.            (5)

All shallow states and all product terms beyond the source cut remain.
Equation (5) is the block form of
[[theory/g1_tower/L3720_affine_carry_cycle_corrections/source_transport|the signed prefix balance]].
Apply it separately to the reference and actual Grams in (4). Their
energy difference D=E0-E1 has increment

    Dnew-Dold=(delta0_return-delta1_return)
                          -(S0_return-S1_return).      (6)

The exact replay fixes one original source and its final profile space
while appending full return groups. At n=9,N=11, D is positive at
cut 3, negative at cut 7, and smaller again at cut 11. At n=123,N=12
it changes sign twice and ends positive. At n=27,N=60 it starts
positive and ends negative. At n=65535,N=23 the actual and reference
center minima agree at every tested return cut. These comparisons use
final-cut profiles even at earlier cuts; they do not date a smaller
prefix's first collision. No tested source has the all-late H1 property.

Separating all pair centers does not repair monotone specialization:
source 9 still has E1>E0 in that space. Joining all available
five-state odd carry-cycle vertices and repeated-difference monomials
gives a larger space. Remove true profile dependencies by exact sparse
elimination. At n=9,N=11 it has 16 tangent profiles and minimum

    1005150962264163315816280/103324848999856148988039.

The complete time-positive gradient further gives energy strictly
between 9.159 and 9.16. If A=I+M_F^*M_F and r=P_(t>0)Ah, then

    hnew=h-(||r||^2/<r,Ar>)r,
    Enew=Eold-||r||^4/<r,Ar>.                           (7)

The projection removes the entire time-zero row. Profile stationarity
means <r,R_t>=0, not that r vanishes at every monomial in R_t.
Formula (7) charges both complete norms and includes the old gradient
in newly reached directions.

Joining carry and repeated-difference directions and then taking (7)
also gives energy in (18.6652,18.6653) at source 65535,N=23 and
in (47.7007,47.7008) at source 27,N=60. Their full products end at
times 49 and 172 respectively. These are Laurent spatial corrections
with h_0=1. The source-65535 cut includes a depth-16 run, six following
halvings and the next odd state. The exact multipliers are reconstructed
from the retained inputs and normal equations, with every coefficient
included in both norms. Positive signed and quinary control cycles
retain their periodic multipliers of complete energy 2+2p.

## Remaining compensation

In the center space, (2) of the proof gives E0 of order at least N.
A bounded actual energy would require S-delta>=E0-C(n), not merely
a positive local saving. In an enlarged space one must recompute E0;
the center-space floor does not carry over. The same signed identity
still holds. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|whole-source sketch]]
needs this compensation on cofinal cuts of one actual H1 source, at
least strongly enough that E1=o(sqrt(J_n,3(N))). That input is unknown.

For a fixed finite parity word and fixed finite lifted family, only
finitely many equations An+B=0 can identify distinct labels. Its parity
cylinder contains infinitely many positive integers, so all nontrivial
exceptional equations can be avoided simultaneously. This explains
the limit of a finite-word-only estimate. It does not exclude a growing
family adapted to one fixed integer at all levels. The source circuits
of [[theory/g1_tower/L3722_source_circuit_corrections/_index|L3722]]
give a tested way to enlarge such a family; their cumulative compensation
remains open.
