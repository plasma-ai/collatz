---
name: theory/g1_tower/L11748_parity_coset_transference/_proof
desc: Parity-coset transference gives a complete-metric sufficient condition for prescribed-clock separation.
tags: []
sources: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# theory/g1_tower/L11748_parity_coset_transference/_proof

***

## A Gaussian estimate with constants

For a rank-n Euclidean lattice L define rho_s(x)=exp(-pi||x||^2/s^2)
and sum it over sets. Poisson summation gives, for 0<t<=1,

    rho_(1/t)(L+a)<=t^(-n) rho_1(L).

Indeed its dual Fourier series is bounded by the sum of its nonnegative
absolute values, and rho_t(L^*)<=rho_1(L^*). For ||x||>=sqrt(n),

    rho_1(x)<=exp(-pi(1-t^2)n) rho_(1/t)(x).

Sum this on a shifted lattice and take t=1/sqrt(2pi). It follows that

    rho_1({x in L+a:||x||>=sqrt(n)})<=beta^n rho_1(L),
    beta=sqrt(2pi e) exp(-pi)<0.18.

The same bound holds after scaling. This derivation uses the usual Poisson
summation formula for a Gaussian and does not assume a separate transference
bound. The scaling and tail mechanism also appears in Miller and
Stephens-Davidowitz, [Kissing numbers and transference theorems from generalized tail bounds](https://arxiv.org/html/1802.05708),
Theorem 2.3 and equation (1.1); only the derivation here is used as premise.

## Odd primal vectors and the specified dual coset

Let L=ker(phi mod2), an index-two sublattice of K. Choose 0<Lambda<e_phi
and s=Lambda/sqrt(n). The odd coset of L has no point in the radius-Lambda
ball, so its rho_s mass is at most beta^n rho_s(L). Thus

    sum_(v in K)(-1)^<phi,v> rho_s(v) / rho_s(K)
      >=(1-beta^n)/(1+beta^n)>1/2.

Twisted Poisson summation identifies this ratio with
rho_(1/s)(K^*+phi/2)/rho_(1/s)(K^*). If that coset had no point of norm
at most sqrt(n)/s, the scaled tail bound would make the ratio at most
beta^n<1/2. It therefore has such a point. Multiplication by two gives
d_phi<=2n/Lambda; let Lambda increase to e_phi. Conversely, an odd-phi
v and u in phi+2K^* have an odd integer inner product. Cauchy--Schwarz gives
||v|| ||u||>=1 and proves the lower bound.

## Cyclic-index variant

The same argument also retains the cyclic-index form. If phi:K->Z/NZ
is surjective, L is its kernel and no vector of norm at most Lambda lies
outside L, all N-1 nontrivial cosets have Gaussian mass at most beta^n
rho_s(L). When (N-1)beta^n<=1/3, the real part of the phi-modulated
sum divided by rho_s(K) is at least 1/2. Twisted Poisson summation identifies
it with a nonnegative shifted dual Gaussian mass. The same tail argument
produces u in phi+N K^* with ||u||<=Nn/Lambda (negating the coset
representative if necessary). Conversely, ||u||<1/Lambda forces every
v in K of norm at most Lambda into L: the integer inner product has
absolute value less than one and is congruent to phi(v) modulo N.
Only N=2 is needed for the three-class sufficient condition here.

## Application in the complete pair metric

The vector representing a functional is its Riesz representative in the real
span of the full pair lattice, not the Q-coordinate metric. By
[[theory/g1_tower/L10758_one_flip_contact_border/_index|the complete border argument]], psi maps the lattice
onto F_2^2 after reduction. Hence the three functionals are nonzero modulo 2.
The inequalities just proved show that their odd-coset representatives have
log norms o(kT) if and only if all three dual minima are at least 2^(-o(kT)),
since rank R_k=O(k). Choose a short vector outside each of the three binary
lines. Their psi images span F_2^2, so two have odd determinant.

For any two contacts, with S_i=(Q_iG-R_i)/X^T,

    F_(UV)=(Q_U R_V-Q_V R_U)/X^T=Q_V S_U-Q_U S_V.

This integer polynomial is even and its constant is -2det(psi(U),psi(V)).
To check evenness, modulo 2 write G=(1+X^T)/(1+X), Q=(1+X)Q'. Contact
then gives R=S=Q', so the cross vanishes modulo 2. An odd psi determinant
makes F_(UV)/2 have odd constant, while every positive-degree term at w has
positive two-valuation. Therefore F_(UV)(w)!=0 for either odd multiplier.
The two short pairs separate at the actual fixed clock.

More generally a nonzero psi determinant of two-valuation at most 2k+24
suffices, since v2(w)=2k+25. At the other end, a nonzero coefficient
q_(U,h)r_(V,h-1)-q_(V,h)r_(U,h-1) of a-valuation at most 2k+17 suffices:
v_a(w)=-(2k+18) makes its highest-degree term uniquely least-valued.
These are sufficient tests, not necessary characterizations of separation.

## Finite brackets and the unpaid input

The evidence uses the dual Gram matrix (B B^t)^(-1) of a COMPLETE full-pair
basis. Exact rational Gram--Schmidt bounds every nonzero dual vector below;
nearest-plane reduction bounds each specified coset above and verifies its
congruences by exact pairings. Certified lower bounds are 2^(-9),2^(-32)
at T=255,1023. Approximate logarithms of upper bounds are respectively
(-4.818,-4.615,-4.816) and (-26.910,-26.965,-26.795). These are brackets,
not computed minima. No cofinal lower estimate for these cosets is proved.
