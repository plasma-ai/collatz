---
name: theory/g1_tower/L12558_normal_quadratic_square_transport/_proof
title: Bare quadratic squares preserve normal contact and source cost
desc: |
  Degree caps, contact, complete source evaluation and each coefficient norm are transported directly by squaring.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Bare quadratic squares preserve normal contact and source cost

***

Let F be an integer-coefficient formal series and m>=2. Set
N=2m-2 and let A=P0+P1 X+P2 X^2 be an integral normal form with
deg P0<=m-1 and deg P1,P2<=m-2. Put Q=A^2 and n=2m-1.

The X-degree of Q is at most four. Its constant coefficient has degree
at most 2m-2=n-1. Every positive-X coefficient has at least one factor
from P1 or P2, so has degree at most 2m-3=n-2. Moreover

    A(z,F)=O(z^(2m-2)) implies Q(z,F)=O(z^(4m-4))
                                      =O(z^(2n-2)).

For the full weighted norm at any positive rho, the triangle inequality
for every coefficient of A^2 gives ||Q||_w<=||A||_w^2. The same argument
at weight one gives the separate unweighted inequality. No converse
between these two norms is asserted.

At rho=2/3 and a fixed integer source C, the complete cleared integers are

    I_A=3^(m-1)A(rho,-C),
    I_Q=3^(n-1)Q(rho,-C)=I_A^2.

Thus nonzero source escape for A gives positive source evaluation for Q.
If 2^(2m-2) divides I_A, its square has exactly the required divisibility
2^(2n-2), with possibly more valuation. There is no extra source factor,
scalar denominator or ternary multiplier. If ||A||_w<=2^(eta*m+o(m)),
then ||Q||_w<=2^(eta*n+o(n)); the output exponent is unchanged because
n=2m-1. The constant C remains the same.

No initial coefficient gap is needed. A prescribed odd anchor, native
unweighted price, or source-specific selection of A does not follow.
The normal integer source identity and consumer are reconstructed in
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/source_chain|the complete source chain]]. The held statement is author-recorded; it is conditional on
having the input A and cannot create its missing source escape.
