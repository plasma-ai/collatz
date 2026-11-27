---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/source_covariance
desc: Source-indexed dilation covariance permits nonconstant corrections; exact nonlinear, Fourier-carrier and core-ratio tests identify the inputs those alternatives still lack.
tags: []
sources: []
created: 2026-10-28T13:08:06Z
updated: 2026-10-28T13:08:06Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/source_covariance

***

These are author-recorded scope tests for the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/reference_cost|same-source H1 mass supplier]].
They distinguish failed proposed inputs from the unresolved all-level estimate.
The fixed arithmetic witnesses are checked by
[[theory/g1_tower/L3746_reference_cost_and_outer/evidence/_index|L3746's exact evidence]].

## Source-indexed covariance

A single L2 function satisfying g(u^2)=g(u^3) is constant: comparison of
Fourier coefficients forces descent of every nonzero nonconstant frequency.
This statement does not apply to two different source-indexed functions.

Let g_K^(s) be the normalized causal optimizer for the K-state window at x_s
of one original orbit. If all K transitions have parity p, the actual matrices
satisfy

    L_K^(s+1)(u^2)=u^(cp)L_K^(s)(u^(a^p)).

Uniqueness of the constrained minimizer gives the same covariance for g.
For source 7 the initial states 7,11,17 have two-coefficient causal corrections
with nonconstant second coefficients -u^4/2 and -u^6/2. They satisfy the
covariance because 3*4=2*6. Their completely paid two-term corrections replace
the scalar -1/2 by -1/3; each has complete energy 8/3, including its terminal
row. Thus source independence cannot be imposed without excluding valid
corrections.

Let T_K^(s) be the integrated logarithmic causal minimum,
D_K^(s)=T_K^(s+1)-T_K^(s), and I_K^(s)=T_(K+1)^(s)-T_K^(s). Then

    I_K^(s+1)-I_K^(s)=D_(K+1)^(s)-D_K^(s).

The source and length boundaries both remain. For a K-state all-odd window,
y_j=(a-2)x_(s+j)+c satisfies y_j=a^j y_0/2^j. Integrality gives
y_0=2^(K-1)m. Pullback by u -> u^(a-2) rewrites its coefficients as

    u^(-c)(u^m)^(2^(K-1-j)a^j),  0<=j<K.

For m!=0 Haar covering shows T_K^(s) depends only on a,K. The m=0 fixed point
is a separate periodic control. Thus signed source increments telescope to
zero between two sufficiently long odd windows at fixed K, including all
intervening shallow windows. This cancellation does not pay an increase in K
or a return of the filter to the original initial window.

## Nonlinear lift and its missing consumer

Write F_(k,N)=sum_(t<N)s^t u^(k x_t). The two-channel all-odd predictor
F_(2,N)-s u^c F_(a,N) has complete row energy

    4+2 #{0<=t<N-1: x_t is even}.

At an odd transition the output coefficient vanishes. At an even transition
it is the difference of two distinct monomials and has norm squared two;
(a-1)x_t+c cannot vanish there. Initial and terminal monomials contribute two,
and the two multiplier coefficients contribute two. At the fixed depth-64
source 28421783759099645432693444557934690303 and N=1193, the entire transient
has 518 interior even rows, giving complete row energy 1040.

Using the literal parity pieces repairs the output:

    F_(2,N)-s F_(1,e,N)-s u^c F_(a,o,N)

has only the source and terminal monomials. Its complete three-channel row
energy is five for every source and cut. A single such row does not force
scalar rationality: the non-orbit integer graph x_t=2^t has

    F_N(s,u)-s F_N(s,u^2)=u-s^N u^(2^N)

with complete row energy four, while fixed-lag exponent separation forbids a
finite Laurent-polynomial recurrence for F. A vector method therefore needs
an additional full-rank elimination or infinite-channel consumer with its
boundary paid. A finite positive harmonic set cannot be closed under k -> 2k
and k -> ak, since its largest element would require a larger one. This only
excludes that literal finite closure rule.

## Fourier carriers

For three graph coefficients, removal of a common phase and time shear gives

    tau_3(u)=3-(2/5)cos(kappa theta), kappa=x_2-2x_1+x_0,
    C=(15+sqrt(221))/10, r=(15-sqrt(221))/2,
    log tau_3=log C-sum_(j>=1)(r^j/j)(u^(j kappa)+u^(-j kappa)).

Indeed tau_3=C(1-r u^kappa)(1-r u^(-kappa)) and |r|<1. At depth D,
kappa=2^(D-2)m. The two depth-16 paired cores are 149311 and 49036781;
the depth-64 cores are 1540747984876453119 and
143397702209100129805880471045. Each has a prime factor other than 2 and 3.
All nonconstant Fourier variance therefore lies at non-2,3-smooth frequencies
both before and after these full one-even returns. Dividing out the carrier
still leaves all positive multiples, including nonsmooth ones. No raw
smooth-frequency concentration follows from the homogeneous covariance.
A different all-level source-normalized rigidity statement remains unproved.

## Clearance and core height

The paired-run family has

    2^(D+1)m'-3^D m=1, clearance=3D-2,
    log(3^D/2^(D+1))=D log(3/2)-log 2.

Thus growing local clearance does not force a near-unit branch multiplier.
The endpoint-compensated quantity

    (D+1)log 2-D log 3+log(m'/m)=log(1+1/(3^D m))

is small but retains the moving core ratio. Dropping that term is invalid.
The fixed depth-16 and depth-64 sources have the global present-domination
certificates of L3743; the arbitrary-depth family asserts only finite words.

The formal tape with run depths D_i=16+i and one even step between runs has
strictly decreasing run-start scores. In run i its present-dominated part has
j<=(2D_i-1)/5, hence depth at least (3D_i+1)/5. It has the formal H1 property
and expanding branch products. Its first four blocks, of length 74 and with
70 odd steps, have positive integer realizer 8957332378192808181759.
This finite integer is not an ordinary realizer of the entire infinite tape.
An all-level fixed-source arithmetic implication is still missing.
