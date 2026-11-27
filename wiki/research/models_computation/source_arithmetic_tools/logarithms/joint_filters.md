---
name: research/models_computation/source_arithmetic_tools/logarithms/joint_filters
title: "The joint GE filter module and its useful-value price"
desc: "Exact quotient by zero identities, preserved primitive conductor, strict positive-cone counterexamples and the remaining signed useful-lift estimate."
tags: []
sources: []
created: 2026-10-29T04:29:51Z
updated: 2026-10-29T05:30:59Z
---

# The joint GE filter module and its useful-value price

***

Standing: author-recorded elementary derivations and explicit finite witnesses.
The uniform useful-lift estimate and GE_bin remain open. The complete target
and the other source interfaces are in [[research/models_computation/source_arithmetic_tools/logarithms/_index|the complete arithmetic sketch]].

## One source and two correction tapes

Put p=243, q=128, R=p-q=115, c=p+q=371 and lambda=p/q. One positive ordinary
source and its actual endpoints satisfy

    q y_(i+1)=p y_i+R e_i, e_i in {0,1}, y_i=115t_i-9.

The physical original is n=36t0-5, so y0=(115n+251)/36. Define

    A_i=y_i+e_i, Z_i=c y_i+q+R e_i,
    delta_i=e_i-e_(i-1), sigma_i=e_i+e_(i-1)-1.

Direct substitution gives

    q A_i=p A_(i-1)+q delta_i,
    q Z_i=p Z_(i-1)+q R sigma_i,
    Z_i-c A_i=q(1-2e_i),
    Z_(i+1)-Z_i=R(A_(i+1)+A_i).                         (1)

For N>=1 set F_N=A0+sum_(i=1)^N delta_i X^i and
G_N=Z0+R sum_(i=1)^N sigma_i X^i. Then

    (1-X)G_N-R(1+X)F_N
      =(2y0+1)(q-pX)+R(1-2e_N)X^(N+1).                (2)

All middle coefficients cancel by binary compatibility. At beta=q/p,
F_N(beta)=beta^N A_N and G_N(beta)=beta^N Z_N, so the last term is exactly
the actual endpoint correction, not a free error. For the infinite formal
series only the linear term remains on the right.

Dividing that formal identity by q-pX exposes the positive integer 2y0+1,
but loses the growing conductor. It is odd. In the native physical original,
its primitive affine numerator is 115n+269=18(230t0-17), of two-valuation one.
Neither free division nor differentiation preserves the valuation of a value
that vanished before the operation.

## Exact integer quotient and primitive price

For integral U,V of degree at most L and K>=1 correction windows, put
W=(X-1)U+115(X+1)V. The joint corrections are one half of W applied to
the centered digit tape h_i=2e_i-1. The complete result is proved in
[[theory/models_computation/L11231_centered_native_filter_price/_index|L11231, which supplies the exact quotient, terminal conductor and inverse-lift price]].
Its image consists of W with W(1) divisible by230, modulo a rank-L
module of identically zero endpoint forms. If H is the K by L+2 centered
window matrix, the joint correction rank is rank H and the kernel rank is
L+(L+2-rank H). The two tapes do not double the effective dimensions.

Write S_j=U(S)A_j+V(S)Z_j and E_j=W(S)(2y_j+1)/2. Then

    S_j=q E_j/R, q^K divides E_0, q^(K+1) divides S_0.

The final native endpoint supplies the extra q in the joint value.
The full primitive affine directions at the unchanged n agree. Every
centered W can be lifted after multiplication by230; the resulting joint
value is2qE_0, whose entire scalar is removed in primitive normalization.
The canonical inverse lift pays at most243/115 times H_lambda(W) in
H_lambda(U)+371H_lambda(V), independent of degree.

The forward weighted bounds used below are

    H_lambda(W)<=(1+lambda)(H_lambda(U)+115H_lambda(V)),
    |S_0|<=(y_0+1)(H_lambda(U)+371H_lambda(V)).

These follow by triangle inequality and A_i<=lambda^i(y_0+1),
Z_i<=371lambda^i(y_0+1). The constant inverse lift removes a conversion
loss; it gives no bound on the least useful centered class itself.

## A positive-coefficient shortcut is false

A nonzero u,v>=0 would give S0>0 automatically. Such a joint row need not
exist, even at L=2K and for an actual finite native word.

For m>=8 put a=m,b=m+1,K=a+b-1=2m,L=2K and let E_n count representations
n=ai+bj with i,j>=0. It is binary for 0<=n<ab. Let

    Z(X)=(1+X+...+X^(a-1))(1+X+...+X^(b-1)),
    z_j=[X^j]Z, n0=ab/2-K, e_i=E_(n0+i), 0<=i<=L+K.

The complete segment lies below ab. Since
Z(X)/[(1-X^a)(1-X^b)]=1/(1-X)^2 and Z is symmetric,
sum_j z_j E_(n+j)=n+K. Thus

    w_i=sum_j z_j(2e_(i+j)-1)=2i,
    sum_j z_j delta_(i+j+1)=1,
    sum_j z_j sigma_(i+j+1)=2i+1.

Taking the scalar product of (3) with z gives
sum u_i+R sum(2i+1)v_i>0 for every nonzero nonnegative pair, a contradiction.
This is an exact separating dual, not an absence found by a numerical solver.

Every finite binary word here has a native realization: solve

    y0=-R sum_(j=0)^(N-1) e_j p^(-j-1) q^j mod q^N,
    y0=106 mod115,

and take the least positive simultaneous representative. It yields the same
ordinary positive integer throughout the word and the native original
n=(36y0-251)/115. These originals vary with the word; they are not an infinite
fixed source and do not refute the source-dependent target.

