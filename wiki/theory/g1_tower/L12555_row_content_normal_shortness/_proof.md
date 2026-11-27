---
name: theory/g1_tower/L12555_row_content_normal_shortness/_proof
title: Homogeneous normal shortness with all row contents paid
desc: |
  A complete integer box count gains every row content and pays P0; no source escape follows from the homogeneous saving.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Homogeneous normal shortness with all row contents paid

***

Use rho=2/3, N=2m-2, d=m-1 and
Lambda_m={A=P0+P1 X+P2 X^2 in Z[z,X]: deg P0<=m-1,
deg P1,P2<=m-2, A(z,F)=O(z^N)}. The full weighted l1 norm is
sum_(j,a)|P_(j,a)|rho^a. Its Euclidean analogue uses the sum of squares.
The theorem assumes nonnegative integer coefficients; in the literal
application every complete block is retained. Put beta=log2(3)-1.

Write U=2m-2, R=m-2 and Delta=(m-1)(m-2)/2. Let
f_j(k)=[z^k]F^j, j=1,2, with nonnegative integer coefficients, and choose
B>=1 bounding both sums sum_(k<N) f_j(k)rho^k. The high contact matrix has
columns (j,a), 0<=a<=m-2, and rows m<=ell<=2m-3. Completing
P0=-[P1 F+P2 F^2]_<m is integral and has the prescribed degree.

For a real H>=1, the box 0<=x_(j,a)<=floor(H rho^(-a)) contains at least
H^U rho^(-(m-1)(m-2)) points. Each high-row value is nonnegative and
at most U B H rho^(-ell). If two points have the same values, their
nonzero difference gives a nonzero (P1,P2) and hence a nonzero full A.
Every coefficient of the difference has weighted size at most H.
Nonnegative convolution and the definition of B pay the entire head:

    ||A||_w <= (1+B) U H.

The sum of high-row indices is (m-2)(3m-3)/2. Thus the excess power
of rho in the domain/image ratio is Delta. Taking
H=ceil(2(UB+1)rho^(-Delta/m)) without row-content division makes that
ratio greater than one and proves the homogeneous beta/2 exponent when
log B=O(log m). No selection condition enters this argument.

The binary structure can also be used without guessing a character. Let g_l
be the gcd of the entire row l of the high contact matrix, m<=l<=2m-3,
and assume these rows are nonzero. Divide each row by g_l before counting.
For a box 0<=x_(j,a)<=floor(H rho^(-a)), the number of possible values of
row l is at most

    1+U B H rho^(-l)/g_l
       <= (U+1) B H rho^(-l)/g_l.

The last inequality uses g_l<=max|M_lc|<=B rho^(-l), H>=1. Hence the
domain/image ratio in the preceding box count gains the exact factor product_l g_l.
With Delta=(m-1)(m-2)/2, an explicit safe choice is

    H=ceil(2(U+1)B max(1,(rho^(-Delta)/product_l g_l)^(1/m))).

Complete P0 as before. The improved homogeneous estimate is

    log2 ||A||_w <= max(0, beta*Delta/m
                          -sum_l log2(g_l)/m)
                        +O(log m+log B).              (24)

All full rows and their contents are retained in [[theory/g1_tower/L12557_selected_quadratic_certificates/_index|the finite certificate statement and its replay]]. At half-clock
m=33,43 the row-content logarithmic sums are 214 and 370. The leading
count terms, BEFORE the polynomial prefactors, drop from 8.792 and 11.713
to 2.307 and 3.108. These are not claims that a constructed selected vector
has those smaller prices. The bounded nonliteral control has row contents one.

If additionally log B=o(m) and a literal word has E_<(k)=theta*k+o(k), its coefficient
valuations give, uniformly on proportional windows,

    D_m >= (2+theta)m-o(m),
    log2 ||A||_w <= max(0,(beta-theta)/2)m+o(m)

for some homogeneous A. The first follows by the min-plus coefficient
bound for F and F^2, the second from the row contents in (24). A divergent
real source envelope forces theta<=beta when this limit exists. H1 alone
has not supplied such a limit. Here D_m is the minimum of
a+k+v2([z^k]F^j) over j=1,2, 0<=a<=m-2, a+k>=N, as in
[[theory/g1_tower/L12554_first_binary_source_character/_index|the coefficientwise precision bound]].
That exact bound and (24) need no limiting density. The improvement widens
the numerical room but does not place a short
form in a nontrivial source class. A homogeneous count, even after exact row
contents, is not a solution of that selection problem.

For the last asymptotic assertion, the nonzero coefficients of F have
valuation E_<(k). In a term of F^2 the two valuations sum to
theta*k-o(m), uniformly for k=O(m); finitely many small indices are
absorbed in o(m). Every high-row entry has index at least ell-m+2.
Consequently sum_l log2(g_l)>=theta*m^2/2-o(m^2), proving the displayed
homogeneous exponent. Similarly a+k>=N and a<=m-2 force
a+k+theta*k>=(2+theta)m-O(1); larger k cannot lower the minimum.
When theta exists for a divergent actual source, the polynomial real mass
bound and infinitely many nonzero deposits force theta<=beta. The claim
does not assume that H1 supplies this limit or this additional asymptotic
regularity. The exact finite bound needs neither.

Rows are assumed nonzero for the row-content formula stated here. If a
row is zero, delete its equation and count with the resulting number of
constraints; no division by zero is permitted. All assertions are author-recorded.
