---
name: theory/g1_tower/L11755_pade_contact_metric_transport/_proof
desc: "Full integer Pad\u00e9 coordinates and a uniform symbol bound reduce paid contact separation to two explicit size estimates."
tags: []
sources: []
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:35:00Z
---

# theory/g1_tower/L11755_pade_contact_metric_transport/_proof

***

## Coordinates and normality

Write Delta(U,V)=det(U,V)/X^T, where det(U,V)=Q_U R_V-Q_V R_U.
It is an integer polynomial for two contacts. Three vectors in a
two-dimensional polynomial space give the exact identity

    delta U = Delta(U,U_2) U_1 - Delta(U,U_1) U_2.

A reduced basis of the rational contact module has grades g_1,g_2 whose
sum is T+1. One way to see the grade sum is to start from the module
basis (1,G),(0,X^T), of determinant X^T, and perform polynomial row
reduction with the shift defining grade max(deg Q,deg R+1). Distinct
shifted leading positions prevent cancellation in the determinant, so
its degree is g_1+g_2-1=T. Unimodular polynomial row reduction preserves
the determinant up to a nonzero constant. It also gives the predictable
degree property: the grade of F U_1+J U_2 is the maximum of the two
individual shifted grades.

K_c=0 forces both grades to be c+1. There are therefore precisely two
rational degrees of freedom at grade c+1, and every integer lattice basis
there is a rational constant change of such a reduced basis. Its
cross is a nonzero constant delta. The determinant identity bounds
coordinate degrees by b-1 at grade c+b. Conversely, the congruence in
the statement makes the displayed reconstruction integral, of the right
grade and a contact. Its coordinates are F,J. In particular,

    delta Delta(U,V)=F_U J_V-F_V J_U.

There is no selected-span saturation assumption. The congruence includes
every coefficient of both components.

More generally, clear the denominators of a reduced rational basis of
grades g_1,g_2. Its cross is still a nonzero integer constant. At grade n
at least max(g_1,g_2), use coordinate lengths n-g_1+1 and n-g_2+1.
The same identity and converse give the full coordinate lattice. For the
trace source, L11743 gives min(g_i)>=c-k, hence max(g_i)<=c+k+2<h.
Thus this structural version does not require diagonal normality.
It does not establish a size estimate for the new basis.

## Complete minor content

Let A_n=[epsilon_(i-j)] with n<=i<T and 0<=j<=n, so the Q parts of
K_n form its saturated integer kernel. Put g equal to the gcd of the
maximal minors of A_(c+1). The primitive Plücker vector of that kernel
is the Hodge dual of the row wedge divided by g. Pairing it with
 e_0 wedge y, y_i=epsilon_(T-i) for i>=1, computes the coefficient of
X^T in det(U_1,U_2), up to sign. A Laplace expansion therefore gives

    |delta|=|det A_c|/g.

Indeed, expand det[A_(c+1);e_0;y] along e_0; the remaining entries,
indexed by c+1<=i<=T and 1<=j<=c+1, become A_c after shifting both
indices by one. This accounts for the full maximal-minor content.

## Symbol and metric

Let V_t(z)=[U_1(z),U_2(z)/t]. On the unit circle its determinant has
absolute value |delta|/t. Its largest singular value is at most sigma_t
and its smallest is at least |delta|/(t sigma_t). Apply these inequalities
to the polynomial vector (F,tJ) and integrate around the circle.
Parseval, in BOTH Q and R components, gives

    |(F,tJ)|/(t sigma_t)<=||U||<=sigma_t |(F,tJ)|/|delta|.

The bound on sigma_t follows from |P(z)|<=sqrt(deg P+1)||P||.
Zero-padding proves the same assertion for unequal coordinate lengths.
Define D_t=t sigma_t^2/|delta|. Taking t=||U_2||/||U_1|| gives

    D_t<=2(c+2)||U_1||||U_2||/|delta|.

