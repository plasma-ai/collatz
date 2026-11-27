---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/verify/consumer_review/derivations
title: Independent derivations for the Hardy consumers
desc: Complete independent derivations of the supplied L4404 and L4405 implications,
  including compactness, recurrence and terminal coefficients.
tags: []
sources: []
created: '2026-10-26T20:26:18Z'
updated: 2026-10-26T20:35:38Z
---

# Independent derivations for the Hardy consumers

Read depth: the four supplied statement and proof extracts, in full. No
additional mathematical source was read. The subject and examination scope
are identified in [the report](report.md); the unchanged extracts are in
[subject/](../../assets/consumer_review/subject/). These are derivations of the supplied implications,
not amendments to the subject.

All circle measures below have mass one. Products of coefficient functions
are pointwise products in the spatial variable. Write

$$
\|b\|_{\ell^2(L^2)}^2=\sum_{t\geq0}\int_{\mathbb T}|b_t(u)|^2\,du.
$$

## 1. The finite filtered identity

Fix a parameter outside the common null set of the coefficient identities.
No infinite power series is multiplied in this calculation. For a positive
integer N, let H_f have entry f_{i+j}, and let T_h have entry h_{i-j} for
i >= j and zero otherwise, with indices from 0 to N-1. Direct multiplication
gives

$$
(T_hH_fT_h^T)_{ij}
 =\sum_{\alpha=0}^{i}\sum_{\beta=0}^{j}
     h_\alpha h_\beta f_{i+j-\alpha-\beta}.
\tag{1.1}
$$

In the finite triangular sum indexed by alpha,beta >= 0 and
alpha+beta <= i+j, a point cannot satisfy both alpha > i and beta > j.
Inclusion and exclusion therefore express the rectangle in (1.1) as
the two partial triangular sums minus the whole triangular sum. With
n=i+j, this is

$$
D_{ij}
 =\sum_{\alpha=0}^{i}h_\alpha g_{n-\alpha}
  +\sum_{\beta=0}^{j}h_\beta g_{n-\beta}
  -\sum_{\alpha=0}^{n}h_\alpha g_{n-\alpha}.
$$

The second sum is (H_g T_h^T)_{ij}. Subtracting the first sum from
the last leaves

$$
\sum_{\alpha=i+1}^{i+j}h_\alpha g_{i+j-\alpha}
 =(H_hT_g^T)_{ij}-h_i g_j.
$$

Thus, with ordinary algebraic transposes,

$$
D_N=T_hH_fT_h^T
    =H_gT_h^T-H_hT_g^T+h_{\rm col}g_{\rm col}^T.
\tag{1.2}
$$

When j=0 the displayed tail is empty. When i=0 the direct rectangle
has only its alpha=0 row. Both endpoints satisfy the identity.
For N=1, (1.2) reduces to D_1=h_0^2 f_0. Omitting the rank-one term
would already fail this case.

A symbolic size-two check is useful for the orientation. Put
h_0=A, h_1=B, f_0=X, f_1=Y, f_2=Z. Both sides of (1.2) give

$$
D_2=
\begin{pmatrix}
A^2X & ABX+A^2Y\\
ABX+A^2Y & B^2X+2ABY+A^2Z
\end{pmatrix},
\qquad
\det D_2=A^4(XZ-Y^2).
\tag{1.3}
$$

The coefficient h_2 cancels out on the right of (1.2), as it must.
The calculation is over complex scalars and contains no conjugation.

## 2. Integrated norm decay and exact polynomial separation

Let E_r(b)=integral |b_r|^2, and let m_N(r) count pairs of indices
i,j < N with i+j=r. Then

$$
A_N(b):=\int\|H_b\|_{\rm HS}^2
       =\sum_{r=0}^{2N-2}m_N(r)E_r(b).
$$

Here m_N(r) <= min(N,r+1). For any fixed cutoff R,

$$
\frac{A_N(b)}N
 \leq \frac1N\sum_{r\leq R}(r+1)E_r(b)
       +\sum_{r>R}E_r(b).
\tag{2.1}
$$

