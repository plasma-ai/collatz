---
name: theory/g2_divergence/L4580_ternary_fourier_moments_and_relation_tori/_proof
title: "Proof: Ternary Fourier moments and affine one-relation bounds"
desc: "A complete fourth-moment carry formula bounds every six-digit parity atom on an affine torus with one primitive relation."
tags: []
sources: []
created: 2026-10-28T14:45:00Z
updated: 2026-10-28T14:45:00Z
---

# Proof: Ternary Fourier moments and affine one-relation bounds

***

## Fourier moments

For depth d let c_d(t) be the vector of parities of the first d ternary
digits of frac(t), and put

    W_v(t)=(-1)^(v.c_d(t)), v in F_2^d,
    mu_v=integral W_v=3^(-|v|),
    a_v(k)=integral W_v(t) exp(-2 pi i k t)dt.

All functions are real and bounded by one. Write

    A_2(d)=2^(-d) sum_v sum_(k!=0) |a_v(k)|^2,
    A_4(d)=2^(-d) sum_v sum_(k!=0) |a_v(k)|^4.

Parseval gives A_2(d)=1-(5/9)^d. The exact fourth-moment formula is

    I_4(d):=2^(-d) sum_v sum_k |a_v(k)|^4
           =(2/3)(19/27)^d+(1/3)(11/27)^d,
    A_4(d)=I_4(d)-(41/81)^d.                         (FM)

Here is a proof which includes every Fourier mode. By Fourier
orthogonality, I_4(d) is the Haar probability of

    c_d(x1)+c_d(x2)+c_d(x3)+c_d(x4)=0,
    x1+x2-x3-x4=0 mod1.

For representatives xi in [0,1), the integer carry
K=x1+x2-x3-x4 is -1,0,1. Its Haar weights are 1/6,2/3,1/6:
choose x1,x2,x3 independently and put x4=frac(x1+x2-x3).
The two outer regions of the unit cube each have volume 1/6.

If the four first ternary digits are e1,...,e4 and the future carry
is K', then 3K=e1+e2-e3-e4+K'. The unconstrained carry matrix,
with rows and columns ordered -1,0,1, is

    [10  4  1]
    [16 19 16] /27.
    [ 1  4 10]

Each column counts all 27 preimages of a fixed future point. Requiring
the parity sum of the four current digits to be zero is equivalent to
K=K' mod2, so the allowed matrix is

    [10  0  1]
    [ 0 19  0] /27.
    [ 1  0 10]

The even state has eigenvalue 19/27; the symmetric odd states have
eigenvalue 11/27. Applying this matrix d times to the Haar weights and
summing gives FM. This is a digit-carry derivation, not an estimate from
a Fourier cutoff.

As a separate exact check, if N=3^d and w_j=W_v(j/N), the correlation
R_v(t) is linear between j/N and (j+1)/N, with endpoint values
N^(-1) sum_i w_i w_(i+j). Thus integral R_v^2, hence sum_k|a_v(k)|^4,
is the exact sum of the integrals of these linear pieces squared. The
checker agrees with FM for every d from one through six. At depth six,

    A_2=515816/531441,
    A_4=18544683248/282429536481,
    I_4=31954441/387420489 <1/12.                    (C6)

## One affine relation

Let r>=3, let b in Z^r be primitive with every b_i nonzero, and give

    H_delta={x in (R/Z)^r: sum b_i x_i=delta mod1}

its Haar probability measure. For **every** delta and every target
e in F_2^6,

    P_H_delta[sum_i c_6(x_i)=e] <11/40.             (RT3)

For r>=4 the stronger upper bound I_4(6)<1/12 holds. If a relation
coefficient is zero, that coordinate is independently uniform; in that
case the maximum atom of its code, 64/729, bounds the complete sum.
No two-coordinate diagonal statement is included: x1=x2 is an immediate
counterexample to an unrestricted version.

To prove the claim, expand in the 64 Walsh characters. A torus character
survives integration on H_delta exactly when its frequency vector is
k b for some integer k. The k=0 contribution is bounded in absolute
value by

    B_r=((1+3^(-r))/2)^6.

For r=3, Holder on k, followed by Cauchy--Schwarz, gives

    sum_(k!=0) product_i |a_v(k b_i)|
       <= sum_(k!=0)|a_v(k)|^3
       <= (sum_(k!=0)|a_v(k)|^2)^(1/2)
          (sum_(k!=0)|a_v(k)|^4)^(1/2).

The first displayed inequality abbreviates the Holder bound by the
three full l^3 norms; each progression k b_i is a subsequence of the
same full sequence. Averaging over v bounds the result by

    B_3+sqrt(A_2 A_4)
      =7529536/387420489+sqrt(A_2 A_4) <11/40.

The final inequality is checked by squaring its positive rational
margin. For r>=4, |a_v(k)|<=1 gives the nonconstant contribution at
most A_4 after Holder, while B_r<=B_4. Their sum is I_4. Translations
of the torus and the target e only insert phases of modulus one.
Fejer approximation justifies the expansion on the subtorus: each
coordinate projection is uniform, and the nonconstant one-dimensional
series of products is absolutely summable.

The first direct coset test uses (b1,b2,b3)=(1,1,-1). It integrates
every real delta exactly. At d=1,2,6 the maximum is respectively
2/3,4/9,64/729, attained at delta=0. In particular the six-layer test
is consistent with RT3. For N=3^d, exact cyclic polynomial convolution
counts each grid-offset fiber, and its interpolation in the residual
offset is quadratic; its endpoints and any interior vertex are all
checked. An independent double loop checks the depth-one and depth-two
convolutions. This is a test of a model with one relation, not an
assertion that the actual clock has this distribution.

## A complete harmonic family

In the Fourier expansion of an r-row clock character, group coefficient
vectors along one primitive integer direction b. If b has at least four
nonzero entries, then the sum of the absolute weights of **all** nonzero
multiples k b, averaged over the 64 Walsh characters, is at most A_4(6).
Zero entries contribute factors mu_v<=1. The same bound survives Fejer
weights and any window multiplier bounded by one. Thus an arbitrarily
small frequency sum does not by itself force a large short-window error.

For the retained five-row frequencies (256,384,576,486,729), the
direction (1,1,1,-1,-1) has frequency numerator one. Its entire family
of harmonic multiples costs at most A_4, 18544683248/282429536481. This includes
the infinite tail of that family. It does not bound the whole coefficient
at frequency one, which also receives other representations.