The displayed family has a signed repair. The filter
F(X)=(X^a-1)(X^b-1), of degree a+b and coefficient norm four, annihilates its
whole fitted binary segment. It gives q^J|F(S)A0 with J=4m, using its complete centered terminal endpoint. A bounded real
shadow gives F(S)A0=(y0+d0)F(lambda)+error, 0<=d0<=1, |error|<=4. Since
F(lambda)=(lambda^a-1)(lambda^b-1)>0 and y0 F(lambda)>4, the value is positive.
Its full ceiling is (y0+1)(1+lambda^a)(1+lambda^b). Finite native realizations
pay that ceiling with their growing original; no contradiction follows.

## Positive-cone failure need not expose a degree-K+1 recurrence

For K=24,L=48 use

    z=(1,2,3,4,5,6,7,8,9,10,11,12,12,11,10,9,8,7,6,5,4,3,2,1)

and the 73-letter word

    0000001111110000001111111000001111111100001111111110001111111111010111111.

Its centered window values w_i are 0,2,...,82,86,88,...,100. Thus
w_(i+1)>|w_i| and the exact dual still excludes every nonzero nonnegative
joint row. In the binary matrix (e_(i+j)), the minor on rows
0,1,...,24,40 and columns 0,1,...,25 has determinant one. Hence no nonzero
rational recurrence of degree at most 25 fits the whole word. These two
checks require only the literal word and z above. The finite native source is
obtained by the same explicit simultaneous congruences; it is its own inverse
root. A short-recurrence fallback cannot be inferred from the separator alone.

## The surviving signed guard and exact open link

Extend a finite digit word arbitrarily to binary digits and set
d_i=(R/p)sum_(k>=0) e_(i+k)(q/p)^k in the real absolute value. Then 0<=d_i<=1
and y_i=lambda^i(y0+d0)-d_i over the actual finite range. Consequently, with
alpha=U(lambda)+371V(lambda),

    S0=(y0+d0)alpha+error,
    |error|<=||u||1+p||v||1.

The exact sufficient useful-value guard is

    y0|alpha|>||u||1+243||v||1.                         (8)

It can hold when no positive row exists. It is consistent with the quotient:
W(lambda)=(R/q)alpha. To obtain the desired integer contradiction it must hold
for the same row as the complete price

    (y0+1)(H_lambda(U)+371H_lambda(V))<q^(K+1),          (9)

or its exact primitive counterpart. A short vector, a nonzero image, a small
image index and an inexpensive useful row on a changing finite source do not
supply this conjunction at unbounded scales of one unchanged source.

The remaining attack is the weighted height of a useful selected class in the
centered binary recurrence lattice, retaining the source-zero hyperplane and
all denominators/content. The centered congruence and terminal-tail guards,
and a first-tested rational-slope repair, are in [[research/models_computation/source_arithmetic_tools/logarithms/centered_slope|the positive-slope useful-row problem]]. The
positive shortcut and the degree-K+1 fallback are refuted. The signed
construction is unrefuted and the uniform price is open. No assertion of
strictly weaker keystone standing is made.

## Scope of local barriers and controls

Every finite GE word is realized by an arithmetic progression of positive
sources. This obstructs a root-free bounded-window exclusion. It does not
prove that a source-sensitive global argument needs unbounded logarithmic
rank or a complete-history identity as its only possible proof. For example
the root-height shell H=1 contains only t0=1, and its initial residue 115
modulo128 already forbids any forward edge. Fixed-window certificates can use
that source fact at every later time. A qualitative finite C(H) is equivalent
to termination via the known conditional credit; that equivalence does not
rule out a construction of C(H).

More explicitly, if all native roots terminate, every root-height shell
contains finitely many finite histories. Taking the maximum of
M/(2^(kappa*r)P^(1+epsilon)) over that finite set gives a finite C(H)
for each fixed epsilon,kappa. Under termination this maximum is computable
by running every root to its stop. Conversely the specified sufficient
estimates of L11228 or L11229 imply termination in this block language.
This qualitative equivalence does not make a constructive bound impossible,
and it says nothing similar about a constant independent of H.

An ultimately periodic infinite digit word is excluded directly at one
positive integer source. If a period has length m and nonnegative deposit
B, then q^m y_next=p^m y+B. Repetition would force q^(mk) to divide
the fixed positive integer (p^m-q^m)y_0+B for every k. Removing a finite
initial segment does not change the contradiction. This supplies no theorem
forcing repetition on arbitrary binary words.

The conditional Taylor-radius calculation for
C(z)=sum_(k>=0)q^k t_k z^k also does not establish a general arithmetic
barrier. An infinite actual native trajectory would give real Taylor radius
1/p and two-adic Taylor radius q; after the first step its three-adic
Taylor radius is one. These follow from the source recurrence and the native
residues: the real coefficients are asymptotic to a positive multiple of
p^k, v2(t_k) is zero or three, and v3(t_k) is zero or two after the first
step. They are radii of power-series convergence. A statement about the
largest meromorphic continuation discs needs an additional argument. No
external rationality criterion or impossibility claim is imported from
these Taylor radii, and a binary-specific determinant construction remains
outside such a proposed barrier.

The identities above exclude no control cycle by themselves. The 3x-1 cycles
through 5 and17 have zero homogeneous source coordinate in their expanding
constant-run charts and negative conductor defects -1,-139. The positive
endpoint/source hypotheses fail there. The complete 5x+1 cycles through13
and17 have multiplier125/128<1. Imposing the literal GE seven-letter words
instead gives3125/128, tolls1187,1087 and a difference100; the unit-switch
115/371 normalization does not transfer. All actual source prices remain due.
