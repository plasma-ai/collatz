---
name: theory/g2_divergence/L10301_head_curve_cancellation/_proof
title: "Linear cancellation of native head and curve contributions: argument"
desc: "The ordinary source 4 has bounded full mass but opposite nonzero Cesaro limits for its separated curve and head increments."
tags: []
sources: []
created: 2026-10-28T22:53:06Z
updated: 2026-10-28T22:53:06Z
---

# Linear cancellation of native head and curve contributions: argument

***

Use the original positive shortcut orbit x_t=T^t(n) and normalized Haar
measure on (s,u). Put F_N=sum_(t<N)s^t u^(x_t), D_N=sum_(t<N)s^t,
b_N=1+|F_N|^2+|D_N|^2, W_N(n)=integral log b_N,
Delta_N(n)=W_N(Tn)-W_N(n), eta_N(n)=W_(N+1)(n)-W_N(Tn).
These are the exact coupled pieces of
[[theory/g2_divergence/L10298_joint_schur_reset/_index|L10298]].
The following enclosure is author-recorded under the stated binary64
arithmetic model, not independently verified interval software.

There is an actual ternary H2(1) counterexample to
the proposed repair which bounds the head contribution separately:

    n=4: 4,2,1,2,1,...;   Tn=2: 2,1,2,1,... .

The full mass is bounded by log12 using 1-s^2. For N>=3, the temporal
coefficients of (1-s^2)F_N have squared spatial integral 6; the two terminal
coefficients contribute 2 of those 6. For N=1,2 the energy is no larger.
The norm of 1-s^2 is 2 and that of (1-s^2)D_N is at most 4. Hence the
complete energy is at most 12. Jensen's inequality and
integral log|1-s^2|^2=0 give W_N<=log12. Every cut N=2j>=2 is full pd
of depth 1: at such a cut x_N=1, with v2(x_N+1)=1, and every later
depth is at most 1, stronger than the full-pd inequality
v2(x_(N+h)+1)<=1+floor(2h/3). Nevertheless there is a rho>1/25 such that

    (1/L) sum_(1<=N<L) eta_N(4) -> rho,
    (1/L) sum_(1<=N<L) Delta_N(4) -> -rho.              (1)

Thus both cumulative pieces have linear size and cancel. Neither a bounded cumulative
curve contribution nor a bounded cumulative head cost follows from bounded total
mass or H2. This is not a counterexample to the coupled supplier.

### Limiting formula and enclosure for (1)

Here is the derivation, including the quantitative sign certificate. For an
eventually period-two source with preperiod K and N=K+r+2J, 0<=r<2, put

    H=sum_(t<K)s^t u^(x_t),
    C=u^(x_K)+s u^(x_(K+1)), C_0=0, C_1=u^(x_K), D=1+s,
    A0=1-s^2,
    AF=(1-s^2)H+s^K C, BF=s^K(C-(1-s^2)C_r),
    AD=D, BD=s^(K+r)D, z=s^(2J).

Multiplication by 1-s^2 gives exactly

    |1-s^2|^2 b_N
      =P(s,u,z)=|A0|^2+|AF-z BF|^2+|AD-z BD|^2.        (2)

The mean of log|1-s^2|^2 is zero. For n=4 use K=1,H=u^4,
C=u^2+s u; for n=2 use K=0,H=0 with the same C. For each residue R=N mod2,
r=(R-K) mod2. Define d=|A0|^2, a=d+|AF|^2+|BF|^2+|AD|^2+|BD|^2 and
c=AF conjugate(BF)+AD conjugate(BD). Averaging the independent fast phase
gives

    f_(n,R)(s,u)=log((a+sqrt(a^2-4|c|^2))/2),
    L_(n,R)=integral_(s,u) f_(n,R).                    (3)

The identity for the phase integral follows by factoring the positive
one-variable symbol a-2Re(cz) into its outer factor, or Jensen's formula.
Away from s=+/-1, log P is continuous in all variables. Trigonometric
approximation and integration of z=s^(2J) give the independent phase limit.
Uniformly in J and u, log d<=log P<=log56, and log d is integrable.
Excision of shrinking arcs around +/-1 therefore proves

    W_N(n) -> L_(n,R) as N->infinity in residue R.