First let N tend to infinity, and then let R tend to infinity.
Square summability gives A_N(b)/N -> 0. This is a tail argument for
one fixed coefficient sequence; it claims no uniform rate over a family.
Counting the subdiagonals of T_b also gives

$$
\int\|T_b\|_{\rm HS}^2
 =\sum_{r=0}^{N-1}(N-r)E_r(b)
 \leq N\|b\|_{\ell^2(L^2)}^2.
\tag{2.2}
$$

For finite complex matrices, the singular-value decomposition and
Cauchy--Schwarz for matrix entries give
||AB||_* <= ||A||_HS ||B||_HS. For example, maximize
|tr(UAB)| over unitary U and apply that entrywise inequality.
An algebraic transpose has the same Frobenius norm as the matrix.
For a rank-one product xy^T, the nuclear norm is ||x||_2 ||y||_2.
Apply these facts to (1.2) and then apply Cauchy--Schwarz in u.
Writing H=||h||_{\ell^2(L^2)} and G=||g||_{\ell^2(L^2)} yields

$$
\delta_N:=\frac1N\int\|D_N\|_*
 \leq H\sqrt{\frac{A_N(g)}N}
       +G\sqrt{\frac{A_N(h)}N}
       +\frac{HG}{N}
 \longrightarrow0.
\tag{2.3}
$$

Every integral on the right is finite. In particular, this argument uses
products of L2 functions only in L1. It does not assume an infinite Toeplitz
operator is bounded, or that D_N has L2 entries.

The determinant identity is exact:

$$
\det D_N=h_0^{2N}P_N(u),
\qquad
P_N(u)=\det(f_{i+j}(u))_{0\leq i,j<N}\in\mathbb Z[u].
\tag{2.4}
$$

For a nonzero polynomial P(u)=a times the product of (u-alpha), one has

$$
\int_{\mathbb T}\log|P(u)|
 =\log|a|+\sum_\alpha\log\max(1,|\alpha|).
\tag{2.5}
$$

For |alpha|<1, expand the real part of log(1-alpha/u) and average its
nonconstant Fourier terms. For |alpha|>1, factor out alpha and use the
same calculation. For |alpha|=1, rotate to alpha=1 and approach from
inside the disk. For 1/2<=r<=1 and |theta|<=pi,
|e^{i theta}-r|^2=(1-r)^2+2r(1-cos theta) is bounded below
by a positive constant times theta^2. The positive part of
log|e^{i theta}-r| is uniformly bounded; its negative part is
dominated by an integrable constant plus |log|theta||. Dominated
convergence therefore gives the value zero. This proves (2.5),
including boundary roots.
If P has integer coefficients, its nonzero leading coefficient has
absolute value at least one. Consequently its logarithmic mean is
nonnegative.

The hypothesis on h_0 gives a finite real number
L=integral log|h_0|. Indeed, its positive part is integrable by the L2
bound; its negative part is integrable by the explicit logarithmic
hypothesis. Also h_0 is nonzero almost everywhere.

Suppose P_N is not the zero polynomial. Its finitely many circle zeros
and the null set where h_0 vanishes do not affect the integral. The
arithmetic--geometric mean inequality for the N singular values gives

$$
\frac1N\log|\det D_N(u)|
 \leq \log\!\left(\frac{\|D_N(u)\|_*}{N}\right).
$$

The left side is integrable by (2.4)--(2.5). The positive part on the
right is integrable since log^+ x <= x and (2.3) is finite; its negative
part is bounded by the integrable negative part of the left side.
Thus integration and the concavity inequality for log are legitimate,
and give

$$
2L+\frac1N\int\log|P_N|
 \leq \int\log\!\left(\frac{\|D_N\|_*}{N}\right)
 \leq \log\delta_N.
$$

In particular, every nonzero P_N forces the fixed lower bound

$$
\delta_N\geq e^{2L}>0.
\tag{2.6}
$$

By (2.3), all sufficiently large N violate (2.6). Their P_N therefore
vanish identically as polynomials. If delta_N=0, then D_N=0 almost
everywhere, and (2.4), h_0 != 0 almost everywhere, and polynomial
uniqueness give the same conclusion directly.

