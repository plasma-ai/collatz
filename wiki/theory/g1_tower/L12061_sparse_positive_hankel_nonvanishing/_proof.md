---
name: theory/g1_tower/L12061_sparse_positive_hankel_nonvanishing/_proof
desc: "Author proof of every positive nondecreasing superexponential sequence has nested positive-definite sparse Hankel sections; complete positive H1 chains therefore admit nonvanishing source polynomials."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12061_sparse_positive_hankel_nonvanishing/_proof

***

## Scalar selection lemma

For every fixed integer C>=0, the ratios a_(2t)/a_(t+C)^2 are
unbounded above on every tail. Otherwise f(j)=log(a_j) would satisfy
f(2t)<=2f(t+C)+B eventually. Setting g(u)=f(u+2C), with t=u+C,
gives g(2u)<=2g(u)+B. Iterating along 2^k u bounds
g(2^k u)/(2^k u), contrary to f(j)/j tending to infinity.

Start with the positive matrix [a_0]. Suppose H=(a_(i+j)) on a
finite I is positive definite, and put C=max I. Adjoining t>C gives
the Schur complement a_(2t)-b^T H^(-1)b, where b_i=a_(t+i).
Monotonicity bounds every b_i by a_(t+C), and hence

    |b^T H^(-1)b| <= L a_(t+C)^2,
    L=sum_(i,j)|(H^(-1))_(i,j)| < infinity.

Choose t with a_(2t)/a_(t+C)^2>L. The Schur complement is positive.
Induction gives the asserted nested sets. This is an existence proof;
it gives no upper bound on the next chosen index.

## Complete-word application

All shallow steps are included in K_i,D_i,A_i. Full elimination gives
3^S_j M+T_j=2^N_j m_j. Put C_j=T_j/3^S_j. Then C_0=0 and

    C_(j+1)-C_j=2^N_j A_j/3^S_(j+1)>0,
    v_j(M)=(3/2)^S_j(M+C_j).

This sequence is positive and nondecreasing. Since D_i>=d_i and
d_i tends to infinity, S_j/j tends to infinity, and therefore

    log(v_j(M))/j >= log(3/2) S_j/j+log(M)/j -> infinity.

The scalar lemma makes det(v_(i+j)(M)) positive on nested sparse
sets. Multiplying row i by 2^S_(i+max I) clears every denominator,
because S is nondecreasing. This produces an integer polynomial Q_I of
degree at most |I|. Dividing its positive coefficient gcd preserves
nonvanishing at the same original M. Indices may depend on M, but the
polynomial coefficients are obtained solely from the complete word.

A nonzero constant polynomial is possible under the conclusion of this
argument. Positive degree, a useful degree bound, and coefficient height
are separate obligations of any source-height supplier.

## Simultaneous coefficient positivity for toll-one runs

For run lengths r_j, define sigma_j=sum_(l<=j)r_l and

    c_j=2^(j+sigma_j)/3^sigma_j,
    tau_(-1)=0,
    tau_j=3^r_j tau_(j-1)+2^(j+sigma_j-r_0),
    a_j=(3/2)^sigma_j, b_j=tau_j/2^sigma_j,
    C_j=b_j/a_j=2^(-r_0)sum_(l<=j)c_l.

If r_j tends to infinity, c_(j+1)/c_j=2(2/3)^r_(j+1) tends to zero.
Thus 0<C_0<=C_j<=C_infinity<infinity, while a_j is nondecreasing
and log(a_j)/j tends to infinity. Begin with I={0}; both coefficient
matrices [a_0] and [b_0] are positive definite. At a later extension,
the same cofinally unbounded ratio a_(2t)/a_(t+C)^2 makes both Schur
complements positive: b_(2t)>=C_0 a_(2t), whereas
b_(t+i)<=C_infinity a_(t+C). The old inverse-matrix constants are
finite and fixed at this step. This selection depends only on the word.

For the resulting positive-definite matrices A_I,B_I,

    det(M A_I+B_I)=det(B_I) product_(k=1..n)(1+lambda_k M),

where the lambda_k are the strictly positive eigenvalues of
B_I^(-1/2)A_I B_I^(-1/2). Every coefficient is positive and the degree
is n. Positive denominator clearing and full primitive reduction retain
these signs.

## What remains to be proved

Nonvanishing removes one obstruction for this nonlinear construction.
It does not establish the small-height or coherent-field hypotheses of
a different moving-target theorem, nor a useful price for signed-center
components. For these polynomials the exact source-class divisor nu and
primitive height H give log2 M>=(nu-log2 H)/degree only when degree is
positive. A cofinal unbounded lower bound for that ratio remains open.

Positivity of A_i is decisive in the complete-word application: it gives
v_j(M)>=(3/2)^S_j M. The negative-toll cycle has cancellation and does
not meet this growth premise. Positive multiplier-five chains may meet
the lemma too; nonvanishing alone has no ternary-specific closing power.
