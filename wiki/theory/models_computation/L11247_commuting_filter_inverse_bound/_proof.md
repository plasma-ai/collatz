---
name: theory/models_computation/L11247_commuting_filter_inverse_bound/_proof
title: "A complete inverse from commuting filters"
desc: "Unit Toeplitz filters bound the entire integer family; sparse-period defects give an explicit exponential coefficient rate."
tags: []
sources: []
created: 2026-10-30T01:06:39Z
updated: 2026-10-30T01:06:39Z
---

# A complete inverse from commuting filters

***

Use the boundary factors, product-contact matrix C and lower jet shift S
of [[theory/models_computation/L11244_cofinal_useful_contact_families/_index|L11244's complete useful family]].
Here D=J+1, K=2J-1, and the word is long enough to determine every contact.
The native parameters are p=243, q=128, R=p-q=115, r=p/q,
y_i=115t_i-9 and original n=36t_0-5. Its strict primitive payer is

    81(y_0+1)^2 r^3 ||Q||_1 < (128/r)^K odd(g_Q),

where g_Q is the entire coefficient content of
(36 q^D)^2 Q(Y(n)). A source-dependent constant must refer to this same
positive ordinary original at every horizon. All statements here have
author standing only; finite checks supply no cofinal upper bound.

## Square selection

Keep D=J+1, K=2J-1 and the boundary factors L_i of L11244. Each factor is
nonzero at every positive native source: if e_(i-1)=0 it is Y_i>0; otherwise
it is Y_i-Y_t, nonzero because i!=t and the endpoints strictly increase.
Thus every P_a=L_i L_j is nonzero there.

Select any K independent product columns, let C_0 be their square contact
matrix, and let P_a,Z_a=L_i^- L_j be the selected products and shifts. Put

    delta=|det C_0|, A_0=delta C_0^(-1),
    B_0=A_0 S C_0,
    G_a=delta Z_a-sum_b (B_0)_(b,a) P_b.                 (R1)

These are integer quadratics with contact K. Their projection residuals F_a
are identically zero for a square basis, so only the shifted family is needed.
The proof of joint usefulness loses nothing: if u_a=P_a(Y), vanishing of
every G_a would give

    u^t [beta I-C_0^(-1) S C_0]=0.

This matrix is invertible, since beta=q/p!=0 and S is nilpotent. But u is
nonzero, indeed every component is nonzero. Hence some G_a is useful. The
complete coefficient payer is

    B_sq=4[delta+max_a ||(B_0)_a||_1].                  (R2)

The scalar is the selected determinant, not claimed to be the least scalar
of the whole product image. A square selection may be substantially more
expensive than a reduced inverse using all columns. No saturation refund is
assumed. The whole original polynomial and strict price remain exactly those
displayed above, with ||G_a||_1<=B_sq.

## Unit Toeplitz filtering

Let f(z) have real coefficients and f(0)=1, and put U=f(S). It is an
invertible unit lower triangular Toeplitz matrix and commutes with S. Set
T=U C_0. Then

    det T=det C_0,
    delta T^(-1) U=A_0,
    delta T^(-1) S T=A_0 S C_0=B_0.                    (R3)

Thus even a rational filter with arbitrarily large denominators introduces
no denominator into the actual endpoint family: those coefficients cancel
identically in (R3). We do not clear the filter's denominators and then
assert a refund. The original A_0 and B_0 are integral adjugate expressions
before any filter is chosen. This is specific to unit constant term and the
commutation with S. It also means filtering a fixed square selection does
not change its actual family or payer; its benefit is an estimate or a
different choice of columns.

Suppose every selected column of T has Euclidean norm at most M. Each entry
of B_0 is, up to sign, the determinant obtained by replacing one column of
T by S times another column. The shift does not increase its norm. Hadamard
therefore gives

    delta<=M^K, |(B_0)_(i,a)|<=M^K,
    B_sq<=4(K+1)M^K.                                  (R4)

This prices all K contacts, the shift similarity, the integer lift and the
endpoint coefficients simultaneously. It is stronger than a claim about
the image scalar alone. No independent logarithmic-height theorem enters.

Consequently a source-sensitive cofinal supply of normal blocks, unit
Toeplitz filters and K independent product columns with

    M <= mu < q/r = 128^2/243                          (R5)

would contradict the unchanged positive source after the complete original
price is paid. The polynomial K+1 is absorbed by the fixed strict rate
margin. This is a sufficient construction for the cofinal family metric.
Its cofinal hypothesis remains open and is not asserted equivalent to the
weaker full-image metric.

## Sparse periods with late defects

Here is a complete instance of (R4), including growing D and K. Let d>=5,
J=d-1, D=d, K=2d-3. Suppose the first2d letters consist of two copies of a
period-d binary mask with w ones and first bit1. Beyond that, through the
full required horizon, allow h binary flips at positions

    2d <= m <= 3d-4.

Assume the normality of H_J; all selected product contacts then have full
rank by L11244. Write the periodic generating function P(z)/(1-z^d) and
Q(z)=1-z^d. Choose the pivot t=1. The periodic part of Q L_i has numerator
N_i of degree at most d-2 and l1 norm at most2w. The actual flips have
signs epsilon_m in {-1,1}. Modulo z^K,

    Q L_i(phi)=N_i + sum_(m) epsilon_m z^(m-i).          (R6)

Indeed the reference correction has degree m-1>=2d-1>=K, and the second
term from Q multiplying a defect has degree m-i+d>=2d>=K. The remaining
defect degrees are at least d, disjoint from N_i. The coefficients of (R6)
are 0,+1,-1 and its support and l1 norm are at most s=2w+h. Hence

    ||Q L_i||_1<=s, ||Q L_i||_2<=sqrt(s),
    ||Q^2 L_i L_j mod z^K||_2<=s^(3/2).                (R7)

The last inequality is the elementary convolution bound
||ab||_2<=||a||_1||b||_2; truncation can only decrease the norm. Multiplication
by Q^2 is an integral unit Toeplitz filter. Thus every available column has
norm at most s^(3/2), and selecting independent columns in (R4) proves

    B_sq <= 4(K+1) s^(3K/2).                          (R8)

If 2w+h<=16, this gives B_sq<=4(K+1)64^K, with the strict native margin

    (q/r)/64 = 256/243 > 1.

For a fixed positive original, a sufficient raw contradiction threshold is

    324(y_0+1)^2 r^3 (K+1) < (256/243)^K.              (R9)

This ignores possible odd-content improvement only after retaining the
complete primitive original calculation. The one-flip sparse cubic family
of L11246 has s=7 and the better coefficient base7sqrt(7).

## Exact scope of the restricted class

The class has two initial copies of the period before any defect. Therefore
the old linear row Y_d-Y_0 already has contact d and positive value. At the
same source it forces

    q^d <= y_d-y_0 < (y_0+1)r^d,
    (q/r)^d < y_0+1.                                  (R10)

So cofinal such prefixes on one positive native source were already
excluded. The full inverse repair (R8) closes its construction and price
question, but it does not reduce the remaining distance to native
termination. These positive finite originals vary with the horizon. The
next attack must leave this periodic-prefix subclass or prove a cofinal
supplier on one unchanged original; merely enlarging this finite grid would
not do that.
