---
name: theory/g1_tower/L10556_normalized_geometric_grid_inverse/_proof
desc: "A normalized geometric-grid polynomial gives a uniformly priced real right inverse."
tags: []
sources: []
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:35:00Z
---

# theory/g1_tower/L10556_normalized_geometric_grid_inverse/_proof

***

Put u=2^(13/10)/a<1. Every embedding has |sigma(q)|=u. No node
has modulus beta: u^-k=beta would imply
 a^[10(k-1)]=2^[13k-10]. An odd prime divisor of a forces k=1,
contradicting the two-valuation. In particular P_r(beta) is nonzero.

The triangle inequality and reverse triangle inequality give

    sum_j|sigma(H_r,j)|
      <= product_{k=1-r}^r (1+u^-k)/|beta-u^-k|.

For positive k, the factors are1+O_a(u^k) after a fixed finite initial
segment, so their product is bounded independently of r. For k=-j<0,
extract beta^-1 from

    (1+u^j)/(beta-u^j)
      =beta^-1(1+u^j)/(1-u^j/beta).

The remaining product converges. The k=0 factor is a fixed constant.
Thus the embedding coefficient sums are bounded by C_a beta^{-(r-1)}.
The inverse twenty-point Fourier transform recovers power-basis
coefficients from the conjugates. Its norm is a fixed field constant;
summing first over polynomial coefficients avoids any degree-dependent
factor. Fixed-field multiplication by v costs another fixed constant.

The polynomial H_r v vanishes at every graph node and equals v at beta,
so it is a field solution including the A coordinate of the mixed graph.
Its arithmetic denominator P_r(beta) is NOT discarded. The real inverse
bound alone gives no integral polynomial or source-lattice inclusion.

The finite tests at a3 and5, r2,5,10 reconstruct the rational field
polynomial, check every zero and the value one exactly, and measure its
complete coefficient norm. The convergent-product argument, not those
six values, proves the uniform statement.