This is a common eventual bound on the sizes of the nonzero polynomial
determinants. It is not a pointwise assertion of rationality with orders
depending on u. No initial convergence assumption on the formal F was used.

## 3. Leading Hankel determinants and the first residual

Work over K=Q(u). Set Delta_0=1 and let Delta_r denote the leading
Hankel determinant of size r. Suppose some positive Delta_r is nonzero
and choose r maximal. Such a maximum exists by Section 2.
The nonsingular matrix H_r determines unique q_0,...,q_{r-1} in K by

$$
f_{i+r}=\sum_{k=0}^{r-1}q_k f_{i+k}
\quad (0\leq i<r).
$$

Define e_i=f_{i+r}-sum_{k<r}q_k f_{i+k} for every i>=0.
If the residuals are not all zero, let ell be their first nonzero
index. Then ell >= r.

In H_{ell+1}, retain columns 0,...,r-1 and replace each column j>=r
by its original value minus sum_{k<r}q_k times original column j-r+k.
This is multiplication on the right by a unit upper triangular matrix,
so it preserves the determinant. Its entry in row i, column j>=r
is e_{i+j-r}. When i<r, its index is at most ell-1, so the upper
right block is zero. The upper left block is H_r.

Let m=ell-r+1. In the lower right block write i=r+a, j=r+b, where
0<=a,b<m. Its entry is e_{r+a+b}; it vanishes for a+b<m-1 and
equals e_ell on the antidiagonal a+b=m-1. Reverse these m columns:
the result is triangular with diagonal e_ell. Therefore

$$
\Delta_{\ell+1}
 =\Delta_r\,(-1)^{m(m-1)/2}e_\ell^{\,m}\ne0.
\tag{3.1}
$$

This contradicts maximality of r. All residuals vanish, and

$$
\left(1-\sum_{k=0}^{r-1}q_k s^{r-k}\right)
       \sum_{n\geq0}f_n s^n
$$

is a polynomial in s of degree less than r. This proves rationality
over K.

If every positive Delta_r is zero and a first nonzero coefficient
f_ell existed, H_{ell+1} would have zeros before its antidiagonal and
f_ell on that antidiagonal. Its determinant would be
(-1)^{ell(ell+1)/2} f_ell^{ell+1}, a contradiction. Thus this case
is precisely the zero series. Initial zero coefficients, intervening
zero leading determinants, and polynomial series are all covered.

## 4. From a nonzero bidisk Hardy multiplier to the parameter hypotheses

An H2 bidisk function has square-summable coefficients h_{t,m}.
Let r be the least time index with a nonzero spatial coefficient
function. Division by s^r preserves its H2 norm. Since F has no
negative time powers and g=hF, g has the same initial zero time rows;
division by s^r preserves its H2 norm too. The new time-zero
coefficient h_0(u) is a nonzero H2 function of one variable.

Here is a direct proof of the required boundary logarithm fact. Remove
the finite power of u at the origin from h_0, obtaining q with
q(0)!=0 and finite H2 norm B. This changes neither the boundary modulus
nor the H2 norm. For each rho<1, one-variable Jensen gives

$$
\int\log|q(\rho u)|\geq\log|q(0)|.
$$

This inner-circle inequality can be obtained by factoring the finitely
many zeros in that closed disk and applying the harmonic mean property
to the logarithm of the zero-free quotient; the root means in (2.5)
give the nonnegative zero contributions. A zero on the chosen circle
has the same integrable logarithmic singularity as in Section 2.

Also integral log^+|q(rho u)| <= integral |q(rho u)| <= B.
Consequently

$$
\int\log^-|q(\rho u)|\leq B-\log|q(0)|.
\tag{4.1}
$$

The radial functions converge in L2 to their square-summable Fourier
boundary series: this follows directly by summing
|q_m|^2(1-rho^m)^2. Choose a radial sequence along which they also
converge almost everywhere. Fatou applied to log^- and (4.1) proves
finite negative logarithmic integral of the boundary value. Its
positive logarithmic integral is finite by L2. No unproved passage of
the whole logarithmic integral through a limit is needed.

Each spatial coefficient h_t and g_t has an L2 boundary value, and
Parseval gives

