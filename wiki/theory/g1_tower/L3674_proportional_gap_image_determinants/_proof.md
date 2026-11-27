---
name: theory/g1_tower/L3674_proportional_gap_image_determinants/_proof
desc: Seven-column integer matrices determine the exact source image, kernel volumes and maximal
  leading-divisor filter. Proof and scope.
tags: []
sources: []
created: '2026-10-27T19:00:00Z'
updated: '2026-10-27T19:00:00Z'
---

# theory/g1_tower/L3674_proportional_gap_image_determinants/_proof

***

The full field-source map is onto $F^3$. In particular one may set
$A_U(1)$ to any rational value, so that the five descent conditions
hold, and independently prescribe the rational combined constant
source. Clearing rational denominators supplies two independent
integral outputs. Thus $G_5,G_6,G_7$ have the stated ranks.

For a full-rank integer $n$-by-$j$ matrix $G$, the Euclidean
covolume of $\ker_{\mathbb Z}G$ is
$\sqrt{\det(G^TG)}/[\mathbb Z^j:\operatorname{row}_{\mathbb Z}G]$.
To see the index factor, extend a basis of the saturated kernel to
a unimodular basis of $\mathbb Z^n$. The quotient projects to a
lattice in the orthogonal complement with reciprocal kernel
covolume. The map from that complement to $\mathbb R^j$ has
Jacobian $\sqrt{\det(G^TG)}$. Its image is the row lattice of
$G$, of covolume equal to the displayed index. Multiplication gives
the formula. Applying it to $G_5,G_7$ proves the two kernel identities.

Projection of the row lattice of $G_7$ onto its first five coordinates
has image the row lattice of $G_5$ and kernel $I$ in the last two
coordinates. The resulting exact sequence of full-rank integer
lattices gives $i_7=i_5\det I$. With $G_6$ the same argument gives
$i_6=i_5l$.

Write $P_S$ for orthogonal projection onto the real kernel of $G_5$.
The Schur complement yields
$\|P_S\ell\|^2=\Delta_6/\Delta_5$. On this 55-dimensional
space the squared metric of $E_p$ is the rank-one perturbation
$2^{2p}\mathrm{Id}+(P_S\ell)(P_S\ell)^T$.
Its determinant is $2^{108p}(2^{2p}+\Delta_6/\Delta_5)$.
Multiplying by $\operatorname{covol}(S)^2$ proves the last identity.
No input reduction or assumed shortest basis enters these identities.

Finally, the image of the map $I\to\mathbb Z/l\mathbb Z$ given
by $c_0$ has order $l/\gcd(l,\{c_0:Q\in I\})=l/c_I$.
Its kernel is $B^{\max}$. If $Q(M)=0$ at an integer, then
$c_0=-Mc_1$, so $l\mid c_0$. A vector outside $B^{\max}$ has
no integer root, including after division by its complete content.
This is maximal only among filters using a universal divisor of
the leading coefficient. No optimality among all nonvanishing tests
is asserted.
