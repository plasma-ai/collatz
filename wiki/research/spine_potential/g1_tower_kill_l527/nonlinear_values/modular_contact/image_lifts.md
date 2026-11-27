---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/image_lifts
title: From modular images to paid literal sources
desc: The exact image module pays literal lifts; a stronger small-correction sign guard remains open under H1.
tags: []
sources: []
created: 2026-10-27T14:37:41Z
updated: 2026-10-27T17:01:19Z
---

# From modular images to paid literal sources

***

The target remains [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/_index|prescribed modular construction]] keeps one original signed bank and the complete run-gap word.
Its source-lifting part has an explicit solution once a sufficiently
small correction image is supplied. The H1-dependent existence of the
strongly guarded image below is open. The
[[theory/g1_tower/L3521_cofinal_paid_linear_images/_index|cofinal linear-image construction]] uses this lift at fixed $J=1$ and adaptive precision to pay cost
without that guard. Its
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/paid_linear_images|remaining obligation is integer-root separation]].
The results below are author-recorded, not independently verified,
and make no K classification.

## Exact image space, with the missing odd congruence

Put $q=2/p$, $n=L-J$ and $h=\gcd(f_1,\ldots,f_n)>0$,
assumed odd. [[theory/g1_tower/L3515_exact_correction_images/_index|L3515]] characterizes exactly the images of corrections

$$P=\sum_{k=1}^DA_kz^k-\left[\sum_{k=1}^DA_kf^k\right]_{\le L},
\qquad A_k\in x^J\mathbb Z[x],\quad\deg A_k\le L.$$

A polynomial $R\in\mathbb Z[z]$, $\deg R\le D$, is such an
image if and only if all its coefficients are divisible by $2^J$,
$R(f(q))=0\pmod{2^{L+1}}$, and $R(1)=0\pmod h$.
The constant-image subgroup is $2^{L+1}h\mathbb Z$.
For actual run-gap coefficients $h=2^\delta-1$, where $\delta$
is the gcd of all gap lengths represented in this prefix. Every shallow
gap counts. No condition that $h$ be coprime to $p$ is imposed.

The dyadic condition alone is insufficient. With
$f=1+3x+12x^2+48x^3+\cdots$, $p=3$, $L=6$, $J=2$,
the residue is $51\pmod{128}$ and $h=3$. The polynomial
$4z-204$ has the right coefficient divisibility and dyadic contact
but violates the odd congruence. Adding $128$ repairs it.

## Literal lifting is priced

[[theory/g1_tower/L3516_controlled_correction_lift/_index|L3516]] constructs the lift using bounded rational-base digits for each
nonconstant coefficient, followed by one fixed finite Bezout source
for the constant coefficient. Its bound includes every numerator
coefficient and controls the same correction norm $E_b$ as the
prescribed sign guard.

For a fixed nonnegative critical-growth series, fixed degree $D$ and
bank bound $b$, take $J=\theta L+O(1)$ with $0<\theta<1$.
Any correction image with

$$\max_k|[z^k]R|\le p^Lq^J2^{o(L)}$$

has a literal lift with $E_b=o(1)$. The coefficient gcd stabilizes;
one finite Bezout relation suffices for all larger $L$. Constants are
word-dependent and may depend on $b$ and $D$. No uniform onset over
all H1 words is inferred.

Adding $P_0=z-[f]_{\le L}$ gives prescribed coefficient one,
full literal norm at most $p^L2^{o(L)}$, and nonvanishing at every
negative bank in the trial interval. A certified order $\nu$ with
$\liminf\nu/L>\log_2p$ then gives a good certificate, with
the entire image content retained. A large individual lift coefficient
near degree $L$ is harmless only when this complete weighted estimate
pays for it; raw maximum coefficient height is not the criterion.

## The stronger small-correction supplier

Let $r_\nu=f(q)\pmod{2^\nu}$ and
$V_0(z)=p^L(z-[f]_{\le L}(q))$. Every required correction can
be written $R=2^JE$, where $E\in\mathbb Z[z]$, $\deg E\le D$,
satisfies

$$E(r_\nu)\equiv-\frac{V_0(r_\nu)}{2^J}
\pmod{2^{\nu-J}},\qquad E(1)\equiv0\pmod h. \tag{1}$$

The quotient is well-defined because $V_0(r_\nu)$ is divisible
by $2^{L+1}$. Condition (1) implies the older contact required by
L3515. The desired size is

$$\max_k|[z^k]E|\le p^{L-J}2^{o(L)}. \tag{2}$$

This is an inhomogeneous lattice problem in $D+1$ image coefficients.
Its homogeneous lattice has index $h2^{\nu-J}$. Large box volume
relative to that index does not force the particular coset (1) to
have a representative in the box. This distinction is the open
H1 input, not an unpriced conversion back to source coefficients.

The bank-seven control makes the distinction exact. Its dyadic value
is $-7$. Put $F_L=[f]_{\le L}(q)$ and suppose
$3^L(7+F_L)<2^{\nu-1}$. Any solution of (1) obeys