Consequently mean Delta is (L_(2,0)+L_(2,1)-L_(4,0)-L_(4,1))/2; bounded
W_N makes mean eta its negative. It remains only to certify a strict sign.

The shared evidence helper `util/head_cancellation.py` integrates (3) on a 4096 by
4096 midpoint grid, removing the eight time cells within delta=pi/1024 of
theta=0,pi,2pi. The four retained quadratures are

    Q_(4,0)=2.127432818375767, Q_(4,1)=2.114279654814403,
    Q_(2,0)=1.872676616469269, Q_(2,1)=1.978589076225835.

These are unnormalized retained integrals: the omitted cells are priced,
not filled with sampled values. Their mean curve difference is
-0.1952233902475331. The following bounds put EACH full integral within
7/100 of its quoted retained quadrature; the difference's error is at
most 14/100, giving a strict upper bound below -1/25.

For V=(A0,AF-zBF,AD-zBD), coefficient sums give, uniformly for the four
cases,

    ||V||^2<=56, ||V_theta||^2<=140, ||V_thetatheta||<27,
    ||V_phi||^2<=196, ||V_phiphi||<=42.

Since ||V||>=sqrt d, differentiation of log||V||^2 bounds its second
derivative in a coordinate by 6 B1^2/d+2 B2/sqrt d. The same holds after
the z average. Outside the omitted time arcs,

    integral 1/d=cot(delta)/(2pi),
    integral 1/sqrt d=log(cot(delta/2))/pi.

Using pi>3 and log(2048/pi)<7 gives integrated second derivative bounds
C_theta<48000 and C_phi<67100. The midpoint Peano-kernel bound on each
cell is h^2/8 times the integral of the absolute second derivative.
Applying it successively in theta and phi, h=2pi/4096, gives grid error.
For the sampled theta average in the second application, the same bound
holds because 1/d and 1/sqrt d are convex on each retained arc component;
their midpoint averages are at most their integral averages. Thus the error is

    <5(48000+67100)/4096^2=143875/4194304.

On the omitted arcs, log d<=f<=log56 and
d>=16 theta_distance^2/pi^2. With log56<5 and log2<7/10 their absolute
integral is at most

    (1/512)(5+16(7/10)+2)=91/2560.

For arithmetic, the script constructs pi from Machin's rational arctangent
sums, and roots by 17-term alternating sine/cosine series reduced to
[-pi/4,pi/4]. Each component error is below 2e-14 under binary64 round to
nearest. The short polynomials AF,BF,AD,BD have component error below
2e-12. The discriminant is evaluated in the nonnegative stable form

    d^2+2d(an+bn)+(an-bn)^2+4|AF BD-AD BF|^2,
    an=|AF|^2+|AD|^2, bn=|BF|^2+|BD|^2.

Viewing its square root as the norm of the corresponding vector bounds
its absolute error by 1e-10, without subtracting nearly equal squares.
The logarithm's argument is at least d>=1/65536 on the retained domain.
Range reduction and the 25-term atanh series compute the logarithm;
rounding, its tail, and summation are covered by an allowance 1/10000 per
integral. This is deliberately looser than the resulting 1e-5 elementary
propagation estimate. The total error is

    143875/4194304 + 91/2560 + 1/10000
      =183368019/2621440000 < 7/100.

The executable guard adds twice this rational error budget to the
computed mean curve value and checks that the result is below -1/25. The result is author-recorded computational evidence
with its arithmetic model stated, not an independent numerical audit.

**Repair:** keep Delta and eta coupled in the exact joint Schur identity, or subtract a genuine
common coboundary whose cumulative value is proved bounded on the ORIGINAL
cuts. Defining that coboundary by an unknown limiting W merely renames the
supplier. No explicit source/H2 coboundary bound is proved here. In
particular a graded repair cannot be judged by a summable improvement of eta alone.
