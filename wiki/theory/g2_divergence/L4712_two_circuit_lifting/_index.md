---
name: theory/g2_divergence/L4712_two_circuit_lifting
title: Exact two-circuit lifts and their positive ternary price bound
desc: Two eligible odd-run endpoints realize every supplied primitive tape-congruence form with exact full content and a source-dependent coefficient bound, without fixing the first coefficient.
tags: []
sources: []
id: L4712
statement: >-
  For a binary shortcut 3x+1 tape write 2^j*x_j=p_j*n+beta_j,
  p_j=3^o_j. Let t<s have tape bits 110 at t-2,t-1,t and
  s-2,s-1,s. Put b_j=beta_j+2^(j-1), W_j=(p_j,b_j), m=s-t,
  k=o_s-o_t, and let the positive odd integer C satisfy
  W_s=3^k*W_t+(0,2^(t-1)*C). Every primitive integral form W=(A,B)
  with A>0 satisfying the tape congruence at precision M=s-1 has
  integers r=(b_s*A-p_s*B)/2^M and q=(p_t*B-b_t*A)/2^(t-1).
  Their gcd d is positive and odd and divides p_t*C. The coefficients
  (3*r/d,-2*r/d,3*q/d,-2*q/d) at starts t-2,t-1,s-2,s-1 cancel
  both state rows z_j=x_j+1 and z_(j+1). At endpoint L=s+1 their
  raw affine image is 4*(p_t*C/d)*W, their full content is
  4*p_t*C/d and their primitive guaranteed precision is exactly s-1.
  Their weighted coefficient price divided by 2^(L-2) is
  h=16*(abs(r/d)/2^t+abs(q/d)/2^s). This coefficient pair has the
  least positive scalar multiplier on that ray within these two
  circuits. If t,s are successive eligible endpoints of one actual
  positive integer source n, then, writing H=abs(A)+abs(B),
  h<=160*(n+1)^2*H*2^(-t/25). Every divergent positive integer
  shortcut orbit has infinitely many eligible endpoints.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:20:00Z
updated: 2026-10-28T00:17:30Z
---

# Exact two-circuit lifts and their positive ternary price bound

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
No independent examination is claimed.

**Conventions.** The tape specifies v_j in {0,1} and the affine branch
x_(j+1)=(3^v_j*x_j+v_j)/2. It may be formal; no reference n is assumed
to realize it in the first part. Prefixes and forms retain that one
original variable n. Set F_j(n)=2^j(x_j+1). At right endpoint L,
a coefficient c_j at column start j contributes
2^(L-2-j)c_j F_(j+2) to the raw image and
2^(L-2-j)|c_j| to its price. All nonzero starts are at most L-2.
Guaranteed precision means max(0,L-v2(g)) after dividing by the
full image gcd g, not an assertion that the actual valuation is equal
to this lower bound.

The first coefficient is not prescribed to be one. Eligible endpoints
need not be present-dominated times. These changes of constraints are
part of the statement, not conclusions about a more restricted bank.

## Local circuit and primitive form

Put D_j=2x_j+1. Direct substitution in both branches gives

$$D_{j+1}=(3^{v_j}D_j+1)/2.$$

At an eligible endpoint t the two previous transitions of z=x+1
multiply by 3/2. Therefore coefficients 3,-2 at starts t-2,t-1
cancel the two rows z_j,z_(j+1). Their selected value is

$$3z_t-2z_{t+1}=2x_t+1=D_t.$$

Since t is even on the tape, F_(t+1)=F_t+2^t. The raw affine image
of this circuit at L>=t+1 is consequently

$$2^{L-t}(3F_t-F_{t+1})=2^{L-t+1}W_t,\qquad
 W_t=(p_t,\beta_t+2^{t-1}).$$

The preceding odd step gives beta_t=2^(t-1) modulo 3. Hence b_t is
a unit modulo 3 and W_t is primitive, since p_t is a power of 3.
Its full content is exactly 2^(L-t+1), its guaranteed precision is
t-1 and its quality is at most 1/(2P_t), where P_t=p_t/2^t.
Its normalized coefficient price is 16*2^(-t).

## The exact inverse and full content

Starting at t, let C_0=0 and
C_(i+1)=3^v_(t+i) C_i+2^i. Then C=C_m is positive and odd, and

$$2^m D_s=3^kD_t+C,\qquad
 W_s=3^kW_t+(0,2^{t-1}C).$$

In particular the determinant of the columns 2^m W_t,W_s is
2^(s-1)p_t C. Both W_s and the input W vanish at the tape residue
modulo 2^(s-1). Since the first coordinate p_s is odd, their determinant
is divisible by 2^(s-1). The analogous assertion at t-1 gives integral
numbers

$$r=\frac{b_sA-p_sB}{2^{s-1}},\qquad
 q=\frac{p_tB-b_tA}{2^{t-1}}.$$

The adjugate identity, or direct expansion, now gives

$$r2^mW_t+qW_s=p_t C W.$$