$$
\sum_t\|h_t\|_2^2=\|h\|_{H^2(\mathbb D^2)}^2,
\qquad
\sum_t\|g_t\|_2^2=\|g\|_{H^2(\mathbb D^2)}^2.
$$

For any fixed time coefficient, multiplication by each of the finitely
many spatial polynomials f_{t-j} commutes with the L2 radial limit.
One can see this from their uniform convergence on the closed circle
and their uniform boundedness. Thus the finite coefficient product
relation passes to the boundary. There are countably many relations,
so one common null set suffices. Sections 1--3 apply and prove the
bidisk conclusion of L4404.

## 5. Rationality for one actual shortcut orbit

Let x_t be the fixed positive integer orbit in L4405. Its graph
series is analytic on the bidisk: on any smaller time disk |s|<=rho<1,
the terms are bounded in absolute value by rho^t whenever |u|<1.

If the orbit is bounded, a repeated state exists and determinism gives
eventual periodicity. If x_{t+p}=x_t for all t>=K, then

$$
F(s,u)=\sum_{t=0}^{K-1}s^t u^{x_t}
       +\frac{s^K\sum_{r=0}^{p-1}s^r u^{x_{K+r}}}{1-s^p}.
\tag{5.1}
$$

Hence F is rational over Q(u).

Conversely, if a positive integer orbit is unbounded, it cannot repeat
a state: repetition would make its tail periodic and its entire orbit
bounded. An injective sequence of positive integers eventually leaves
each finite set, so x_t -> infinity.

For a branch word epsilon_0,...,epsilon_{j-1} in {0,1}, where one
denotes an odd step, a direct composition gives

$$
x_{t+j}=\frac{a^o x_t+B_w}{2^j},
\quad
o=\sum_{i=0}^{j-1}\epsilon_i,
\quad
B_w=c\sum_{i=0}^{j-1}
       \epsilon_i 2^i a^{\sum_{k=i+1}^{j-1}\epsilon_k}.
\tag{5.2}
$$

For each fixed j>=1,

$$
|a^o-2^j|\geq1,\qquad
|B_w|\leq\sum_{i=0}^{j-1}2^i a^{j-1-i}
       =\frac{a^j-2^j}{a-2}.
$$

The first inequality uses that a is odd and 2^j is even. Therefore,
uniformly over all the finitely many length-j branch words,

$$
|x_{t+j}-x_t|
 \geq \frac{x_t-(a^j-2^j)/(a-2)}{2^j}
 \longrightarrow\infty.
\tag{5.3}
$$

If F is rational over K=Q(u), its formal expansion at s=0 gives,
after clearing its denominator and then clearing denominators in u,
a nontrivial fixed recurrence

$$
\sum_{k=0}^q q_k(u)u^{x_{t-k}}=0
\tag{5.4}
$$

for every sufficiently large t, with q_k in Q[u]. A rational power
series can be represented with denominator nonzero at s=0 by
cancelling common powers of s first. Thus this inference does not
require evaluating a denominator at exceptional points of the circle.

Let D be the largest degree of the nonzero q_k. Their nonzero terms
in (5.4) have spatial exponent supports in [x_{t-k},x_{t-k}+D].
For every pair of different indices, (5.3) applied at the earlier
time implies that the starting exponents eventually differ by more
than D. There are only finitely many pairs. All these support
intervals are therefore disjoint for large t. Nonzero polynomials
with disjoint monomial supports cannot sum to zero. A recurrence
with only one nonzero term is also impossible. This contradiction
proves that a rational graph series cannot come from an unbounded
orbit of the stated map.

The finite-state and finite-word arguments apply to this one orbit.
They use no density claim, formal parity tape, or 2-adic orbit.

## 6. Normalized polynomial fits: a coefficient construction of the limit

Let k_j=h_j F_{N_j}, and suppose the combined squared H2 norms are
bounded by C. Regard both polynomials as arrays indexed by (t,m) in
the nonnegative integers. Every coordinate is bounded. A diagonal
subsequence makes every coordinate of both arrays converge.
For every finite coordinate set, the sum of the squared limits is
at most C. Increasing the finite sets shows that the two limiting
arrays H and G are square summable, with combined squared norm at
most C. They define H2 functions h and g.

