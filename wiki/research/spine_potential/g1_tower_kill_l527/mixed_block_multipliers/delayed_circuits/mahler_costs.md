---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/mahler_costs
title: Mahler measure and the unpaid small-value cost
desc: A fixed non-orbit integer graph has Mahler measure one and no projected coloops, yet divergent logarithmic mass and costly growing factor inverses.
tags: []
sources: []
created: 2026-10-29T08:02:58Z
updated: 2026-10-29T08:02:58Z
---

# Mahler measure and the unpaid small-value cost

The proposed repair of a rank-only upper estimate is to factor a
low-Mahler residual and invert its factors with a growing normalized
multiplier. This page gives its exact missing cost and tests both separate
factor inverses and their globally retuned outer repair. The countermodel
is a single positive integer sequence, explicitly not a shortcut orbit.
It refutes only a source-free analytic inference. The actual H1 supplier
in the [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/_index|complete argument]] remains open.

## Two costs, not one

For a finite Laurent polynomial B in the prime characters, polynomial in
time with initial coefficient one, let

    L=log|B|, m(B)=integral L=log Mah(B),
    d(B)=integral max(-L,0), M(B)=integral log(1+|B|^2).

Use normalized product Haar measure throughout. The logarithm of a nonzero
finite polynomial is integrable, and time Jensen gives m(B)>=0. Pointwise
log(1+exp(2L))=2L+2max(-L,0)+log(1+exp(-2|L|)), so

    M(B)=2m(B)+2d(B)+epsilon(B),
    0<=epsilon(B)<=log2,
    d(B)=integral_(u>=0) mu{|B|<exp(-u)} du.                (1)

The last identity is the layer-cake formula for a nonnegative function.
Convexity also gives M(B)>=log(1+exp(2m(B))). Bounded Mahler measure alone
leaves d(B) unpaid. Under this normalization, bounded full mass is
equivalent to bounded m and d together at the same cuts.

On an actual native complete head cut the residual has exactly 2J distinct
unit-coefficient terms. At a shared head time the old virtual label is
3X/2 while the next actual label is (X+1)/2, with X the odd shifted mark
of the even input. Equality would require X=1/2. Thus orthogonality and
Jensen give only

    ||R_(h_J)||_2^2=2J, M(R_(h_J))<=log(1+2J).             (2)

This logarithmic upper bound does not bound the cost uniformly.

## One fixed integer graph testing the implication

Choose distinct primes p_0,p_1,... at least five. If epsilon_i(t) are the
binary digits of t, define for all t>=0

    x_t=3 product_i p_i^(epsilon_i(t))-1.

Every x_t is a positive even integer. This is not a shortcut orbit:
x_0=2, x_1=3p_0-1, whereas T(2)=1. No H1 realizability is asserted.

With the native shifted character graph and w=s chi(3/2), at J=2^r put
Q_i=s^(2^i)chi(p_i). Binary expansion gives

    Z_J/chi(3)=product_(i<r)(1+Q_i),
    R_J/chi(3)=(1-w) product_(i<r)(1+Q_i).                (3)

Every time row from zero to J-1 occurs once. All apparent block lengths
are one; the residual retains both endpoints of every row, through time J.
The characters w,Q_0,...,Q_(r-1) are independent Haar variables: conditional
on s,z_2,z_3 each Q_i is a rotation of its distinct prime circle, while w
itself is Haar. Each factor in (3) has Mahler measure one, so both displayed
polynomials have Mahler measure one at every such cut.

The projected head vectors at primes at least five are all subset sums of
the r unit vectors. If r>=2, no column is a coloop. A vector of weight at
least two is the sum of its unit vectors; a unit vector e_i equals
(e_i+e_j)-e_j for j unequal to i. The zero column is not a coloop either.
Each prime occurs in 2^(r-1) heads, so no head has a private prime. Hence
both projected coloop count K and private-head count U are zero.

## Exact divergence of the full mass

