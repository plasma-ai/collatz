---
name: theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_proof
title: "L11295: proof"
desc: "Balanced and unbalanced window relations retain the original bank and compare their coefficientwise polynomial and state prices within a fixed-source factor."
tags: []
sources: []
created: "2026-10-29T12:30:00Z"
updated: 2026-10-29T12:52:21Z
---

# L11295: proof

***

Write E(X)=sum e_j X^j and H_beta(F)=sum |F_i| beta^i. Only the
actual finite prefix through endpoint R+k is needed. R is an ambient
index and may include a zero final coefficient.

## Window divisibility and polynomial identity

Set Phi_i=sum lambda_r y_(r+i) and g_i=sum lambda_r e_(r+i).
Then q Phi_(i+1)=p Phi_i+c g_i. The k zero relations give
q^k Phi_k=p^k Phi_0. For integral lambda, ordinary integrality of
both endpoints and gcd(p,q)=1 imply q^k divides Phi_0. This step
uses one ordinary path, not a family of q-adic sources.

The coefficient of X^(R+i) in AE is g_i. Thus P=(AE)_{<R} gives
the asserted contact and degree bounds. Expanding each actual state,

    q^r y_r=p^r y0+c sum_(j<r) p^(r-1-j) q^j e_j,

and summing after multiplication by lambda_r q^(R-r) proves the
endpoint identity. Put alpha=p^R A(beta), eta=c p^(R-1)P(beta).
At y0=(aN+b)/h its complete original pair is

    a_o=a alpha, b_o=b alpha+h eta,
    a_o N+b_o=h q^R Phi_0.

For integer coefficients these are integers. Equivalently, with
C_r=q^r y_r-p^r y0, the original intercept is
b sum lambda_r p^r q^(R-r)+h sum lambda_r C_r q^(R-r).
Every earlier carry is retained.

## Exact norm comparison

Expand q^R W using the displayed state formula and absolute values
of lambda. Its leading source contribution is exactly
p^R y0 H_beta(A). The remaining positive sums dominate
c p^(R-1)H_beta(P) by the triangle inequality applied to each
convolution coefficient. This proves B<=q^R W.

The recurrence and binary digits give
y_r<=rho^r y0+rho^r-1<(y0+1)rho^r, rho=p/q, for r>0.
Therefore q^R W<=(1+1/y0)p^R y0 H_beta(A)<=(1+1/y0)B.
The r=0 term satisfies the same weak bound. Rational coefficients
cause no change. Clearing them and dividing the entire affine gcd
multiplies both costs by the same positive scalar.

## Balanced shifted dictionary

For deg A,deg P<=d and AE_s-P=0 mod X^(2d), where
E_s=sum e_(s+j)X^j, set lambda_(s+d+1-i)=A_i. The coefficients
of degrees d+1 through 2d-1 are exactly the d-1 window relations.
P is the unique low truncation. With

    alpha=p^(d+1)A(beta), eta=c p^d P(beta),
    B_s=p^d[p y_s H_beta(A)+c H_beta(P)],

one obtains alpha y_s+eta=q^(d+1)Phi and
B_s<=q^(d+1)W<=(1+1/y_s)B_s. The whole original pair is

    a_o=a p^s alpha,
    b_o=alpha(p^s b+h C_s)+eta h q^s.

Multiplication by h q^s/g, with g the complete affine gcd of a
cleared row, gives the same comparison of fully normalized costs.
The required endpoint is s+2d. The comparison is on this same
rational-image domain; it does not replace it by integral small-mass
coefficients before the refund.

## Content control and scope

At p=9,q=8,N=107,y0=56, the word 01 gives states 56,63,71.
The balanced row A=9X-8, P=-8X has local image (0,-64), full
original pair (0,-128), and primitive pair (0,-1). General content
can therefore remove all an unqualified conductor claim promised.
An odd primitive image with a checked exact value avoids that error;
this norm comparison by itself does not select such an image.

The identities apply to the positive infinite 3/2 control and do not
exclude it. Signed 0,-1 lie outside the positive price hypotheses.
The signed 3x-1 cycles through 5,17 have different source charts,
and the quinary cycles through 13,17 have full ratio 125/128<1.
No uniform upper price or transfer to an arbitrary forbidden orbit
follows from these algebraic identities.

## Verification record

This statement, its complete written argument and the stated finite
computations are author-recorded. No independent verification or Lean
construction is claimed. The only external implementation dependencies
are the repository's integer/rational Python, python-flint and SymPy
environment; no external mathematical theorem is imported. The finite
checks are rerun by the command on the claim card and write only disposable
output. The remaining eventual source-price and whole-orbit consumer gaps
are not part of this theorem.
