---
name: theory/g1_tower/L12392_nested_value_class_duality/_proof
desc: Full value classes nest across grades and have an exact odd-dual extension phase.
tags: []
sources: []
created: 2026-10-29T21:26:42Z
updated: 2026-10-29T21:26:42Z
---

# theory/g1_tower/L12392_nested_value_class_duality/_proof

***

Fix N, an upper grade G, an ordinary integer C, and an integer coefficient weight w_c>0. For n<=G, pad every coefficient pair to the SAME 2G+1 slots and set

    Phi_G(Q,R) = (w_c coeff_G(Q,R), a_G, b_G),
    (a_G,b_G) = 3^G(Q(2/3),R(2/3)),
    f_G(Q,R) = a_G C+b_G.

The map is injective. Relative to the contact's own grade n, its image is multiplied by 3^(G-n); dividing by the COMPLETE image gcd leaves the same primitive original price. Do not compare different weights or ambient grades when claiming norm monotonicity.

For a fixed absolute t with a nonempty class define

    A_(n,t) = {Phi_G(U): U in K(n,N),
                         f_G(U) = 2^t mod 2^(t+1)},
    Gamma_(n,t) = {Phi_G(U): U in K(n,N),
                             f_G(U) = 0 mod 2^(t+1)}.

Then A_(n,t)=tau_n+Gamma_(n,t), 2tau_n lies in Gamma_(n,t), and tau_n does not. These are the entire classes, including every odd multiplier of the value ideal. Since K(n,N) is a sublattice of K(n+1,N),

    A_(n,t) subset A_(n+1,t),
    lambda_(n+1,t) <= lambda_(n,t),                  (11)

where lambda is the minimum Euclidean norm in the declared joint embedding. Write f_G(K(n,N))=delta_n Z and nu_n=v2(delta_n); the nonempty class ensures delta_n is nonzero. In particular, a zero drop nu_n-nu_(n+1) does not prevent cost improvement. This statement needs no H1 assumption.

At a fixed grade set A_h=A_(n,nu_n+h). The doubling observation is exact: doubling any member of A_h gives a member of A_(h+1), so lambda_(h+1)<=2lambda_h. Thus nu+h-log2(lambda_h) is nondecreasing in h, and its maximum over a finite new binary window is at the final layer. This does not select a feasible layer under a fixed absolute allowance and does not make primitive original price monotone; the complete image gcd changes with the selected contact.

## Odd dual and extension phase

Write V_n=span_R Gamma_(n,t). In this section mu denotes the ODD DUAL minimum, as distinct from the primal minimum. Define

    O_(n,t) = {w in Gamma_(n,t)^* subset V_n:
                   <w,tau_n> in Z+1/2},
    mu_(n,t) = min_(w in O_(n,t)) ||w||.

Orthogonally project any member of O_(n+1,t) to V_n. Its pairing with every old lattice vector remains integral. Also tau_n-tau_(n+1) lies in Gamma_(n+1,t), so its pairing with tau_n remains half-integral. The projection therefore belongs to O_(n,t), and projection cannot increase norm. Hence

    mu_(n+1,t) >= mu_(n,t),
    lambda_(n,t) mu_(n,t) >= 1/2.                    (12)

The latter inequality is Cauchy: every primal/odd-dual pair has a nonzero half-integral pairing. No analytic transference estimate is used here.

There is an exact description of the missing quantitative growth. The common embedding gives

    Gamma_old = Gamma_new intersect V_old.

Indeed, the old space is precisely the lower-degree subspace of the contact space; the same f_G congruence defines both difference lattices. Thus Gamma_old is primitive in Gamma_new and its basis extends to a basis of Gamma_new. Write the extended basis Gram matrix as

    [ A  B ]
    [ B' D ],       S = D-B' A^(-1) B.

Let m and j be the integer dual evaluations on the old and added basis vectors. Write tau_old in old-basis coordinates alpha. The odd condition is <m,alpha> in Z+1/2. When no directions are added, the second term below is absent. Otherwise S is positive definite. Block inversion gives the exact full minimum

    mu_new^2 = min_(m integral, <m,alpha> half-integral)
                [ m' A^(-1)m + min_(j integral)
                    (j-B' A^(-1)m)' S^(-1)(j-B' A^(-1)m) ].               (13)

The first term is the squared old projection. The second is the additional integer phase forced by the new directions. A lower bound on this expression must cover EVERY odd m and every integral extension j; one chosen short dual or one difficult old minimizer is insufficient. Formula (13) marks a specific arithmetic input, rather than replacing it by rank.

A quantitative increase from inclusion or rank alone is false. Take Gamma_old=2Z e1, tau=e1. Its primal minimum is 1 and odd-dual squared minimum is 1/4. Extending orthogonally to 2Z e1+Z e2 changes neither minimum. The coupled extension 2Z e1+Z(e1+e2) has odd-dual squared minimum 1/2: (13) reads m^2/4+(j-m/2)^2 with odd m. Both terms are at least 1/4, attained at m=1,j=0 or 1. Its primal minimum is still 1. These are generic lattice controls, not counterexamples to an H1-conditioned growth estimate.

The fixed-integer ceiling remains a consumer. In this particular joint embedding the ambient vector e_C=(0,...,0,C,1) satisfies <e_C,Phi_G(U)>=f_G(U). Therefore

    projection_(V_n)(e_C)/2^(t+1) belongs to O_(n,t),
    mu_(n,t) <= sqrt(C^2+1)/2^(t+1),
    lambda_(n,t) >= 2^t/sqrt(C^2+1).                (14)

These follow directly from the congruence and Cauchy. They explain why monotonicity alone cannot contradict a fixed source. They do NOT rule out proving an incompatible bound from the additional hypothetical H1 assumptions; that is still the intended contradiction route.
