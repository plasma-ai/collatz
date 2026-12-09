---
name: research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/source_chain
title: One literal source and the normal quadratic consumer
desc: |
  The complete source identity, distinct-state mass bound, homogeneous price, qualitative escape, square transport and their exact scope.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# One literal source and the normal quadratic consumer

***

Write rho=2/3, alpha=log2(3), beta=alpha-1 and gamma=2-alpha. Put
N=2m-2 and d=m-1. The full weighted norm is

    ||A||_w = sum_(j,a) |P_(j,a)| rho^a.

The ordinary, unweighted coefficient norm remains a separate quantity.

**Link 1 — proved: one literal series and one source.** For y_t=x_t+1,
W_t=2^t y_t/3^(O_t), an odd step leaves W unchanged and an even step adds
2^(E_t)rho^(O_t). Therefore

    W_t=C+F_t(rho),  C=x0+1,
    F(z)=sum_(even inputs t) 2^(E_t)z^(O_t).

An entire even block of length r at odd ordinal k contributes
c_k=2^E(2^r-1), not just its last letter. Every summand at time t has
2-adic valuation t, and v2(W_t)>=t. Thus F(rho)=-C in Q_2.
The positive integer C is fixed across all orders.

For clarity, two different series used in the surrounding work are

    G_orb=(F+C)/(2-3z),       G_hor=(F+1)/(1-z).

The first has integer coefficients if the integer source identity holds:
g_k=(3^k/2^(k+1))(C+F_(<=k)(rho)), whose numerator is divisible by 2^(k+1).
Conversely, an integer-coefficient G_orb can be evaluated at rho and gives the
source identity. This is not by itself a literal positive orbit criterion.
The second has coefficients 2^(E_k), where E_k includes the entire even block
at k. They must not be identified.

**Link 2 — proved: the complete normal integer and its consumer.** For

    A=P0+P1 X+P2 X^2 in Z[z,X],
    deg P0<=m-1, deg P1,P2<=m-2, A(z,F)=O(z^N),

evaluation of integer-coefficient formal series at rho is continuous in Q_2.
Consequently I_A=3^d A(rho,-C) is an ordinary integer divisible by 2^N.
If it is nonzero, then

    2^N <= |I_A| <= 3^d C^2 ||A||_w,
    log2 ||A||_w >= gamma*d - 2 log2 C.                 (1)

No finite realizer may be substituted for C when m increases.

**Link 3 — proved: bare squaring pays sign and the full normal order.**
Q=A^2 at n=2m-1 has deg_X<=4, deg Q0<=n-1, deg Qj<=n-2 for j>0,
and contact at least 2n-2. Its complete cleared source integer is
I_Q=I_A^2, with no extra source or ternary multiplier. Both full coefficient
norms are submultiplicative under squaring. No initial-gap condition is needed.
Neither a prescribed odd anchor nor the native unweighted price follows.

**Link 4 — proved: the homogeneous weighted saving.** Divergence makes all
states distinct. The exact odd-step product is

    x_t/(3^(O_t)/2^t)=x0 product_(odd u<t)(1+1/(3x_u)).

The sorted odd states are at least 2j-1, so the product is O((O_t+1)^(1/6)).
Using x_t+1<=2x_t bounds the complete real F mass through odd position 2m by a
source-dependent polynomial in m, including the last full even cluster.
Let B>=1 bound that mass and its square; log B=O_C(log m).

Eliminate P0 integrally. The remaining contact matrix has columns (j,a),
j=1,2, 0<=a<=m-2, and rows m<=ell<=2m-3. Thus U=2m-2, R=m-2,
U-R=m, and each entry is at most B rho^(-(ell-a)). In the box
0<=x_(j,a)<=floor(H rho^(-a)), the domain/image count ratio is at least

    H^m (UB+1)^(-R) rho^Delta,
    Delta=(m-1)(m-2)/2.

Taking H=ceil(2(UB+1)rho^(-Delta/m)) gives a nonzero integer collision.
Completing P0=-[P1 F+P2 F^2]_<m pays all the head coefficients, and

    ||A||_w <= (1+B) U H,
    log2 ||A||_w <= (beta/2)m+O_C(log m).               (2)

The gap gamma-beta/2=(5-3alpha)/2 is positive because 27<32. This proof does
not select a nonzero I_A and does not require the rows to have full rank.

**Link 5 — proved, but unpriced: cofinal presence of an adapted source
character.** H1 gives arbitrarily late long odd runs and hence arbitrarily long
zero runs in the coefficients of F. There are infinitely many even letters:
an infinite final odd run would require x+1 divisible by every power of two.
A rational formal series has an eventual finite-order constant-coefficient
recurrence. A sufficiently late zero block longer than its order would force
all later coefficients to vanish. Thus F is nonrational.

