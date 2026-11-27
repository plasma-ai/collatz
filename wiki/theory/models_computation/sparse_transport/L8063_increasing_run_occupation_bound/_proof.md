---
name: theory/models_computation/sparse_transport/L8063_increasing_run_occupation_bound/_proof
title: "L8063: Increasing-run transport has logarithmic original cost \u2014 proof"
desc: "Explicit Pade nonvanishing bounds the stopped increasing-run grammar for every original height and all tails; its positive exit remains unestimated."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8063: Increasing-run transport has logarithmic original cost — proof

***

[[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies complete actual source words and the stopped-path diagonal]]; [[theory/models_computation/sparse_transport/L8061_marked_progression_full_transport/_index|L8061 supplies P*, the section height bound and the global positive-source comparison]].

Use the definitions of L8060 and P* of L8061. All section states in the following calculation are actual integers.

Put

    q=2^30/3^19=1/lambda_9,
    p=2^33/3^21=(8/9)q=1/lambda_10,
    t=(8/9)q^2=2^63/3^40,
    U_k=(8/9)^k q^(k(k+3)/2).                       (8.1)

All q,t lie in (0,1) in the real place and have positive 2-adic valuation.
After k complete blocks of the increasing-run code 9^1 10, 9^2 10, 9^3 10, ..., the reciprocal multiplier is U_k.
Summing the reciprocal multipliers within each constant-9 run gives

    S_L = [q-Theta_L/8-q U_L]/(1-q),
    Theta_L=sum_(k=1)^L U_k.                        (8.2)

The ordinary affine solution, with the same integer section states, gives

    Theta_L=64(1-q)z_0+8q
             -U_L[64(1-q)z_L+8q].                  (8.3)

If the word continued forever on integers, the last term tends to zero
2-adically: z_L is integral and v2(U_L)=15L^2+48L. Consequently

    f_q(t):=sum_(k>=0) q^(k(k-1)/2)t^k
           =1+64(1-q)z_0+8q                       (8.4)

would be rational. We now prove directly that it is not.

For N>=1 let e_j be the elementary symmetric polynomial of degree j in
q^N,...,q^(2N-1), and define

    Q_N(X)=sum_(j=0)^N (-1)^j e_j q^(-j(j+1)/2) X^j,
    P_N(X)=[Q_N(X) f_q(X)]_(degree < N).             (8.5)

Every coefficient of Q_N is a polynomial in q with integer coefficients:
its exponents lie between j(N-1) and j(2N-1-j). For k>=N the coefficient
of X^k in Q_N f_q is exactly

    q^(k(k-1)/2) product_(i=N)^(2N-1)(1-q^(i-k)).    (8.6)

This follows by expanding the product and using
C(k-j,2)-C(k,2)=-kj+j(j+1)/2. It vanishes for N<=k<2N.
At k=2N its valuation after evaluation at t is

    V_N=45N^2+81N.                                 (8.7)

For subsequent k the valuation increases by 30(k-N)+63. Thus the first
error term is uniquely smallest and

    v2(Q_N(t)f_q(t)-P_N(t))=V_N<infinity.            (8.8)

This is an exact NONVANISHING proof, not a formal order claim. Also
Q_N(t)=1 mod2.

The common denominator

    D_N=3^(19N^2+21N)                               (8.9)

clears both Q_N(t) and P_N(t). For Q_N the maximum q degree after
substituting t=(8/9)q^2 is N(N+1), with at most N extra factors 9.
For P_N, a term with j<=k<N has q degree
j(2N-1-j)+(k-j)(k-j-1)/2+2k <= N(N+1)-2;
the same denominator therefore suffices.

Since 0<q,t<1, the absolute values of the Q_N coefficients are at most
binomial(N,j). Consequently

    |Q_N(t)|<=2^N,
    |P_N(t)|<=2^N/(1-t).                            (8.10)

Suppose f_q(t)=A/B is rational in lowest terms. It is a 2-adic unit, so
B is odd. The nonzero integer
I_N=D_N(A Q_N(t)-B P_N(t)) has valuation V_N by (8.8), whereas

    2^V_N <= |I_N|
       <= D_N 2^N (|A|+|B|/(1-t))
       < 2^(31N^2+35N) (|A|+|B|/(1-t)).             (8.11)

