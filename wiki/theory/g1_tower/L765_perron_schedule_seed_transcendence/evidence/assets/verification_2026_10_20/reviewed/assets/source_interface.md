[cut]

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_index|L765]]
uses Theorem 1 of Corvaja and Zannier, *S-unit points on analytic
hypersurfaces*, Ann. Sci. ENS (4) 38 (2005), 76–92,
DOI [10.1016/j.ansens.2004.09.003](https://doi.org/10.1016/j.ansens.2004.09.003).

[cut]

## Input and output actually used

Let K be a number field, nu a fixed place, and S a finite set of places
containing the archimedean places. Let f be an algebraic-coefficient power
series convergent near zero in C_nu^n, and beta_k in (K^*)^n tend to
zero there, with f(beta_k) in K. The four source conditions and their
checks in L765 are:

| Source condition | Check on beta_k=T^k alpha |
| --- | --- |
| For each coordinate, h_S(beta)+h_S(beta^{-1})=o(h(beta)) | The coordinates are exact S-units and their heights tend to infinity. |
| Sum of coordinate heights is O(-log max local coordinate norm) | Both scales have order rho^k, by positive Perron projections of the exponent columns. |
| h_S(f(beta_k))=o(h(beta_k)) | The additive functional equations give S-integer values; the projective point height tends to infinity. |
| h(f(beta_k))=O(h(beta_k)) | The finite additive sum has height O(rho^k); the ratio of coordinates 2 and 1 gives projective height bounded below by a positive multiple of rho^k. |

Here h(beta_k) in the last two rows is the projective height of the n
coordinates, not the sum of their heights and not automatically the
height obtained by adjoining 1. This distinction is resolved explicitly
in the proof. The normalized absolute value above 2 differs from the
usual 2-adic absolute value by a fixed positive power; all comparisons
survive that normalization.

The output is a finite cover by cosets of connected algebraic subgroups
of G_m^n, with f polynomial on each coset, in the formal as well as the
local analytic sense. L765 proves directly that every proper coset meets
its orbit only finitely. The remaining coset is the whole torus, where
polynomiality contradicts the support proof.

[cut]

- Proposition 1 and Lemma 1 describe torus parametrizations and the finite
  classes of monomials with equal restrictions; they make power-series
  restriction meaningful. Their real convex-cone argument concerns the
  exponent lattice, not the choice of completion for analytic values.
- Lemma 2 on page 86 is an imported consequence of the Subspace Theorem,
  identified there as Theorem 4 of Corvaja–Zannier (2002), *Some new
  applications of the Subspace Theorem*, Compositio Math. 131, 319–340.
  It is explicitly stated for the chosen place nu in S. This external
  arithmetic theorem is used as a published input, not re-proved here.
- Lemma 3, pages 86–87, is the S-unit-equation input. Its proof reduces
  to Evertse's theorem as stated in Nishioka, *Algebraic independence by
  Mahler's method and S-unit equations*, Compositio Math. 92 (1994),
  87–110, page 91. That underlying theorem
  has not been independently re-derived in this argument.
- The proof of Theorem 1 truncates f, bounds the tail in equation (3.1),
  and uses Lemma 2 to obtain one of finitely many polynomial agreements
  along subsequences. At a nonarchimedean place the ultrametric bound
  implies the displayed ordinary sum bound, so this step is already
  valid in the source's stated arbitrary-place setting.
- Proposition 3, pages 88–91, supplies the finite coset cover for the
  resulting zero series. Its proof uses the same truncation argument,
  Lemmas 2 and 3, and restriction to proper cosets until dimension
  decreases. Its final uniformity assertion invokes Theorem 2, but
  uniformity of the possible tori is not part of the conclusion used here.

[cut]

The page-88 proof includes a reciprocal mismatch in the exponent of one
height comparison following its constant C_6. The needed comparison uses
1/C_6 instead of C_6, which still gives a positive constant. In this
application the near-S-unit check for every nonconstant monomial is
stronger: its outside-S height is identically zero, and its ordinary
height grows. No numerical value of that printed constant is used.

[cut]

L765 supplies linear independence of the two values with 1. It does not
assert algebraic independence of those two values, unrestricted
nonvanishing for C_2-coefficient series, or the full AF lifting theorem.
Those stronger conclusions are unnecessary for its seed-transcendence
corollary.

[cut]