For each m choose a nonzero linear pair Q_m F-P_m=O(z^(2m-2)), with
deg Q_m<=m-2 and deg P_m<=m-1, over Q. If two adjacent pairs are captured at
the same (rho,-C), their cross product has degree and initial order both at
most/at least 2m-2, so it is a multiple of z^(2m-2); evaluation at rho makes
that multiple zero. If all sufficiently late pairs were captured, their
rational functions would coincide and agree with F to unbounded order.
This contradicts nonrationality. Clearing coefficient denominators gives
cofinal integral escaping pairs in the quadratic lattice. This is the adjacent-pair argument of L10462, reconstructed here; it gives no height estimate.

Let Lambda_m be the ENTIRE integral quadratic contact lattice and let
I(Lambda_m)=g_m Z. At the cofinal orders just obtained, g_m>0. With
k_m=v3(g_m), the character

    chi_m(A)=(I_A/3^k_m) mod 3                         (3)

is nonzero on Lambda_m and certifies escape. This proves cofinal **presence**
for an adapted, C-dependent character. It does not prove cofinal presence of
the fixed top-head character, or of the positive-root cone, nor does it price
(3). The cheapest escaping form need not have the least possible ternary
valuation: the primitive finite input already shows a significant price
difference. A large price for (3) alone would not refute every form of Q2-ESC.

**Link 6 — open: Q2-ESC.** At cofinally many of these normal orders, construct
an escaping form with log2 ||A||_w <= (gamma-epsilon)m+o(m), for one fixed
epsilon>0 along the orbit. Equations (1) and this upper bound would contradict
each other for large m. Thus the conditional supplier implies L527 and is
vacuous if L527 holds. It is target-equivalent at the actual-H1 conditional
scope, not an independently confirmed weaker K. There is no counterexample satisfying
the actual-H1 hypotheses.

The polynomial source bound agrees with
[[theory/g1_tower/L10454_distinct_source_polynomial_bound/_index|L10454's distinct-state bound]];
the product proof above retains its entire input. The qualitative escape
argument agrees with
[[theory/g1_tower/L10462_normal_fixed_source_escape/_index|L10462's adjacent normal determinant]]
and supplies no price. The conditional one-sided source estimate L10464 is
compatible with this consumer; no additional premise from it is needed.

## The literal half-clock control

Put R_j=j(j+3)/2, E_j=1+floor(R_j/2), E_-1=0. The complete literal
deposits are c_(R_j)=2^E_j-2^E_(j-1), and all other c_k vanish. The
odd runs have length j+1; their following even blocks have lengths r_j
with 2r_j<=j+2. At a late time of depth at most a fixed B, the next odd-run
anchor has greater potential 3d-2t, with difference at least

    3(j+2)-5B-2r_j >= 2j+4-5B > 0.

Here a present-dominated time is one whose potential is at least every
future potential. Along this word the potential tends to minus infinity:
elapsed time is quadratic in j and depth is at most linear. Future maxima
are attained and recur; the inequality excludes every fixed shallow depth
from all sufficiently late present-dominated times. This proves full
tending-depth H1 for the compatible formal word. Each deposit's real mass
is at most 2*(2^(3/2)/3)^R_j. The squared ratio is 8/9<1, so its total
mass is finite. This is a formal control, not an actual integer orbit.

The unit-reset control instead uses c_(R_j)=2^j. The complete half-clock
word and its potential comparison also appear in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/point_contact|the universal-point analysis]],
whose fixed-degree collapse is a different construction. Neither word
may be replaced by a sequence of changing finite positive realizers in
the ordinary integer consumer.

## Controls and verification scope

Native F=1/(1-2z), C=3 has captured polynomial (1-2z)X-1. The signed
three-map has F=1/(1-2z^2), C=-9 and captured polynomial (1-2z^2)X-1
at X=9. Positive-root arguments requiring C>=2 do not apply to that
signed source. The quinary source uses rho5=2/5,
F=7z^2/(1-8z^2), C=4 and captured polynomial (1-8z^2)X-7z^2.
Here gamma5=2-log2(5)<0 and 5^3>2^5; the closing margin has the wrong
sign. The original Delta(M)=9(M-7)/4096 is unchanged.

All deductions on this page are author-recorded. No independent review,
native unweighted price, older odd-anchor interface or proof of L527 is
claimed. The square argument is expanded in [[theory/g1_tower/L12558_normal_quadratic_square_transport/_index|the square-transport proof]]; the exact
homogeneous count is sharpened in [[theory/g1_tower/L12555_row_content_normal_shortness/_index|the row-content proof]]. Finite whole-lattice
certificates, including the captured cycle images, are in [[theory/g1_tower/L12557_selected_quadratic_certificates/_index|the finite certificate statement and its replay]].
