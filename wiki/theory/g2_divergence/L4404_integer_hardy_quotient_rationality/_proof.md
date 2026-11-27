---
name: theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_proof
title: Filtered Hankel matrices and polynomial logarithmic means
desc: Nuclear-norm decay makes all sufficiently large integer polynomial Hankel determinants vanish, and a direct recurrence argument gives rationality.
tags: []
sources: []
created: 2026-10-26T18:20:00Z
updated: 2026-10-26T18:20:00Z
---

# Filtered Hankel matrices and polynomial logarithmic means

All circle measures are normalized. The argument first proves the
circle-parameter statement of
[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404]].
Write ||b||^2=sum_t ||b_t||_2^2. Equalities involving coefficients
hold outside one common null set.

## A bilinear identity

For a sequence b and an integer N>=1, put

$$
H_b=(b_{i+j})_{0\leq i,j<N},\qquad
T_b=(b_{i-j}{\bf1}_{i\geq j})_{0\leq i,j<N},\qquad
b_{\mathrm{col}}=(b_0,\ldots,b_{N-1})^T.
$$

All transposes below are algebraic transposes, not adjoints. Set
D_N=T_h H_f T_h^T. Since g=h f coefficientwise,

$$
D_N=H_gT_h^T-H_hT_g^T+h_{\mathrm{col}}g_{\mathrm{col}}^T.
\tag{1}
$$

To check this without convergence assumptions, put
alpha_ij=sum_(k<=i) h_k g_(i+j-k). In the coefficient (h h f)_(i+j),
the two omitted tails k>i and l>j cannot occur together. Therefore
D_ij=alpha_ij+alpha_ji-(h g)_(i+j).
Splitting the last convolution at its h-index i gives

$$
(hg)_{i+j}
 =\alpha_{ij}+(H_hT_g^T)_{ij}-h_i g_j,\qquad
\alpha_{ji}=(H_gT_h^T)_{ij},
$$

which proves (1).

## Integrated nuclear-norm decay

Let ||.||_* be the sum of singular values and ||.||_HS the Frobenius
norm. For any square-summable coefficient sequence b, define

$$
A_N(b)=\int\|H_b\|_{\mathrm{HS}}^2
       =\sum_{r<2N-1}m_N(r)\|b_r\|_2^2.
$$

Here m_N(r) counts pairs i+j=r with i,j<N. It is at most N, and
m_N(r)/N tends to zero for each fixed r. Dominated convergence gives
A_N(b)/N -> 0. Also

$$
\int\|T_b\|_{\mathrm{HS}}^2
 =\sum_{r<N}(N-r)\|b_r\|_2^2\leq N\|b\|^2.
$$

The product inequality ||AB||_*<=||A||_HS||B||_HS and
Cauchy-Schwarz in u, applied to (1), now give

$$
\delta_N:=\frac1N\int\|D_N\|_*
 \leq \|h\|\sqrt{\frac{A_N(g)}N}
      +\|g\|\sqrt{\frac{A_N(h)}N}
      +\frac{\|h\|\|g\|}N
 \longrightarrow0.
\tag{2}
$$

No bounded multiplication operator T_h is required. The two Hardy
norms in the statement are enough.

## Integer-polynomial separation

The triangular factors give

$$
\det D_N=h_0(u)^{2N}P_N(u),\qquad
P_N(u)=\det(f_{i+j}(u))_{0\leq i,j<N}\in\mathbb Z[u].
\tag{3}
$$

For any nonzero integer polynomial P, factorization into roots and
the circle mean of log|u-alpha| give

$$
\int\log|P(u)|
 =\log|\operatorname{lead}(P)|
   +\sum_{P(\alpha)=0}\log\max(1,|\alpha|)\geq0.
\tag{4}
$$

Its logarithm is integrable even for roots on the circle. By the
arithmetic-geometric mean inequality for singular values,
|det D_N|^(1/N)<=||D_N||_*/N. If P_N is nonzero, take logarithms
and integrate, then use concavity of log on the right. With
L=integral log|h_0|, equations (2)-(4) give

$$
2L+\frac1N\int\log|P_N|\leq\log\delta_N.
\tag{5}
$$

The left side is at least 2L> -infinity; the right tends to minus
infinity. Thus P_N vanishes identically for all sufficiently large N.
If delta_N=0 the same conclusion follows directly from (3).
The positive part of log|h_0| is integrable by its L2 bound, so the
explicit lower-log assumption makes L a finite real number.

## Vanishing leading determinants give a recurrence

Work over the field K=Q(u), and let Delta_r=det H_f of size r.
Suppose r is the largest positive size with Delta_r nonzero.
Solve the r equations

$$
f_{i+r}=\sum_{j<r}q_j f_{i+j}\qquad(0\leq i<r)
$$

for q_j in K. Put e_i=f_(i+r)-sum_(j<r)q_j f_(i+j).
If e_l is the first nonzero residual, then l>=r.
In the leading Hankel matrix of size l+1, replace each column C_j,
j>=r, by

$$
C_j-\sum_{k<r}q_k C_{j-r+k},
$$

using the original columns on the right. This simultaneous column
operation is unit triangular. Its upper right block is zero since
all its entries are e_i with i<l. Its upper left block has determinant
Delta_r. In its lower right block, entries before the antidiagonal
are zero and those on the antidiagonal equal e_l. Its determinant is
therefore a sign times e_l^(l-r+1). The whole determinant is nonzero,
contrary to maximality of r.

All residuals vanish, which gives a fixed recurrence over K and hence
F in K(s). If no positive Delta_r is nonzero, the first nonzero
coefficient f_l, if it existed, would make the size-(l+1) Hankel
matrix have nonzero antidiagonal and zeros before it. That is again
a contradiction. This covers F=0 and completes the parameter case.

## The bidisk case

Suppose nonzero h and g=hF are in H^2(D^2). Remove the first time
power s^r occurring in h; the product relation removes the same
power from g, and both norms remain finite. The resulting
h_0(u) is a nonzero member of H^2(D).

For clarity, its boundary log modulus has finite mean. Remove a
finite zero at u=0. Jensen's inequality on inner circles gives
integral log|h_0(r u)|>=log|h_0(0)|. Its positive part is uniformly
integrable: L2 boundedness implies L1 uniform integrability, and
log^+|z|<=|z|. The negative part consequently has bounded integrals;
Fatou's lemma gives a finite negative-log integral at the boundary.
The positive part is integrable by L2. Thus the parameter
hypotheses hold after taking the L2 boundary values of the spatial
coefficients. The finite coefficient convolution remains valid.
The proved parameter case gives F in Q(u)(s).

The proof uses integer polynomial coefficients at (4). It does not
apply to a real-exponent graph, a formal parity word without the
marked coefficients, or a sequence of different finite realizers.
