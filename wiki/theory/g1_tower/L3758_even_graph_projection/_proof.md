---
name: theory/g1_tower/L3758_even_graph_projection/_proof
desc: Subharmonic prime projection, the zero-row Hardy consumer, and the coupled graph identity retain the original integer source and both boundaries.
tags: []
sources: []
created: 2026-10-28T22:58:58Z
updated: 2026-10-28T22:58:58Z
---

# theory/g1_tower/L3758_even_graph_projection/_proof

Author-recorded proof. Fix a positive integer shortcut orbit under
T(x)=x/2 at even x and T(x)=(ax+c)/2 at odd x, with a>=3 odd and c=+1
or -1. Assume v_t=(a-2)x_t+c>0 throughout. The signed fixed point x=1
for a=3 has v=0 and is handled directly as bounded, outside this chart.
Let chi range over the compact character group of positive rationals and
s over the unit circle, with product Haar measure. Prime characters are
independent circle coordinates. Write M(P)=integral log(1+|P|^2).
All norms below are complete coefficient L2 norms. Put
Z_N=sum_(t<N)s^t chi(v_t), w=s chi(a/2), A=1-w, and R_N=A Z_N.

Odd steps send v to av/2 and even steps send v to (v+c)/2. The labels
v_t are positive integers and v_t is odd exactly when x_t is even.

## Prime projection

Write z_p=chi(p). Each positive integer coefficient label v_t gives a
monomial with nonnegative prime exponents. Fix all variables except
z_p and call the resulting polynomial P(z). Direct differentiation gives

    Laplacian log(1+|P(z)|^2)=4|P'(z)|^2/(1+|P(z)|^2)^2 >= 0.

Its circular mean is nondecreasing with radius. Integrating the other
coordinates proves

    M(Z_N) >= M(Z_N with z_p replaced by rho z_p),  0<=rho<=1.

At rho=0 exactly the rows not divisible by p survive. Iterating over
a fixed set S of primes gives M(Z_N)>=M(Z_N^S). Only finitely many
primes occur at each cut; the integrand is between 0 and log(1+N^2).
This justifies the finite integrations even if S is countable.

This uses the integer v chart. It does not apply a disk-center argument
to negative prime exponents in a rational chart. A fixed selector also
matters: changing masks with the cuts and losing every fixed coefficient
does not supply the nonzero infinite series required below.

## Fixed even-row consumer

More generally, let I be a fixed infinite subset of the even times of
this same orbit. Set c_t=chi(v_t) on I and c_t=0 otherwise. Bounded
cofinal mass of G_N=sum_(t<N)c_t s^t implies boundedness of the orbit.
For prime stripping take the S-coprime times with 2 in S; infinitude is
an explicit hypothesis. For S={2}, divergence implies that infinitude.

For each cut use the time outer factor b_N of boundary modulus squared
(1+|G_N|^2)^(-1). Its two complete Hardy norms sum to one, and

    (b_N)_0=exp[-(1/2) integral_s log(1+|G_N|^2)] in (0,1].

Weak compactness gives h,g. Each fixed product coefficient is a finite
convolution of fixed bounded monomials or zeros, so g=hG. Weak lower
semicontinuity of integral -log on [0,1] gives integral -log h_0<=C/2.
Thus h_0 is nonzero almost everywhere with finite logarithmic mean.

The filtered Hankel identity of L3710 is unchanged:

    D_m=T_h H_c T_h^T
       =H_g T_h^T-H_h T_g^T+h_col g_col^T,
    delta_m=(1/m) integral ||D_m||_* -> 0,
    det D_m=h_0^(2m) det H_c.

Every det H_c is an integer Laurent polynomial in finitely many prime
variables. Zero c_t cause no problem. When this determinant is nonzero,
successive one-variable Jensen gives nonnegative logarithmic mean, so

    2 integral log|h_0|+(1/m) integral log|det H_c| <= log delta_m

is impossible for sufficiently large m. Hence all large leading
determinants vanish. The maximal nonzero leading determinant gives a
recurrence over the coefficient field. If none is nonzero, a first
nonzero coefficient would itself give a nonzero antidiagonal determinant.
This covers initial zero rows too. Thus G is rational in time.

Clear denominators to get sum_(j=0)^q P_j c_(t-j)=0 eventually, P_0
nonzero with finite Laurent support. At a late t in I, a monomial of
P_0 chi(v_t) must cancel a past nonzero row. Therefore for some 1<=j<=q,
v_t/v_(t-j) belongs to a fixed finite set of rational ratios. The
nonzero past row is at an even time, so the length-j word starts with
an even step. Its exact composition gives

    2^j v_t=a^o v_(t-j)+c C_word,  C_word>0.