For a Gauss-reduced two-dimensional lattice basis,
||U_1||||U_2||<=(2/sqrt3)covol(K_(c+1)); this follows from
|<U_1,U_2>|<=||U_1||^2/2 and ||U_1||<=||U_2||.

## Conditional paid separation

Let s=2b and let L=N_b^(t). The linear reconstruction map has singular
values between alpha=1/(t sigma_t) and beta=sigma_t/|delta|.
Consequently covol(L)^(1/s)<=covol(K_h)^(1/s)/alpha, and

    lambda_s(K_h)<=D_t covol(K_h)^(1/s)
                     [lambda_s(L)/covol(L)^(1/s)].

L11745 bounds the logarithm of the covolume root by O(T).
The two stated hypotheses make the logarithm of the right side o(kT).
The complete lattice has evaluation rank two at every nonzero rational
clock by L10759 (its rational module basis has determinant delta X^T).
A full independent family at this bound must contain an evaluated
independent pair. This proves the implication, not its antecedents.
The identical argument works for unequal lengths if its distortion and
full coordinate balance are separately paid. No converse is claimed.

## A growing low-grade variant

Under normality A_c is nonsingular. For n=c+C', C'>=1, the rows of A_n
are a subset of those of A_c with extra columns, so are independent.
Apply the covolume proof of L11745 at this grade: the flipped circulant
has norm at most2^k+2; every maximal sign minor has the forced content
2^(T-n-1); and adjoining the low-product component has graph norm at
most sqrt(1+(n+1)^2). With rank2C' this gives

    log2 covol(K_(c+C')) <= 1+(T-c-C')log2(2^(k-1)+1)
                            +C'log2(1+(c+C'+1)^2).

Its mean logarithm is o(kT) whenever C' tends to infinity. The same
metric transport and balance assumption therefore give cheap separation
in this smaller lattice, which lies in K_h. Its evaluation image has
rank two since it contains U_1,U_2. For unequal basis grades, this
variant additionally requires n at least both grades; it cannot simply
be used before the second minimal direction appears.

## Top recursion and its range

Multiplication by X gives T_n subset T_(n+1). If those lattices agree,
subtract XW from U in K_(n+1), choosing W in K_n with the same top
pair. The remainder has zero top pair and belongs to K_n. Conversely,
the top map kills K_n, so K_n+XK_n has top image exactly T_n.

If every epsilon_i is odd and n<T, a vanishing high contact row gives
Q(1)=0 modulo 2. The coefficient r_(n-1) is therefore congruent to q_n.
The nested top lattices stay inside the parity lattice up to grade T-1.
Once equal, they remain equal and the recursion propagates. At n=T
this argument is invalid: (X^T,0) has top pair (1,0).

For coprime A,B and w=A/B, put S=(QG-R)/X^T and
E_n(U)=(B^nQ(w),B^(n-1)S(w),B^(n-1)R(w)). Then
E_(n+1)(U)=B E_n(U), E_(n+1)(XU)=A E_n(U).
Under the recursion the next image is BL+AL=L. This establishes image
stability without an estimate on a lift's norm.

## Elementary local clock tests

For coprime positive A,B, the primitive polynomial BX-A divides any
integer polynomial vanishing at A/B, by Gauss's lemma. Its constant
and leading coefficients force A|Delta(0) and B|lc(Delta). Thus for
the specified clocks, v_2(Delta(0))<2k+25, or
v_a(lc(Delta))<2k+18 for a=3 or5, is sufficient to exclude that root.
The leading coefficient here is the actual nonzero leading coefficient.
No local criterion supplies a cheap pair by itself.

For the odd trace source, Y=GQ modulo(X^T-1)=R+S is even coefficientwise.
The integral map psi(U)=(q_0,Y(0)/2) satisfies
Delta(U,V)(0)=-2 det(psi(U),psi(V)). Surjectivity of psi on the FULL
lattice, even when checked, does not bound the size of a pair realizing
its elementary directions.