For independent Haar Q_i put X_i=log|1+Q_i| and S_r=sum_(i<r)X_i. For real
t>-1, integrating (2|cos(theta/2)|)^t gives the beta integral

    E exp(tX_i)=Gamma(1+t)/Gamma(1+t/2)^2.

Indeed the cosine beta integral is
2^t Gamma((1+t)/2)/(sqrt(pi) Gamma(1+t/2)); duplication gives the displayed
ratio. Its logarithm has the convergent expansion near zero

    sum_(k>=2) (-1)^k zeta(k)(1-2^(1-k)) t^k/k.

The linear term cancels. Its second and fourth cumulants, using
zeta(2)=pi^2/6 and zeta(4)=pi^4/90, give

    E X_i=0, E X_i^2=pi^2/12, E X_i^4=19pi^4/240,
    E S_r^2=r pi^2/12,
    E S_r^4=pi^4(5r^2+14r)/240.

Holder applied to |S|^2=|S|^(2/3)|S|^(4/3) gives
E|S|>=(E S^2)^(3/2)/(E S^4)^(1/2). Since E S_r=0,
E(2max(S_r,0))=E|S_r|, while log(1+exp(2S_r)) lies between
2max(S_r,0) and that quantity plus log2. Cauchy-Schwarz gives the upper
estimate. Therefore

    pi sqrt(r)/(6 sqrt(1+14/(5r)))
       <= M(Z_(2^r)) <= pi sqrt(r/12)+log2.                (4)

The mass diverges despite Mahler measure one and K=U=0. The residual mass
differs by at most log4 and diverges too. In (1) its missing cost d has
order sqrt(r). No sampling is used in this proof.

## Growing factor correction with both norms charged

For 0<=rho_i<1 the natural regularized inverse is

    h_r=product_(i<r)(1+rho_i Q_i)^(-1), h_r(0,z)=1.

It is time-Hardy; at each fixed r it admits polynomial approximants.
Independence and the full geometric expansions give

    X=||h_r||_2^2=product_i 1/(1-rho_i^2),
    Y=||h_r Z_(2^r)||_2^2=product_i 2/(1+rho_i).           (5)

For the second identity use
(1+Q)/(1+rho Q)=1+(1-rho)sum_(k>=1)(-rho)^(k-1)Q^k.
No complementary or terminal terms are dropped. Differentiation shows
(1-rho)(1+rho)^2<=32/27 on [0,1), with equality at rho=1/3. Hence

    XY>=(27/16)^r, X+Y>=2(sqrt(27)/4)^r.                  (6)

At rho_i=1/2 both squared norms are (4/3)^r. This is an exponential lower
bound for this factor-inverse class only. The unrestricted parameter-Hardy
outer optimizer has energy exp(M(Z_(2^r))) by the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/coupled_return|full normalization argument]]. It improves (6) to exp(Theta(sqrt(r))), but (4) still prevents bounded energy. The loss from separate inversion is not attributed to the unrestricted optimum.

## Remaining arithmetic input and controls

The best repair retains both m(B_J) and the small-value integral d(B_J)
on cofinal complete cuts of the same original H1 integer orbit. No bound
for either coupled distribution is supplied by the factorization or rank
data above. Naming these two bounds is a decomposition of the original
gap, not a construction achieving them.

The actual source recurrence and its affine even toll are precisely what
the countermodel omits. Periodic native, positive 3x-1 and 5x+1 sources
keep their multiplier 1-s^p, with complete energy at most 2+2K+2p for
preperiod K and state period p. A factor model replacing those character
relations by independent phases is inapplicable to the controls. No
ternary-specific gain is proved here.

Standing: author-recorded complete proofs for (1)-(6), with the stated
non-orbit and factor-class restrictions. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/evidence/_index|finite evidence]] expands the products through r=8 and tests the rational norm identities; those checks do not replace the analytic proof. No target refutation, independent verification, or global obstruction to H1 corrections is claimed.
