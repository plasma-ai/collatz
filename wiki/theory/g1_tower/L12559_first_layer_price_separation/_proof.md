---
name: theory/g1_tower/L12559_first_layer_price_separation/_proof
desc: |
  An exact family separates the first nonzero binary source class from unrestricted source escape in the whole normal quadratic lattice.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:50:29Z
---

# theory/g1_tower/L12559_first_layer_price_separation/_proof

***

## Entire-lattice character

A literal first deposit is 2^r-1 with r>=1; all later complete deposits
are multiples of 2^r. Thus F=z^a modulo 2 and ord_z F=a. Write
A(z,F)=z^N G(z). Evaluation converges in Z_2 and gives

    I(A)/2^N = 3^(m-1-N)G(2/3) = [z^N]A(z,F)  (mod 2).

The P0 term has degree below N. The P1 index N-a>=m-1 exceeds its
cap. Since F^2=z^(2a) modulo 2, the character on the ENTIRE lattice is

    I(A)/2^N = [z^(N-2a)]P2  (mod 2).

Here 0<=N-2a<=m-2. The monomial z^(N-2a)X^2 is normal and its
source value has valuation N. Consequently the image minimum is N.
Every first-class form has an odd coefficient at that position, so
its full norm is at least rho^(N-2a); the monomial attains equality.

## Unrestricted escape

Every nonzero normal form has a nonzero P1 or P2: otherwise P0 alone
would have order at least N and degree at most m-1<N. Its norm is
therefore at least rho^(m-2). The monomial z^(m-2)X^2 has contact
m-2+2a>=N, nonzero source value, and this exact norm.
Division of the two minima gives the stated ratio.

No arbitrary basis estimate is used. The source is fixed within each
instance, but a cannot grow cofinally along one fixed word.
[[theory/g1_tower/L12563_selected_regeneration_certificates/_index|The finite certificates]]
also exhibit a complete three-deposit prefix at m=33 for which the
first class exceeds (4/3)^m while a later layer costs less than one,
including an affine substitution that prepends an even step.