$$\sum_{k=0}^D|[z^k]E|7^k
\ge\frac{3^L(7+F_L)}{2^J}. \tag{3}$$

Indeed $2^JE(-7)\equiv3^L(7+F_L)\pmod{2^\nu}$, whose
least absolute representative has the displayed magnitude. For fixed
$D$ and $J=\theta L+O(1)$, (3) exceeds the proposed coefficient
scale in (2) by an exponential factor $(3/2)^J$, up to constants.
The homogeneous lattice nevertheless contains the short polynomials
$(z+7)z^k$, $0\le k<D$. Counting those directions does not move
the prescribed coset. The control is not an H1 integer orbit.

## First tests of the construction

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|evidence]] stores eight image inputs and reconstructs their complete literal lifts
using exact integer and rational arithmetic. Discovery reduced only a
$D+1$ dimensional lattice and used a closest-plane proposal. Neither
an optimum nor a general covering-radius bound is claimed.

| Word | $L,D,\nu,J,b$ | Paid gain floor | Prescribed sign guard |
| --- | --- | --- | --- |
| Strict Thue-Morse | $60,3,197,15,16$ | 97 | no |
| Variable shallow filler | $60,3,197,15,16$ | 98 | no |
| Strict Thue-Morse | $200,3,650,50,16$ | 328 | yes |
| Variable shallow filler | $200,3,650,50,16$ | 328 | yes |
| Digit bank seven | $200,3,650,50,16$ | 324 | no; root 7 |
| Plus-three cycle | $24,3,80,6,16$ | 26 | no; root 1 |
| Minus-three cycle | $24,3,80,6,16$ | 31 | no; root 5 |
| Plus-five cycle | $24,3,80,6,16$ | 13 | no; root 3 |

All prescribed coefficients are one. The first small examples show that
the crude explicit lift need not satisfy the sufficient guard at small
$J$. Increasing $J$ makes the proven geometric factor $q^J$ small;
the theorem's own upper bound, not only the observed correction norm,
certifies both $L=200$ guards. Their bounds divided by $1+F_L$ are
less than $0.002$ and $0.004$, respectively. These are still finite
exclusions at $b=16$. No larger calibration interval or cofinal theorem
is inferred from their margins. The plus-five example has $h=7$,
so the odd image congruence is exercised. The arithmetic retains both
offsets, and $\Delta(s)=9(s-7)/4096$ still retains root seven.

## Why a single deep block does not supply the estimate

Consider the complete formal H1 family
$1^{4s}0(10)^{h_s}$, $2s\le h_s\le\lfloor5s/2\rfloor$,
whose pd clearance argument is given on the parent page. Just before
deep block $s$, put

$$L_s=\sum_{r<s}(4r+h_r),\qquad G_s=\sum_{r<s}(1+h_r).$$

The raw truncation $P_s=z-[f]_{\le L_s}$ has exact evaluated order
$T_s=L_s+4s+G_s$. Its image is primitive: the last represented
coefficient is a power of two, so its constant coefficient is nonzero
modulo three. Its full norm is
$W_s=3^{L_s}(b+F_{L_s})$.

Write $a=\log_2(3/2)$ and $\kappa=13a/2-5/2>0$.
For every allowed choice of all the shallow fillers,

$$\log_2\frac{2^{T_s}}{W_s}
\le4s+G_s-aL_s
\le5s-1-\frac{\kappa s(s-1)}2.$$

The right side is negative for $s\ge9$. Thus tending depths alone
do not make these raw local blocks good certificates. Products do
not repair this particular construction: after substituting $z=-Z$,
all coefficients of each signed factor have the same sign. The full
literal norms multiply exactly, and primitive contents multiply by
Gauss's lemma. Their paid margins therefore multiply as well.
This argument does not forbid signed sums of products, cancellation
between different sources, or the image-coset construction above.

## Whole-target placement and post-mortem

Assume the same positive integer realizes a complete H1 word. The
retained divergent-orbit telescope gives critical coefficient growth;
the signed identity gives $f(2/3)=-x_0$. The target proof now asks
H1 to supply (1) and (2), for each fixed bank bound, at precisions
above $L\log_2 3$. L3515 and L3516 then supply the literal source,
the sign guard and full cost. The ordinary integer ceiling closes the
contradiction. The existence step remains open.

An initial even prefix is retained by the exact affine pullback described
on the parent page: its denominator, dyadic order and transported bank
bound are all charged. The tail coordinate never replaces the original
positive integer by an unrelated bank.

The attempted local-depth product shortcut fails by the quadratic
deficit above. The homogeneous-counting shortcut fails on the actual
inhomogeneous control (3). The constructive repair succeeds at the
literal-lifting step and leaves a smaller, explicit object to attack:
the specified polynomial congruence class. A proof must show how the
tending pd structure changes its small representatives across complete
blocks. Neither the finite closest-plane successes nor the fact that
an assumed realizer would obstruct them supplies that proof.

The strict calibration still has its separate cofinal value gap.
Automatic block occurrence is not an H1 premise, and neither a real
series value nor a moving residue is identified with the original bank.
