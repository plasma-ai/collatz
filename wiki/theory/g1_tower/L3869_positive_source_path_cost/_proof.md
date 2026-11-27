---
name: theory/g1_tower/L3869_positive_source_path_cost/_proof
desc: Distinct binary clocks and multiplier phases give an exact cofactor telescope; a gcd divisibility proves height monotonicity.
tags: []
sources: []
created: 2026-10-28T05:10:46Z
updated: 2026-10-28T05:10:46Z
---

# theory/g1_tower/L3869_positive_source_path_cost/_proof

## One fully normalized comparison

For a proper set A, the identity s_A=z-sum_(i not in A)t_i and the
distinct binary clocks give v2(s_A)=b_A. For the full set it is K.
The q valuation of s_A is its least included q phase, counting the source;
the least phase is unique. A group G has its own least binary clock and
least q phase. Its q phase differs from the source subtotal's least phase,
since the supports are disjoint and all original phases are distinct.

Put B=A union G. The binary part of the comparison gcd is 2^b_A.
Its q part is the least of the two q phases, which is also v_q(s_B).
Its outside part is g=gcd(U_A,C_G). It also divides U_B: reduction modulo
any outside prime shows that the gcd of any two coordinates equals the
gcd of all three. After division by this complete gcd the primitive
height, since all additions are positive, is

    H_edge=2^(b_B-b_A)*U_B/g.

The primitive outside parts are U_A/g, C_G/g and U_B/g. Therefore

    R_edge=2^(b_B-b_A)*g^2/(U_A*C_G).                       (1)

Each inverse outside multiplier (U_A/g)*(C_G/g) is a positive integer.
The binary exponents telescope from b_empty=0 to b_all=K along every
ordered partition, giving product R=2^K/F_path.

The original row is primitive, its height is z=2^K Z, and its outside
product is C_0*C_1*...*C_m*Z. Its Phi is K-L. Subtracting
sum Phi_edge=K-log2 F_path proves D_path=log2 F_path-L.

## Exact finite minimization

The following recurrence minimizes F over all ordered partitions of a
subset B, with its source subtotal always retained:

    F(empty)=1,
    F(B)=min_(A proper subset B)
          F(A)*U_A*C_(B minus A)/gcd(U_A,C_(B minus A))^2.

Every path has a unique final group B minus A, so induction on |B| proves
the recurrence. All comparisons are positive integers. For a rational
height weight epsilon=a/b>=0 it can instead minimize
F_path^b*(product H_edge)^a by inserting H_edge^a into the corresponding
integer edge factor. This is a finite algorithm, not a useful H1 bound.

## Positive splitting cannot reduce total height

For arbitrary positive integers t,g,h, put s=t+g and z=t+g+h. Let
g_0=gcd(t,g+h), g_1=gcd(t,g), g_2=gcd(s,h). The direct primitive height
is z/g_0, while the two split heights multiply to (s/g_1)*(z/g_2).
Their ratio is

    s*g_0/(g_1*g_2)>=1.                                  (2)

Indeed lcm(g_1,g_2) divides s, and gcd(g_1,g_2) divides g_0. Their
product g_1*g_2 consequently divides s*g_0, so (2) is a positive integer.
Any ordered partition is obtained from the direct group by repeated
positive splitting. Thus its height product cannot be smaller.

If the direct path also maximizes sum Phi, it has both smallest S and
smallest D=Phi_original-sum Phi. It therefore minimizes epsilon*S+D for
every epsilon>=0. Nonnegative per-comparison constant charges only reinforce
that dominance because the direct path has one comparison.

## Scope and control maps

This result does not use orbit integrality beyond the ordinary positive
integer row. To use it in an infinite argument, every such row must come
from the same original integer, and its claimed H1 normalization must be
proved separately. No estimate of F or of the height product follows merely
from the row's existence or from a small number of groups.

For multiplier five the positive-row algebra is unchanged with q=5; the
source chart retains its congruence modulo three. For negative tolls,
source subtotals can stay positive but a comparison's largest coordinate
is the preceding subtotal, not the new one. Formula (1) and the positive
splitting theorem are not asserted for that sign. The finite control checker
retains the changed maximum and validates its signed formula against the
full primitive coordinates. Control cycles have comparison counts linear in
their clocks and supply no H1 asymptotic contradiction.
