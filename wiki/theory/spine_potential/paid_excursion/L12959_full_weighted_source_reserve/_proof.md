---
name: theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve/_proof
title: "L12959: Full weighted source minors and simultaneous border payment"
desc: "Full weighted source minors and simultaneous border payment."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12959: Full weighted source minors and simultaneous border payment

***

## Complete original-source system

Let X_n=T^(4n)(m), O_n count odd steps up to 4n, and
16 X_(n+1)=3^(O_(n+1)-O_n)X_n+b_n. In this page lambda_j means the
four-block coefficient 3^O_j/16^j. Set Gamma_j=X_j/lambda_j and
h_j=Gamma_(j+1)-Gamma_j. The raw integer carry matrix is

    Araw_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)),
    0<=i<h, 0<=j<=K.

All exponents are nonnegative. Divide each nonzero row by its full gcd
to obtain A; this changes no kernel. The final state is X_(h+K).
The critical coefficients associated to an integer vector c are
beta_j=c_j lambda_j/S, with the actual S=sum c_jX_j!=0. They have source
one and kill the h normalized carry rows precisely when A c=0.

For completeness, the binary payment follows by transporting
c_j(i)=c_j3^(O_i+O_j-O_(i+j)). If all h carry rows vanish, the corresponding
sum S_i satisfies 16^h S_h=3^O_h S. Here S_h belongs to Z[1/3], hence is
2-adically integral, so 16^h divides the ordinary integer S. The raw
identity and paid endpoint are those of
[[theory/spine_potential/paid_excursion/L11425_normal_width_original_kernel/_index|L11425's original-source transport]].

## Positive Gram sums, including every overlap

Use the inner product with weights w_j=(j+1)^(-2). There are nonzero
row factors R_i with h_(i+j)=R_i A_(i,j)/lambda_j. Thus the carry Gram
determinant is det(A diag(z) A^T) times the product of R_i^2, where
z_j=w_j/lambda_j^2. Cauchy--Binet gives

    D=sum_(|I|=h) det(A_I)^2 product_(j in I)z_j>0.

The same expansion for the augmented source-and-carry Gram matrix has
integer matrix [X;A]. Its determinant on J, expanded along X, is
X dot v^J=t_J S_J, with the same sign convention in both expressions.
The row-factor product cancels. The quotient of the augmented Gram
determinant by the carry Gram determinant is the squared source
distance, hence d=N/D. By
[[theory/spine_potential/paid_excursion/L12953_hilbert_energy_and_carry_accounting/_index|L12953's exact source-distance formula]],
E=1/d. If N=0 the source is infeasible, not a zero-cost certificate.
If rank A<h, the displayed rank-h determinant formula is inapplicable;
one may first choose an independent row basis, or use the projector
formula directly. No inverse of a singular Gram matrix is used.

For each nonzero cofactor vector also put

    Z_J=product_(j in J)z_j * sum_(j in J)(v_j^J)^2/z_j,
    d_J=(t_J S_J)^2 / sum_(j in J)(v_j^J)^2/z_j.

Deleting j from J leaves its h-minor. Every h-subset has exactly
K+1-h extensions, so

    sum_J Z_J=(K+1-h)D,
    d=(K+1-h) weighted_mean_(Z_J)(d_J).                 (1)

Source-zero subsets have d_J=0 and remain in (1). No independence of
overlapping records is assumed.

## Exact integer source image and what a lower bound discards

Let Lambda=ker_Z A and nu>0 generate X(Lambda). To derive its formula
at this full-rank scope, use integer unimodular row and column changes
to put A in Smith form [diag(s_1,...,s_h),0]. Its h-minor gcd is
product s_i. The augmented h+1-minor gcd is that product times the gcd
of the transformed source coordinates on the zero columns. Those
columns form a Z-basis of Lambda, so the latter gcd is exactly nu.
Unimodular changes preserve both determinantal gcds. Therefore

    nu=gcd_(|J|=h+1)det([X;A]_J) / gcd_(|I|=h)det(A_I).

This also explains the source-image formula in L12938; no nonsingular
leading square bank is assumed here. The transport above gives 16^h|nu.
Every nonzero S_J is a nonzero integer multiple of nu, whence

    d>=nu^2 M/D,  E<=R=D/(nu^2 M),
    Q=N/(nu^2 M)
      =weighted_mean_(t_J^2 product z_j, S_J!=0)((S_J/nu)^2)>=1,
    E=R/Q.                                             (2)

The full actual-source quotients are the exact factor lost in using
divisibility alone. Computing Q at each height reconstructs E; it does
not bound it along an infinite native orbit.

## Complete row-and-column update

Let d be the old squared source distance, d_w that after full widening,
and d' that after adding the next row at the widened bank. Set
A=d_w-d>=0 and B=d_w-d'>=0. For feasible old and new sources,

    E_new-E_old=(B-A)/(d d'),
    (E_new-E_old)_+=(B-A)_+/(d d').                      (3)

For one added column, suppose the old carry rows are independent, let
M_ik=sum_(j<=K)w_j h_(i+j)h_(k+j), and solve
M a=(sum_(j<=K)w_j h_(i+j)Gamma_j)_i. With
v_i=h_(i+K+1), r=Gamma_(K+1)-a dot v and w=(K+2)^(-2), completing the
square in the old least-squares problem gives

    A=w r^2/(1+w v^T M^(-1)v).                          (4)

Formula (3), not a bound on B alone, is the required net payment.
L12956 asks for (B-A)_+<=C_m I_h d d' eventually on a chosen native
width schedule. The formulas here do not provide that inequality.

## Varying the original only as a finite diagnostic

For a fixed finite literal word, formal translation m to m+delta
changes Gamma_j by delta and leaves carry rows fixed. If the residual
of the constant vector has squared norm a>0, completing the square gives

    d(m+delta)=a(m+delta-r_*)^2+e,  e>=0.               (5)

If a=0 the reserve is constant in delta and there is no unique vertex.
Positive integer lifts m+t16^(h+K) admit the same entire finite word,
so (5) has genuinely admitted finite tests. They do not reset the
original in an asymptotic argument. The source-image generator may
jump even while the real reserve follows this exact quadratic.

The evidence checks all minors, contents, source values, source images,
Gram distances, extensions and complete endpoints. It includes native
five with its own multiplier and negative 3x+1 cycles without importing
them into the positive domain. These identities by themselves are
compatible with those controls; positive integer admission must enter
any additional upper estimate.