The last bound uses 3^19<2^31 and 3^21<2^34. Its quadratic exponent is
smaller than V_N, a contradiction for large N. This proves irrationality
and excludes an integer realization of the increasing-run code 9^1 10, 9^2 10, 9^3 10, ....

The argument never identifies the real infinite sum with the 2-adic sum.
The real estimates bound only finite rational polynomials and a hypothetical
rational A/B. This distinction is necessary.

Prior-art scope: this is a direct derivation of the classical Tschakaloff
Padé mechanism already used in the local page
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|the existing short-form and Tschakaloff discussion]], section 7b. No novelty
of the Padé method is claimed, and none of that page's seed identities,
conditional source claims or standing is imported. The contribution here
is the literal original-source identity (8.3), its parameters, and its
quantitative transport use below. The proof of (8.5)-(8.11) stands on
the displayed algebra without an external theorem.

## Effective original-source occupation

The irrationality argument can be made effective on a finite original.
For any actual integer z_L, (8.3) and the tail of Theta give

    v2(f_q(t)-alpha(z_0)) >= 15L^2+48L+6,
    alpha(z)=1+64(1-q)z+8q.                         (9.1)

Indeed the bracket in (8.3) is divisible by 2^6, while the first omitted
U_(L+1) has strictly larger valuation. This uses integrality of the actual
endpoint, not an independent symbolic endpoint or a mean-size assertion.

Let N be any integer with

    2^(14N^2+46N) > 2^37(z_0+1).                   (9.2)

If L>=2N, the precision in (9.1) is strictly greater than V_N. Since
Q_N(t) is a 2-adic unit, (8.8) then also gives the exact valuation V_N
for Q_N(t)alpha(z_0)-P_N(t). Clear its denominator by
D_N*3^19. Its integer height is less than

    2^(31N^2+35N+37) (z_0+1),                       (9.3)

because t<4/5 and the numerator of alpha(z) is
3^19+64(3^19-2^30)z+8*2^30. This contradicts (9.2).
Thus fewer than 2N complete increasing-run blocks can occur.

For the original P* source, L8061's section-height formula gives z_0+1<n+7<=7R. Define N(R)
as the least positive integer satisfying

    2^(14N(R)^2+46N(R)) > 2^40 R.                  (9.4)

This implies (9.2), and N(R)=O(sqrt(log R)). Start at Q clock 23,
include the initial r0=9 phase, then follow the actual A returns only
while their later reserves agree with the increasing-run code 9^1 10, 9^2 10, 9^3 10, .... Stop at the first mismatch
or failed A guard; retain its actual positive exit. If the initial A
entry already fails the next required reserve, stop there as well.

The initial phase costs 10 Q states. Before 2N complete template blocks
there are at most 2N^2+3N later phases, each costing at most 11 states.
The entire stopped time therefore satisfies

    tau_template(n) <= 22N(R)^2+33N(R)+10=O(log R).  (9.5)

Every original is included, including ones that leave immediately. No
source-dependent constant is hidden in this bound. In particular

    sum_(n in P*) alpha_n^p tau_template(n)<infinity,
    p=1,2.                                        (9.6)

This follows from alpha_n=4/R^2 and the convergent integer sums
sum R^(-2p) log R. The stopped paths lie in the decoded A forest, so

    sup_N ||U_N^template||_2^2
      =sum_(n in P*) alpha_n^2 tau_template(n)<infinity. (9.7)

Its full positive occupation G_template is even in ell1, by p=1 in
(9.6). If c_template is the sum of the unchanged weights on its actual
exit states, exact path telescoping gives

    b*-c_template=(I-L)G_template,
    ||w_N(c)||_2 <= M||w_N(c_template)||_2+B',       (9.8)

with B' finite and independent of N. This constructs an all-original,
all-tail estimate for this stopped grammar. It does not estimate the full
positive exit measure in (9.8). That remaining estimate is C-equivalent.


## Verification scope

This is a complete author argument for the stated scope. Exact finite tests check the displayed identities and retained witnesses; they do not extrapolate to unproved continuations. No independent verification tier is claimed.