For a candidate ratio r,

    (2^j r-a^o)v_(t-j)=c C_word != 0.

Each of finitely many (j,word,r) fixes at most one prior state. Escape
rules out all such states at late times. This is the contradiction.
The toll sign is retained, and no nonzero toll is discarded.

An all-odd integer tail would give v_(t+k)=a^k v_t/2^k integral for
every k, forcing v_t=0, contrary to the domain. Thus an escaping orbit
has infinitely many even times. Conversely a fixed prime selector on
a bounded orbit is eventually periodic; h=1-s^p gives complete energy
at most 2+2K+2p, even with zero rows. Arbitrary aperiodic thinning of a
bounded orbit has no asserted converse.

## What the projection retains

For the entire even-state graph G_N,

    bounded cofinal M(Z_N) <=> bounded cofinal M(G_N)
                           <=> bounded orbit.

One direction uses P; the other uses C and the periodic multiplier.
This is an equivalence for the fixed infinite source, not a matching-cut
inequality M(Z_N)<=M(G_N)+C.

For consecutive even times i<j, the intervening word is one even step
followed by d=j-i-1 odd steps. Consequently

    d=j-i-1=v2(v_i+c)-1,
    2^(d+1) v_j=a^d(v_i+c).                               (E)

The first formula recovers the depth at the post-even head i+1. All
subsequent odd-time depths in that run follow by decrementing it. The
even time support alone determines subsequent parity, depths and pd
times; labels additionally retain the integer compatibility (E).
Finite initial exceptions do not affect H1.

For source 27, the even times i=2,j=8 have v_i=63,v_j=243. G recovers
depth 5 at time 3, and 2^6*243=3^5*(63+1). The absence of z_2 from
the displayed graph is therefore not loss of the orbit's depth data.

The inequality M(Z)>=M(G) gives no restriction against using H1 in a
correction. H1 may act through G's time support and actual labels.
Varying finite realizers do not refute a source-conditioned all-level
estimate. Nor does this projection necessitate another research frame.

## Complete coupled identity and norm

Put H_N=sum_(t<N, x_t even)s^t chi(v_t+c), from the same actual even
rows as G. Both branch identities give the complete coupled equation

    R_N=chi(v_0)-s^N chi(v_N)
                     +s chi(1/2)H_N-s chi(a/2)G_N.         (T)

If t=N-1 is even, its H term cancels the actual terminal term to leave
the required virtual terminal coefficient of A Z_N. Neither endpoint
may be omitted. No independent phase assumption is made on H. For
consecutive even times i<j, (E), with q=s^(-1)chi(2/a), gives

    s^i chi(v_i+c)=chi(a) q^(j-i) s^j chi(v_j).             (C)

The delay j-i retains the post-even depth. Using (C) on the last H row
can require a future exit; (T) itself needs only v_N and pays that
boundary explicitly.

For any time-analytic k with time-zero row one, h=A k has the full
original energy bounded by

    ||h||^2+||hZ_N||^2
      <=12||k||^2+4||kG_N||^2+4||kH_N||^2
      <=12(||k||^2+||kG_N||^2+||kH_N||^2).                 (P)

Indeed ||Ak||^2<=4||k||^2; the four terms of k times (T) have norms
||k||,||k||,||kH||,||kG||. Squared Cauchy proves (P), charging both
endpoints. A bounded common denominator for G and H would suffice.
This may overpay by dropping favorable cross terms; no such bound is
claimed. The actual trial below keeps all those terms.

The identity is coefficientwise: at each new time row subtract w times
its predecessor. Odd rows cancel; even rows contribute the two terms
s chi(1/2)H-wG. The initial and final coefficients are written separately.
The comparison does not supply a bound for its right side. A growing
common correction remains an open construction problem.

## Scope and controls

Integer monomials and a fixed source are used in prime projection, the
Laurent determinant lower means, and the finite-state recurrence contradiction.
For arbitrary aperiodic thinning of a bounded orbit no converse is asserted.
For a fixed prime selector the marked bounded orbit is eventually periodic.
The complete periodic factors 1-s^p work for the native, signed and quinary
cycles, with p=2,3,7. No ternary-specific upper estimate follows here.

The universal statements are analytic and algebraic arguments. Finite
replay certifies only its stated sources and cuts; it cannot certify an
infinite divergent orbit or the missing H1 mass bound.
