---
name: theory/models_computation/moving_height_blocks/L12161_native_survivor_prefactor/_proof
desc: |
  Exact argument and scoped mathematical limitations.
tags: []
sources: []
created: 2026-10-29T05:45:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/moving_height_blocks/L12161_native_survivor_prefactor/_proof

***

Let B be the accelerated odd moving-height block, ending when cumulative
valuation first exceeds h=floor(log2 x), or at 1. Let N_1(h) count odd
sources in [2^h,2^(h+1)) with B(x)>=x, and let W_0=2^(h-1).

For h>=1,

    N_1(h)/W_0 < (12/sqrt(h)) * 2^(-Ih),
    I=1-H_b(1/log2(3)).                                (P)

This is an upper bound, not a matching asymptotic. It suffices to rule out
an asymptotically positive constant for 2^(Ih)N_1/W_0.

Proof. Write n=h-1 and K=1+Bin(n,1/2) for the exact native first h parity
count. The source/carry estimate C/(3^t x)<1/2 and t<=K+1 imply that
first survival requires

    K-1 > p h+2p-3 = np-3(1-p), p=1/log2(3).

Put theta=log2(p/(1-p)), c_u=log2(2(1-p)); then c_u+p*theta=I. For each b,

    Pr_(1/2)(Bin(n)=b)
      = Pr_p(Bin(n)=b) * 2^(-I n) * 2^(-theta(b-np)).

The uniform binomial atom bound Pr_p(Bin(n)=b)<=2/sqrt(n+1) follows,
for n>=1, from Fourier inversion and

    |1-p+p exp(it)|^n <= exp(-2n p(1-p)t^2/pi^2), |t|<=pi.

Indeed integrating the Gaussian bounds each atom by
sqrt(pi)/(2sqrt(2n p(1-p)))<=2/sqrt(n+1), since 5/8<p<2/3 and pi<22/7.
Summing the geometric tail beyond np-d, d=3(1-p), gives the constant

    2 * 2^I * 2^(theta*d)/(1-2^-theta).

Here theta<1, d<9/8, 2^(9/8)<9/4, 2^I<16/15 and
1/(1-2^-theta)<5/2. Their product is <12. The elementary h=1 case
is immediate. This proves (P). It holds for the minus-sign control with
an even stronger survival threshold; it supplies no native later-block law.

A nearly flat factor on finitely many heights does not contradict this upper bound.

The two native facts used above have elementary proofs. A shortcut parity
prefix fixes one residue modulo its length's power of two; choosing the
next input lift selects either next parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus the forced initial odd
bit leaves exactly the stated binomial count. At each proper odd prefix
the cumulative valuation A_i is at most h. Consequently the full carry
satisfies C/(3^t*x)=sum_{i=0}^{t-1}2^A_i/(3^(i+1)*x)<1/2. A surviving
block has not hit 1. After the first h shortcut bits there is at most one
additional odd edge before the clock crossing, so t<=K+1. Since A>=h+1,
survival implies 2^(h+1)<3^(K+2)/2 and the displayed threshold for K.

The constant 2^I<16/15 can be checked without a decimal logarithm:
3^79>2^125 gives p<79/125, and
125^1000>2^949*79^632*46^368 gives H_b(79/125)>949/1000.
Binary entropy decreases above 1/2, so I<51/1000<1/16. Finally
16^16>2*15^16 gives 2^(1/16)<16/15. The other numerical constant
2^(9/8)<9/4 follows from 2^9*4^8<9^8. These exact integer comparisons
are replayed by the shared evidence. The binomial atom argument is a
written proof, not an inference from a finite grid.


**Verification record.** Complete author argument with exact finite replay, without independent review. All unproved population comparisons remain explicitly open.