The constant coordinate of every h_j is 1, so h(0,0)=1. For each
fixed t,m and every j with N_j>t, the product coefficient is

$$
(k_j)_{t,m}
 =\sum_{\substack{0\leq r\leq t\\x_r\leq m}}
       (h_j)_{t-r,m-x_r}.
\tag{6.1}
$$

The sum is finite and its indices are independent of j. Passing to
the coordinate limit proves that G is the coefficient array of hF.
Since F is analytic on the bidisk, this is also the analytic identity
g=hF. Section 4 now applies.

This reconstruction avoids any assertion that weak convergence
preserves a general product. It uses only finite coefficient sums,
one fixed orbit, and the preserved constant coordinate. It proves
(iii) => (ii) using L4404.

## 7. Time outer factors and a nonvanishing weak-star limit

Choose N_j -> infinity with M_{N_j}<=C. For each N and u on the
circle put L_N(theta,u)=log(1+|F_N(e^{i theta},u)|^2). It is a smooth
real function of the two angles, with
0<=L_N<=log(1+N^2). The displayed outer construction in the subject is

$$
b_N(s,u)=
\exp\left[-\frac12\int_{\mathbb T}
       \frac{\zeta+s}{\zeta-s}L_N(\zeta,u)\,d\zeta\right].
\tag{7.1}
$$

Here integration notation denotes normalized angular measure.
For |s|<1 the integrand is measurable in u, analytic in s, and
bounded on smaller time disks. The real part of its kernel is the
Poisson kernel, so |b_N|<=1. For fixed N, write the time Fourier
coefficients of L_N as c_l(u). Smoothness gives absolute summability
of these coefficients, uniformly in u for that fixed N. The integral
in (7.1) is c_0(u)+2 sum_{l>=1} c_l(u)s^l. Its time-boundary real
part is L_N, since c_{-l} is the conjugate of c_l. Thus taking
boundary values in (7.1) gives

$$
|b_N(e^{i\theta},u)|^2
  =\frac1{1+|F_N(e^{i\theta},u)|^2}.
\tag{7.2}
$$

Thus |b_N F_N|<=1 on the time boundary and, by the maximum principle,
in the time disk for every u. Only these bounds are needed uniformly
in N; no uniform smoothness assertion is used.

Both boundary functions lie in the unit ball of L-infinity(T^2).
A common weak-star subsequence exists: test against a countable
dense subset of L1(T^2), extract convergent scalar coordinates,
and extend the resulting bounded functionals to all of L1.
Call the limiting boundary functions h and g. Negative time Fourier
coefficients are zero before the limit and remain zero after it.
Taking a time Fourier coefficient is weak-star continuous, since
its pairing against a spatial L1 function is a pairing against a
function in L1(T^2).

The functions h and g belong to L2(T^2) with norm at most one.
Parseval and the absence of negative time frequencies give

$$
\sum_{t\geq0}\int|h_t|^2\leq1,\qquad
\sum_{t\geq0}\int|g_t|^2\leq1.
\tag{7.3}
$$

For fixed t, once N_j>t the time coefficient identity is

$$
(b_{N_j}F_{N_j})_t
 =\sum_{r=0}^t (b_{N_j})_r u^{x_{t-r}}.
$$

Each multiplier on the right is fixed and bounded on the spatial
circle. Multiplication by it preserves weak-star convergence,
because it sends L1 test functions to L1 test functions. Hence
g_t=sum_{r=0}^t h_r u^{x_{t-r}}. All these countably many
equalities hold off one null set.

It remains essential to keep h_0 from disappearing. The construction
fixes its phase before the limit:

$$
v_j(u):=(b_{N_j})_0(u)
       =\exp\left[-\frac12\int L_{N_j}(\theta,u)\,d\theta\right]
       \in(0,1].
$$

Moreover integral -log v_j=M_{N_j}/2<=C/2. Their weak-star limit
h_0 is real and lies in [0,1], since this order interval is
weak-star closed.

For measurable 0<=v<=1, define J(v)=integral -log v, with the value
infinity allowed. The scalar identity

