---
name: theory/g1_tower/L3713_mellin_haar_energy_separation/_proof
title: A complete smooth-phase estimate and its arithmetic cost
desc: Reciprocal-square summability bounds Mellin energy, while full Haar moments obstruct spatial repairs and Hilbert determinants refute the changed consumer.
tags: []
sources: []
created: 2026-10-27T02:54:52Z
updated: 2026-10-27T02:54:52Z
---

# A complete smooth-phase estimate and its arithmetic cost

The argument uses the untwisted source and identity (1) in
[[theory/g1_tower/L3712_shared_character_consumers/_proof|the character proof]].
It is author-recorded and has not been independently reviewed.

## The full Mellin norm

For real tau put chi_tau(q)=q^(i tau). Every such phase has modulus one.
Time Parseval for h=1-s gives exactly

    E_(N,mu)=4+sum_(t<N-1, x_t odd)
        integral |exp(i tau log(1+c/(a x_t)))-1|^2 dmu.

The four charges ||h||^2=2 and both endpoint rows of hU_N.
For both toll signs and x>=1,

    |log(1+c/(a x))| <= 1/((a-1)x),
    |exp(i v)-1| <= |v|.

For c=1 use log(1+z)<=z. For c=-1 integrate 1/(1-z) to bound
`-log(1-1/(a x))<=1/(a x-1)<=1/((a-1)x)`.
Distinct positive integer states imply
`sum 1/x_t^2<=sum_(k>=1)1/k^2<=2`. Integration proves the claimed
bound `4+2V/(a-1)^2`, uniformly on the same source. This uses actual
integer distinctness but neither H1 nor a ternary-only property.

## The spatial-only Haar repair fails

At the r=r_N odd steps define q_t=1+c/(a x_t). Distinct x_t give
distinct q_t. They all lie on the same side of one, so no two are
inverses. In full character Haar measure the time-integrated weight is

    w_N=4+2r-sum_t(chi(q_t)+chi(q_t)^(-1)).

It is at least four. Character orthogonality gives

    integral w_N=4+2r,
    integral (w_N-(4+2r))^2=2r.

Higher multiplicative relations among the q_t are allowed. Chebyshev
implies `Pr(w_N<r+4)<=2/r`. Since w_N>=4, for r>2,

    integral log w_N >= (1-2/r)log(r+4)+(2/r)log 4.

For any spatial b with nonnegative logarithmic mean, Jensen yields

    log integral |b|^2 w_N
      >=2 integral log|b|+integral log w_N.

Exponentiating proves the stated lower bound. If the energy is infinite,
the inequality is automatic. A nonrepeating positive integer orbit has
infinitely many odd steps, so r_N tends to infinity. The bound allows
arbitrary growing spatial support, but does not cover a multiplier with
growing time dependence. A Laurent constant coefficient equal to one
would not alone imply the logarithmic normalization used here.

For the uniform interval [-T,T], a nontrivial rational character has mean
`sin(T log q)/(T log q)`, tending to zero as T tends to infinity. Thus
for each fixed N the full Mellin quadratic energy tends to `4+2r_N`.
The smooth bound cannot be changed into a Haar bound by interchanging
the two limits. No assertion about logarithmic equidistribution is used.

## Why the integer consumer does not survive

Take f_t(tau)=(t+1)^(i tau), using positive integer character arguments.
For t>=1,

    |f_t-f_(t-1)| <= |tau| log(1+1/t) <= |tau|/t.

The factor 1-s therefore gives uniformly bounded complete energy for
every mu with finite second moment. Nevertheless each leading Hankel
determinant P_N(tau) is a nonzero analytic Dirichlet polynomial. At
tau=i, its matrix is `[1/(j+k+1)]_(0<=j,k<N)`. This is positive
definite because its quadratic form on a nonzero real vector v is

    integral_0^1 (sum_(j<N) v_j z^j)^2 dz > 0.

Thus no determinant vanishes identically, so no rationality conclusion
over the rational-character field is possible. This is a countermodel
to transferring the arithmetic consumer to a smooth parameter measure,
not an actual Collatz orbit or a counterexample to L527.

The failure admits a quantitative form. On a fixed [-T,T], put
g=(1-s)f. Then g_0=1 and |g_t|<=T/t. For the matrices in the
[[theory/g1_tower/L3710_depth_multiplier_criterion/_proof|filtered-Hankel lemma]],

    ||H_g||_F=O((1+T)sqrt(log(2N))),
    ||T_g||_F=O((1+T)sqrt(N)),
    ||T_(1-s)||_F<=sqrt(2N),  ||H_(1-s)||_F<=sqrt(3).

The rank-one term is O(1+T). Identity (1) of that lemma and nuclear
norm arithmetic--geometric mean imply, pointwise in the interval,

    |P_N(tau)|^(1/N) <= C(1+T)sqrt(log(2N)/N).

The nonzero analytic determinant has only isolated zeros on the compact
real interval, with integrable logarithm. Its normalized interval mean
therefore satisfies

    (1/N) integral log|P_N|
       <= log(C(1+T))+(log log(2N)-log N)/2 -> -infinity.

Even a lower bound -C_0 N for all these nonzero integer-character
determinants is false on a fixed nontrivial finite interval. Mixing
smooth measures with finite second moment preserves the bounded-energy
counterexample and does not restore the consumer. An arithmetic lower
bound restricted to actual H1 sources is not supplied by this result.
