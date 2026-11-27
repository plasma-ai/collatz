---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/balanced_filters
title: "Balanced filters and the precise limits of determinant estimates"
desc: "Exact signed filter factorization, a large finite primitive row, and corrections to overly strong height obstructions."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Balanced filters and the precise limits of determinant estimates

***

Use W_j=X+q_j in
[[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_index|the normalized full-source coordinates]].
An integer filter sum_l p_l W_{j+l} preserves a nonzero real limit and
zero two-adic limit when sum p_l is nonzero. For each fixed filter and
fixed stride the two-place recurrence argument gives cofinal nonvanishing.
It gives no uniform assertion for a stride changed with the order.

## Balanced pairs and a small-integer determinant

Let e_i=1 and concatenate pairs 23 or 32. Write epsilon_j=1 for 23,
zero for 32, lambda=128/243, c=2^{2-k_0}, h=k_0-2, and
delta_j=epsilon_j-epsilon_{j+1}. Direct summation gives

\[
q_{2m}=\frac c{243}\sum_{j<m}\lambda^j(34+9\epsilon_j).
\]

For F_m=128W_{2m}-243W_{2m+2},

\[
F_0=-115X-c(34+9\epsilon_0),\qquad
F_{m+1}-F_m=9c\lambda^{m+1}\delta_m. \tag{1}
\]

Put n=r-1, Z_{ij}=128delta_{i+j+1}-243delta_{i+j} for 0<=i,j<n,
H=det Z, and J=delta^T adj(Z)delta, with delta=(delta_0,...,delta_{n-1}).
The complete affine determinant is

\[
\det(F_{i+j})_{i,j<r}
=\frac{2^{7n^2-h(n+1)}}{3^{5n^2+3n}}
 \left[-115\,2^h HX-\{(34+9\epsilon_0)H+1152J\}\right]. \tag{2}
\]

Subtract adjacent rows and then adjacent columns, retaining the first row
and column. The lower block consists of second differences of F. By (1),
factor 9c lambda^{i+j+1}/243 from that block's entries; the first-row and
first-column differences are 9c lambda^{j+1}delta_j. The bordered
determinant formula gives (2) after collecting powers of two and three.
Equivalently define J as minus the determinant of the block matrix with
Z, delta and zero in its four blocks. This proves the polynomial identity
also when H=0, without division by H. Entries of Z have magnitude at
most 371, making the exact computation practical.

For f_j=128W_j-243W_{j+2}, the same burst identities give
f_{2j+1}=f_{2j+2}. With g_j=f_{2j}, parity ordering followed by block
subtraction gives

\[
H_{2s}(f)=\det(g_{i+j}-g_{i+j+1})_{i,j<s}\,H_s(g_{j+1}),
\]
\[
H_{2s+1}(f)=H_{s+1}(g)\,
 \det(g_{i+j+1}-g_{i+j+2})_{i,j<s}.
\]

The difference factors are source-free and explain large cancellable odd
content. Their valuations remain in any comparison of the certificates.
The evidence checks these identities at three rational values of X, twelve
words and orders 2 through 10, and checks (2) as a full rational identity.

The retained balanced word gives at order r=1500 a primitive signed row
with certificate 20992, height of 17466 bits, and gain strictly above 3526
bits by integer comparison. Its two coefficients have the same sign, so
the row cannot vanish at a positive source. This is a finite calibration;
it neither supplies an asymptotic rate nor an infinite positive realization.
The same exact code tests orders 2,3,6,12,40,320 and 1500.

## Exact correction to lower-bound proxies

For D_r(X)=det(X+q_{i+j})=AX+B, let m be the least common denominator
of A,B and g=gcd(mA,mB). If nu is a determinant valuation certificate,
the primitive row gain is exactly

\[
G=\nu-\log_2m-\log_2(|A|+|B|)+\log_2(g_{\rm odd}). \tag{3}
\]

If m divides 3^M and P=nu-M log_2 3-log_2(|A|+|B|), then

\[
G=P+\log_2(3^M/m)+\log_2(g_{\rm odd})\ge P.
\]

A negative P is a negative lower bound, not an upper bound on G.
A slope-only proxy also omits log_2(1+|B/A|). Quadratic-order cancellation
in one Hadamard estimate therefore proves no universal determinant barrier.

Let u_j=q_{j+1}-q_j, sigma=sum u_j when convergent, and T_j=sigma-q_j.
Adjacent row and column differences show A=det(u_{i+j+1}-u_{i+j}) of
order r-1. Evaluating D at -sigma gives the exact tail identity

\[
D_r(X)=A(X+\sigma)+(-1)^r\det(T_{i+j})_{i,j<r}.
\]

It retains the full intercept, which cannot be dropped from the price.
Likewise no universal ceiling on meromorphic continuation radii follows
from the real geometric decay: the actual positive 3x-1 cycle through 5
has W_j=(8/9)^j and a rational generating function meromorphic on every
finite disc. It misses the required nonzero real limit.

## Cylinder and finite recurrence boundaries

The certificate ceiling itself is valid. Let a be the largest entry
depth. Every shift V' congruent to V modulo 2^a preserves the lower
entry valuations, so v_2(D(V'))>=nu. Subtract the values at V and
V+2^a to obtain v_2(A)>=nu-a; then B=D(V)-AV gives the same bound
for B. Odd denominator clearing preserves it, so v_2(g)>=nu-a and
the primitive certificate nu-v_2(g) is at most a.

The fact that a primitive certificate is at most a retained conductor
depth does not put its root in the full-depth cylinder. The native source
n_0=763, V=191 starts k=2,2,3 with e=1. Its order-two determinant is
-(X+1)/81; a_2=7 but v_2(V+1)=6. The root -1 agrees only modulo 64,
not modulo 128. The evidence checks the complete guards and coefficients.

If H_r is nonzero and H_s=0 for r<s<=R, the recurrence fitted to the
first r equations holds through starting index R-1. A first nonzero
residual at ell<R would make H_{ell+1} nonzero by the antitriangular
argument used in L8177. Difference equations then hold only through
R-2. Finite zero runs do not prove eventual recurrence.

The [rectangular-image construction](_index.md) retains these restrictions
and changes the quantitative question from one large square determinant
to a selected image of a kernel with slack.
