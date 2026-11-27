---
name: theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/product_interpolation
desc: "Gaussian-binomial clearing proves full product divisibility before specialization."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/product_interpolation

***

Throughout, a is 3 or 5, F=Q(t), t^20=2, O=Z[t], alpha=log2(a),
q=t^26/a, z0=t^295/a^11, z1=t^275/a^10=beta z0, beta=a/2.
Take an integer h>=6 and set m=floor(18h/5), D=floor(h/6),
delta=-D,...,D+1.
The actual safe sources (A_delta,B0_delta,B1_delta), their weights
W_delta=2^(X_delta-Xmin) repeated twenty times, and their full integral
image N are those of L3693/L3695. In particular Xmin=(187/25)alpha h^2+O(h).
The five fixed rational descent equations on A define K5 of dimension15.
Identify Q with {source in N: A in K5}, always with the least weighted
Euclidean norm over its real input lifts. Its A-null lattice Q0 is identified
with T={(b0,b1):(0,b0,b1) in N}; P=Q/Q0 has its induced quotient metric.
O_dual denotes the trace dual of O, whereas Q_dual uses this Euclidean metric.
Theta(z)=sum_(j>=0)q^binom(j,2) z^j.

The source construction and all finite tests retain both multipliers.
Changing eta reverses the final affine C, without changing these source
lattices. These auxiliary conclusions do not exclude the bounded-depth
control cycles or prove a fixed-tape exclusion. Only the conditional integer
consumer uses the same original positive integer bank at every prefix.

Use F_k,c_k,U_k and their compressed representatives from the [mixed-graph proof](_proof.md).

Put r=h-D and take any consecutive arithmetic subgrid

    K={k0,k0+p,...,k0+p(N-1)} subset {1-r,...,r},
    x_j=q^[-(k0+pj)],
    D_K=product_(j=1..N-1)(1-q^(pj)).

Here p and N are positive integers. Let C_K(X),U_K(X) be the degree<N interpolation polynomials at x_j
with the actual shift data c_(k0+pj),U_(k0+pj) of (MC). Write

    NC_K=D_K C_K(beta), NU_K=D_K U_K(beta),
    F_K=product_(k in K)(1-beta q^k), R=O[1/(2a)].

Then D_K,NC_K,NU_K belong to R, and every actual source row obeys

    D_K B1-NC_K B0-NU_K A belongs to F_K R.             (GP)

All prime-power multiplicities in F_K are included. No assertion about
the converse membership or equality with the actual source lattice is
made.

Proof. The denominator of the jth Lagrange basis polynomial, up to a
Laurent monomial unit, is

    product_(i=1..j)(1-q^(pi))
      product_(i=1..N-1-j)(1-q^(pi)).

Its quotient into D_K is a Gaussian binomial polynomial. Thus D_K
clears all coefficients, and D_K times that basis polynomial is a
Laurent-integral multiple of product_(ell != j)(X-x_ell).
First treat beta as an indeterminate, z1=beta z0, with q,z0 also
indeterminate. The finite source functions are Laurent polynomials
in beta. At beta=x_j the source collision and its exact cutoff range
give B1-c_k B0-U_k A=0. Consequently the polynomial obtained after
interpolation and multiplication by D_K is divisible by the monic
product of all X-x_j, over the Laurent coefficient ring. To handle
negative beta powers, first multiply by a power of beta. The product
has a unit constant coefficient, so beta is invertible modulo it;
removing that power preserves divisibility in the Laurent ring. Monic
division introduces no other denominators. Specialization preserves this
identity even when distinct factors acquire common prime divisors.
The monomial units convert the product of X-x_j into F_K. The safe
scales are units in R, so the actual safe rows obey (GP).

One can replace each c_k,U_k by the compressed representatives of
the mixed-graph proof. Indeed the difference of the representatives is F_k times
an element of R. The cleared jth Lagrange basis already contains every
other factor of F_K. Its contribution to the change is therefore a
multiple of the FULL product, including multiplicities. This proves
(GP) for both compressed coefficients as well.

Separate residue congruences alone would not justify product divisibility.
The displayed identity proves it, but supplies no useful integral-lift height.

The interpolation denominator has a fully visible price. Its integral
numerator is

    Dint_K=product_(j=1..N-1)(a^(pj)-t^(26pj)),

and every ordinary embedding has

    log2 |sigma(Dint_K)|
        =alpha p N(N-1)/2+O(1).                       (DPRICE)

The bound is uniform for p=1,2: |sigma(q)|<1 and the corresponding
infinite products are bounded above and away from zero. Dint_K is a
unit at2 and a. Thus its away-2a norm log is exactly
20alpha pN(N-1)/2+O(1). There may be cancellation with the numerators;
none is silently discarded. The full grid has N=2r,p=1 and leading
per-embedding price 2alpha r^2. The two parity grids share the same
denominator, N=r,p=2, with price alpha r^2. Splitting parity halves
this particular price, while leaving two graph conditions to use.

The exact script grid_interpolation.py checks (GP) on every source
window for a3,h12 and a5,h6, for the original and compressed full grid
and for both compressed parity grids. It also computes the exact
denominator lattice of the two evaluated rational coefficients. The
norm log of that lattice at a3,h12 is5906.871 for the original full
grid,5940.854 for its compressed version, and2799.453/2830.787 for the
two compressed parity grids. The corresponding complete factorial
prices are6014.925 and2847.632. These are finite exact index
calculations, not a cofinal assertion that cancellation is impossible.
The source-sensitive repair gives much smaller numerator heights but
does not itself supply a uniform Q55 bound.
