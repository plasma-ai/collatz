---
name: theory/models_computation/L9705_expansion_run_splitting/_proof
title: "Proof of L9705"
desc: "A common run divisor supplies exact height contraction and a reduced homogeneous geometric-sum denominator."
tags: []
sources: []
created: 2026-10-28T22:14:00Z
updated: 2026-10-28T22:14:00Z
---

# Proof of L9705

***

Use application-order words $P=12122,Q=1212122=AP,A=12$ and put

$$
a=\frac{243}{256},\quad b=\frac pq=\frac{2187}{2048},\quad
c=\frac{319}{13},\quad d=\frac{729}{208},\quad C=\frac{1684}{13}.
$$

In the coordinate $u=x-c$, P sends $u$ to $au$, and Q sends it
to $bu+d$. Here $0<a<1<b$ and $ab>1$. In a positive closed
mixed P/Q word all macro cuts exceed c: below c both maps increase,
Q strictly; above c neither map crosses below c. A cycle involving Q
therefore cannot meet the lower half-line. Pure P has nonintegral fixed
point c; pure Q has negative fixed point $-3767/139$. Thus an ordinary
positive source has both letters.

Every production inside either macro, at input $x>c$, is bounded by

$$
T(F_P(x))\quad\hbox{or}\quad T(F_Q(x)),\qquad
T(z)=\frac{16z-4}{3}=C+\frac{16}{3}(z-c),
$$

and the bound is attained. One may check all five or seven affine
productions directly: their leading coefficients are at most the claimed
one and the differences are nonnegative at c. Thus for the greatest
centered macro cut U, $M=C+(16/3)U$. It follows a Q and precedes P.

## An arbitrary split position

Let $h\geq2$, $1\leq i<h$ and $r=h-i$. Define

$$
K_j=\frac{p^j-q^j}{p-q},\qquad
\tau=\frac{q^iK_r}{K_h},\qquad
\lambda=1+\frac{1-a}{a}\tau,\qquad\mu=a\lambda.
$$

Then $0<\tau<1$, $1<\lambda<1/a$ and $a<\mu<1$.
The affine map centered at c is

$$
H(x)=\lambda(x-c)+c
=x+\frac{q^iK_r(13x-319)}{243K_h}.
$$

Leave P unchanged and replace each $Q^h$ by

$$
S=Q^iPQ^{r-1}A.
$$

This word has exactly type $(7h,11h)$. The identities needed for closure
are $F_PH=HF_P$ and $F_SH=HF_{Q^h}$.
For the second, append P to S to obtain $Q^iPQ^r$. Write
$D_j=d(b^j-1)/(b-1)$. The centered translations of $Q^hP$ and
$Q^iPQ^r$ are $aD_h$ and $ab^rD_i+D_r$, respectively. Since

$$
D_h=b^rD_i+D_r,\qquad \frac{D_r}{D_h}=\tau,
$$

their ratio is $\lambda$. Their slopes agree, so the centered affine
identities follow; H commutes with P, allowing cancellation of the
appended P. The common divisor hypothesis partitions each Q-run into
copies of $Q^h$, giving a closed same-type target for any run order.

## Every production and the exact maximum

At a source $Q^h$ input $u_0>0$, set $U_0=b^hu_0+D_h$.
In the extended target $Q^iPQ^r$ from H, its two Q-run endpoints are

$$
z_1=b^i\lambda u_0+D_i,\qquad z_2=\mu U_0.
$$

Their difference is

$$
z_2-z_1
=\lambda b^i(ab^r-1)u_0+(ab^r-1)D_i+D_r>0,
$$

because $ab^r>1$. Q increases positive centered cuts; P decreases them.
The endpoint-production formula therefore bounds every production of
the extension, and hence of its actual prefix S, by $C+(16/3)\mu U_0$.
The appended P is used for a bound; it need not be the next actual
target block.

A neutral P at source input u has complete target maximum
$C+(16/3)\mu u$. All source cuts are at most U, and the P immediately
following U attains this bound. Thus exactly

$$
M'=C+\mu(M-C)<M.
$$

## Ordinary recovery and its exact scope

For coprime p,q the homogeneous sums satisfy
$\gcd(K_h,K_r)=K_{\gcd(h,r)}$. For completeness, if $m\geq n$,
then $K_m=p^{m-n}K_n+q^nK_{m-n}$ and every $K_n$ is coprime to pq.
The Euclidean algorithm on the indices proves the identity.
Consequently the coefficients of H have denominators dividing

$$
243J,\qquad J=\frac{K_h}{K_{\gcd(h,i)}}.
$$

At an ordinary source cut its target denominator divides $243J$.
The target closes with the same type, so its cut denominator also
divides $D=2^E-3^n$. D is coprime to six. Hence $\gcd(D,J)=1$
makes the target cut integral. It exceeds c and is positive.
Forward denominators inside the closed word divide powers of two and
backward denominators powers of three, so all intermediate labels are
integers. The cyclic equations force oddness and exact valuations.
The source is nonterminal, giving $E<2n$, and type preservation excludes
a terminal target.

For $h=2\ell,i=\ell$, the denominator is
$J=p^\ell+q^\ell$. Odd h and unequal split positions give additional
choices. For example $Q^6P^8$ has type $(82,130)$ and positive conductor D,
with

$$
K_2=4235,\quad K_3=13456249,\qquad
\gcd(D,K_2)=5,\quad\gcd(D,K_3)=1.
$$

The choice $h=3$ thus satisfies the recovery test when the available
power-of-two pairing choice $h=2$ does not. This is an implication if
the source is ordinary, not an observed ordinary cycle.

If the Q-run lengths have gcd one, no common h exists. If every usable
J resonates with D, the actual ordinary quotient residue is needed or
another construction must be supplied. Rational closure and finite local
native conditions do not supply either missing input. The result's
coprimality and common-grouping hypotheses remain explicit.