A is odd: otherwise the positive-precision tape congruence makes B
even, contradicting primitivity. The first coordinate of this identity
then makes q odd. Thus d=gcd(r,q)>0 is odd; primitivity of W also
implies d divides p_t C. The two eligible endpoints are at least three
positions apart, so their four coefficient locations are distinct.
Combining their local circuits with multipliers r/d,q/d yields at L=s+1

$$\text{raw image}=4(p_t C/d)W,\qquad
 g=4p_t C/d,\qquad M=L-v_2(g)=s-1.$$

The equality for g uses the full primitivity of W, including its odd
content. Each local circuit contributes 16*|multiplier|/2^endpoint
to the price normalized by 2^(L-2). This proves the asserted h formula.
At a later right endpoint, raw image, full content and literal price
all acquire the same power of two; W,M and normalized price persist.
If normalization uses a fixed first column T instead, h is multiplied
by 2^T and the literal price is 2^(L-T-2) times that normalized value.

The two image columns are independent. Every integral coefficient pair
on the same positive image ray is a positive integral multiple of the
primitive pair (r/d,q/d). Thus this is the least positive scalar lift
within these two circuits. No price optimum over other supports is
asserted, and no arbitrary input form is made small by this inversion.

## Successive endpoints of a positive integer orbit

Assume t<s are successive eligible endpoints on one actual positive
integer history. The odd runs between them have length one. Starting
from an even x>=2, one such run follows at least one halving, and its
next even value is at most (3x+2)/4<=x. Before the next long odd run,
its positive odd start y is therefore at most x_t/2. If that run has
length d, actual integrality gives 2^d<=y+1. With alpha=log_2(3),

$$x_s+1=(3/2)^d(y+1)\le(y+1)^\alpha\le x_t^\alpha.$$

The last inequality uses x_t>=2. No bound on s-t is being substituted
for this height bound. If only length-one odd runs occurred eventually,
the even values would strictly decrease until reaching 2, whose orbit
is the 1,2 cycle. Thus divergence supplies infinitely many eligible
endpoints.

Let e=nA+B and H=|A|+|B|. Since beta_j>=0 and n>=1,
P_j<=x_j/n and |e|<=nH. The inverse formulas have the equivalent form

$$r=D_sA-2P_se,\qquad q=2P_te-D_tA.$$

Consequently |r|<=5x_sH and |q|<=5x_tH. Division by d cannot increase
price, so

$$h\le80H(x_s2^{-t}+x_t2^{-s})
 \le160H x_t^\alpha 2^{-t}.$$

The elementary orbit bound x_t+1<=(n+1)(3/2)^t and the exact comparison
3^5<2^8 give alpha<8/5 and alpha(alpha-1)<24/25. It follows that

$$h\le160(n+1)^2 H\,2^{-t/25}.$$

This pays the lift of a supplied form. In particular, a supplied
sequence with H=o(2^(t/25)) has vanishing normalized lift price.
Existence of such forms is not claimed. No H2 hypothesis was used
in the price bound.

## Sign and multiplier controls

For the control maps (a,b)=(3,-1),(5,1), as well as (3,1), take
z=(a-2)x+b and D=(a-1)x+b. Then
D_next=(a^vD+b)/2. Write a-1=2^kappa and, for eligible t>=kappa,

$$W_t=(a^{o_t},\beta_t+b2^{t-\kappa}).$$

The local circuit is (a,-2), with selected value (a-2)D_t.
Its raw image is (a-2)2^(L-t+kappa)W_t. The two-column determinant
is 2^(s-kappa)p_t C, where C has the sign of b and is odd.
The same inverse uses denominators 2^(s-kappa),2^(t-kappa).
Reverse the coefficient sign if C<0. At L=s+1 the positive full
content is (a-2)2^(kappa+1)|p_t C|/d and guaranteed precision is
s-kappa. These assertions follow by the same displayed substitutions;
the factors a-2 are odd for these controls.

The positive ternary height estimate does not extend to 5x+1.
From source 1993, successive eligible endpoints t=2,s=11 have
x_t=12458 and x_s=9505208, with x_s^5>x_t^8. Intervening isolated
quinary odd runs also have multiplier 5/4 instead of 3/4.
This is a finite exact counterexample to that estimate, not a statement
about infinite quinary behavior. Signed -5 and -17 retain their
source-zero forms (1,5) and (1,17). The lift does not exclude them.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|reproducible finite checks]]
rebuild prefixes, kernels, raw content, prices and the quinary example.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integer_directions|application and comparisons]]
retain the exact changes of support and first coefficient.

## Roadmap

The stated lift and price theorem is proved at author standing. Its
use toward L528 still needs actual divergent H2 dynamics to supply
primitive congruence forms with no positive integer root and unbounded
precision-to-height ratio. This theorem supplies their preimages and
costs, not those directions. Transporting a form to a larger endpoint
also does not increase its guaranteed precision.

[[theory/g2_divergence/L4713_selected_content_return_lift/_index|L4713 specializes the inverse to selected-content return forms]]
with literal price 3736 and explicit full gcd on a two-block language.
Its individual quality still has an uncontrolled positive unit part,
so it does not discharge the direction supplier.
