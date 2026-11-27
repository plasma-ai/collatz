---
name: theory/g1_tower/L3748_haar_selector_counterexample/_proof
desc: "Residual control of zero-free spectral factors and inverse polynomials pays the entire Hardy tail; a derived second-derivative bound pays the circle quadrature."
tags: []
sources: []
created: 2026-10-28T15:12:13Z
updated: 2026-10-28T15:12:13Z
---

# theory/g1_tower/L3748_haar_selector_counterexample/_proof

***

Let b be the common time outer factor with positive initial coefficient of
W=1+|F_m(s,u)|^2+|F_m(s,u^a)|^2. Write q=bF_m(u), w=bF_m(u^a). Continue
the actual parity selector through the entire infinite orbit. With e_j=+1
on even states and -1 on odd states, the excess over half the two complete
branch energies is

    E(u)=(1/2) sum_(j>=0) e_j (|q_j(u)|^2-|w_j(u)|^2).            (P1)

The assertion integral E<=0 is **false**, for the
ordinary ternary source n=5 and m=4. An interval certificate gives

    0.000811 < integral_u E(u) < 0.001407.                        (P2)

This is author-recorded, not independently reviewed. It keeps the whole
infinite tails of b, q and w.

### Finite candidates and rigorous infinite-tail control

The source is 5,8,4,2,1,2,1,..., hence e_j=-(-1)^j+2*1_(j=2).
After removing irrelevant spatial unit factors the branch coefficients are

    f=(1,u^3,u^(-1),u^(-3)), g=(1,u^9,u^(-3),u^(-9)).

Their coefficient moduli and W are unchanged. At each of the Q=32768
equally spaced spatial points, construct a degree-three polynomial B
with positive constant coefficient and a degree-159 polynomial H.
Numerical roots supply candidates only. Interpreting their floating
coefficients as exact binary rationals, Arb at 96 bits certifies

    sup_(|s|=1) |W-|B|^2| < delta=10^(-10),
    B has no zero in the closed disk,
    ||BH-1||_2 < epsilon=10^(-10).                               (P3)

The first bound uses the sum of absolute Laurent coefficient errors.
For the second, if |B_d|<|B_0| reduce to
conjugate(B_0)B-B_d B^*, of degree at most d-1, and repeat. The
zero-free converse is Rouche applied after solving for B in terms of the
reduced polynomial and its reflection. All these strict inequalities are
interval-checked. The last bound in (P3) includes every coefficient of
BH-1, including the last three rows; it pays the infinite inverse tail.

Indeed b_app=1/B has modulus at most (1-delta)^(-1/2). The outer ratio
r=b/b_app has positive initial value and

    1-delta <= |r|^2=|B|^2/W <= 1+delta.

Thus r(0)>=sqrt(1-delta) and
||r-1||_2^2<=2+delta-2sqrt(1-delta)<=3delta. For delta<=1/4,
||b-b_app||_2<=2sqrt(delta). Also
b_app-H=b_app(1-BH), so ||b_app-H||_2<=2epsilon. Therefore

    ||b-H||_2 <= 2sqrt(delta)+2epsilon.

Both f and g have modulus at most four. Since ||bf||_2,||bg||_2<=1,
replacement by Hf,Hg changes (P1) by at most 2d+d^2, with
d=4(2sqrt(delta)+2epsilon). This is less than 0.000160009 at every
quadrature point. All 163 coefficients of Hf and Hg are evaluated.

### Spatial quadrature error

Let a prime denote differentiation in theta, where u=exp(i theta), and
put h=log W. For the shifted f,g above,

    ||(f',g')||<=sqrt(490), ||(f'',g'')||<=sqrt(29602),
    |h'|<=sqrt(490), |h''|<=3*490+sqrt(29602)<1643.                (P4)

For example W'=2 Re(f' conjugate(f)+g' conjugate(g)); use
2r/(1+r^2)<=1. The second derivative gives
|W''|/W<=2*490+sqrt(29602), followed by the bound on h''.

Let Qv retain the positive time Fourier coefficients of a real v and
half its constant coefficient. Then ||Qv||_2<=||v||_2 and

    ||Qv||_4^2 <= (7/4)||v||_4^2.                               (P5)

Here is an elementary derivation. Write Qv=X+iY, X=v/2. The initial
coefficient is real, so integral (Qv)^4=(Qv(0))^4<=integral X^4.
Taking real parts gives integral Y^4<=6 integral X^2Y^2. Cauchy then
gives integral Y^4<=36 integral X^4 and
integral |Qv|^4<=49 integral X^4, proving (P5).

Now b'=-b Qh', b''=b[(Qh')^2-Qh''], and ||b||_infinity<=1. Consequently

    ||b'||_2<=sqrt(490),
    ||b''||_2<=7*490/4+3*490+sqrt(29602)<2501,
    ||q'||_2<96, ||w'||_2<110,
    ||q''||_2<10334, ||w''||_2<11105.

The selector has operator norm one. Twice differentiating (P1) and using
||q||_2,||w||_2<=1 gives sup |E''|<45000. The normalized composite
trapezoid error is therefore at most
45000*pi^2/(3Q^2)<0.000137877. Conjugation symmetry permits checking
half the nodes and using the conjugated candidates for the other half.

The certified finite average is
0.00110906545225275619079493, with interval radius below 3*10^(-27).
The two error bounds give (P2). Observed factor residuals are below
1.018*10^(-13), and squared inverse residuals below 2.75*10^(-32);
the proof deliberately uses the looser tolerances (P3).

The [evidence entry point](evidence/_index.md) regenerates candidates,
checks every interval obligation, and encloses the full integral. The
derivative argument is a mathematical premise of that finite-to-continuous
bridge. Both parts are retained at author standing. The error checks
remain active under Python optimization. No cached success is consumed.