$$
-\log x=\sup_{q>0}(1+\log q-qx)
$$

implies the functional identity

$$
J(v)=
\sup_{\substack{q\text{ bounded, measurable, simple}\\q\geq1}}
  \int(1+\log q-qv).
\tag{7.4}
$$

To verify the reverse inequality in (7.4), choose
q_M(u)=min(M,1/v(u)), assigning M when v=0. The resulting
integrands are nonnegative and increase to -log v as M increases.
Approximate q_M uniformly by simple functions in [1,M]; the
integrand is uniformly continuous as a function of q on that
interval. Monotone convergence then gives (7.4).

Each functional inside the supremum is weak-star continuous.
Therefore J is weak-star lower semicontinuous on [0,1], and

$$
\int-\log h_0\leq\liminf_j\int-\log v_j\leq C/2.
\tag{7.5}
$$

In particular h_0>0 almost everywhere and its logarithmic mean is
finite. Equations (7.3), (7.5), and the coefficient relation are
exactly the parameter hypotheses of L4404. This proves (iv) => (ii).
There is no step asserting analyticity in u, and no evaluation at
a selected boundary point of u.

## 8. Exact finite-prefix energy and the logarithmic inequality

Assume x_{t+p}=x_t for t>=K, with K>=0 and p>=1. Let h=1-s^p.
Its squared H2 norm is 2. If N>=p, the time coefficients of hF_N
are:

- u^{x_t} for 0<=t<p;
- u^{x_t}-u^{x_{t-p}} for p<=t<N;
- -u^{x_{t-p}} for N<=t<N+p.

The initial and terminal groups each have p rows. In the middle,
all rows with t>=K+p vanish. A remaining difference has squared
spatial norm either zero or two, because distinct integer monomials
are orthogonal on the circle. Thus the exact energy is

$$
\|hF_N\|_2^2
 =2p+2\,\#\{t:p\leq t<N,\ x_t\ne x_{t-p}\}
 \leq 2p+2\min(K,N-p).
\tag{8.1}
$$

If N<p, the two translated time blocks are disjoint and the energy
is exactly 2N. These formulas prove the stated bound

$$
\|h\|_2^2+\|hF_N\|_2^2\leq2+2K+2p
\quad\hbox{for every }N\geq1.
\tag{8.2}
$$

For completeness, the iterated Jensen argument tolerates all the
polynomial boundary zeros in the subject. Let H(s,u) be a polynomial
with H(0,0)=1, and put q(u)=H(0,u). This is a nonzero polynomial with
q(0)=1. For u outside its finitely many circle zeros, Jensen in s gives

$$
\int_{\mathbb T}\log|H(s,u)|\,ds\geq\log|q(u)|.
$$

The positive logarithmic part of H is uniformly bounded on T^2.
The displayed inequality bounds the integral of its negative part
in each slice by that constant minus log|q(u)|. This upper bound
is integrable in u by one-variable polynomial factorization.
Tonelli followed by Fubini is therefore legitimate. Jensen in u gives

$$
\int_{\mathbb T^2}\log|H|\geq\int_{\mathbb T}\log|q|
 \geq\log|q(0)|=0.
\tag{8.3}
$$

The logarithm of |H|^2(1+|F_N|^2) is integrable, so concavity of
log now gives

$$
\log\left(\|H\|_2^2+\|HF_N\|_2^2\right)
 \geq 2\int\log|H|+M_N
 \geq M_N.
\tag{8.4}
$$

Together, (8.2) and (8.4) give (i) => (iii) and (i) => (iv).
They also explicitly account for every terminal time coefficient.

## 9. Composition and scope

Sections 1--4 establish the two L4404 implications from their stated
hypotheses. Section 5 gives (i) <=> (ii) for the actual shortcut orbit.
Sections 6 and 7 give (iii) => (ii) and (iv) => (ii), respectively,
consuming the appropriate L4404 conclusion. Section 8 gives
(i) => (iii),(iv) and the quantitative energy assertion.

No constant uniform over different starting integers is established.
No Hardy estimate for an unbounded orbit is assumed to hold without
its explicit analytic hypothesis. The implications establish no
unconditional conclusion about whether a general orbit is bounded.
