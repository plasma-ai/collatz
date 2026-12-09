---
name: theory/g1_tower/L12289_native_isolated_burst_image_price/_proof
title: Small integral tuples occupy four image directions at a large burst
desc: Two contact bands force integral Taylor coefficients to vanish below price A/6, and five explicit tuples give the matching upper bound without a fixed input-line restriction.
tags: []
sources: []
created: 2026-10-29T11:20:00Z
updated: 2026-12-09T08:21:53Z
---

# Small integral tuples occupy four image directions at a large burst

This proves the [claim](_index.md). Put rho=2/3 and alpha=A rho^s.
All coefficients of F beyond the displayed prefix are arbitrary
integers. They cannot affect contact at N=4s or the determined Q_0.

## A lower bound over every integral image class

Write

$$
 B_t(z)=\sum_{j=\max(1,t)}^4\binom jt Q_j(z)
       =U_t(z)+z^sV_t(z),\qquad \deg U_t,\deg V_t\leq s-1.
$$

For t=0, this means B_0=sum_(j=1)^4 Q_j. Expanding about Y=1,
the contact condition becomes

$$
 Q_0+B_0+A z^sB_1+A^2z^{2s}B_2
       +A^3z^{3s}B_3+A^4z^{4s}B_4=O(z^{4s}).
 \tag{1}
$$

At degrees 2s+r for 1<=r<=s-1, and 3s+r for 0<=r<=s-1,
respectively, this gives

$$
 [z^r]V_1=-A[z^r]U_2,\qquad
 [z^r]V_2=-A[z^r]U_3.
 \tag{2}
$$

Let H be the coefficient 1-norm of Q_1,...,Q_4. Each coefficient
of V_1 has absolute value at most 4H; each coefficient of V_2
has absolute value at most 6H. If H<A/6, the integer equations
(2) imply

$$
 U_2\text{ is constant},\quad U_3=0,\quad V_2=0,
 \quad V_1\text{ is constant}.
$$

Hence B_2 is constant, B_3=z^sV_3, and deg B_1<=s. The
remaining low coefficients in (1) determine the polynomial identity

$$
 Q_0+B_0=-A z^sB_1-A^2z^{2s}B_2.
$$

After evaluating z=rho and writing T=Y-1, every such original
image belongs to the span of

$$
 T-\alpha,\quad T^2-\alpha^2,\quad T^3,\quad T^4.
 \tag{3}
$$

That span has dimension four. The common original scale 3^(2s)
and the substitution Y=-X do not change its dimension. Thus
images represented at price strictly below A/6 cannot span five
dimensions. This proves lambda_5>=A/6 over the full integer
contact lattice, allowing every representative and image class.

## Five complete images and a cheaper positive-source escape

The four polynomials

$$
 P_j(z,Y)=Y^j(Y-1-Az^s),\qquad 0\leq j\leq3,
$$

have contact 4s, satisfy every degree cap, and have coefficient
prices one for j=0 and A+2 for j>=1. The fifth polynomial
P_4=(Y-1)^4 also has contact 4s and has price 15. At z=rho,
the first four span the polynomials of degree at most four
divisible by Y-1-alpha. The fifth has value alpha^4 at
Y=1+alpha, so the five images are independent. This proves
the upper bound.

For any positive integer C, the original value of P_0 is

$$
 3^{2s}(-C-1-\alpha)\ne0.
$$

Thus this family needs no five-image guard to avoid the positive
source root. Its lower bound on lambda_5 must not be misreported
as a lower bound on the cheapest actual nonroot image.

## A later tail can be paid without its full coefficient height

Suppose more generally F=1+A z^s+O(z^t), with t>=2s+1, and
keep n=2s+1,N=4s. Put T=Y-1, a(z)=A z^s and
h=max(0,3s-t). The five polynomials

$$
 T^4,\qquad z^sT^3,\qquad T^2(T-a),\qquad
 z^hT(T-a),\qquad (T-a)^2
 \tag{4}
$$

have contact orders at least 4s,4s,2s+t,h+s+t,2t, respectively.
All are at least 4s. Since 0<=h<=s-1, their nonconstant-Y
coefficients have degree at most 2s-1. Their constant-Y
coefficients have degree at most 2s; the last polynomial attains
that degree, and its complete constant term is retained.

Their coefficient prices are bounded, respectively, by
15,7,7+3A,3+A,3+2A. After z=rho, the first two supply T^4
and T^3. The third supplies a nonzero T^2 coefficient, the fourth
a nonzero T coefficient, and the fifth a nonzero constant
coefficient, because alpha=A rho^s is nonzero. They therefore
have five independent original images at price at most
max(15,3A+7). Every later coefficient of F is paid through the
contact order; no numerical bound on that tail is needed.

This construction permits interacting later bursts, but still requires
the indicated initial head. It does not erase a preceding polynomial
prefix or prove that such initial windows occur cofinally for one source.

## Literal realizers and the exponential price

For s>=4, let r=floor(s log2(3/2)) and A=2(2^r-1). Then r>=2,
v_2(A)=1, and

$$
 A\rho^s\leq2,\qquad
 \log_2 A=s\log_2(3/2)+O(1).
$$

The literal finite word consisting of one even letter, s odd
letters, r even letters and 3s odd letters has the required
prefix. It has a positive integer realizer: let C be the least
positive residue

$$
 C\equiv-1-A\,2^s3^{-s}\pmod {2^{4s+r+1}},
 \tag{5}
$$

and set x_0=C-1. Backwards through a finite word, the even
inverse x=2y is even and the odd inverse x=(2y-1)/3 is odd
over Z_2. Their composition is a bijection from Z_2 onto one
residue class modulo 2 to the word length. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Its affine identity
for y=x+1 gives exactly (5). Thus every integer in that residue
class follows the stated parities. Here C is odd and C!=1:
the difference required for C=1 has valuation one, whereas the
modulus exponent is larger. Consequently x_0 is a positive even
integer. Its forward shortcut iterates remain positive.

The real prefix sum at the tested order is 1+A rho^s<=3.
Combining the price bounds with n=2s+1 gives the claimed
exponential rate. The coefficient-tail exponent of
[[theory/g1_tower/L12288_native_dyadic_profile_content/_index|the full dyadic profile]]
is exactly N+3 for these literal continuations. Among l>=n and
l<N, the first possible power coefficient is at l=3s, and
[z^(3s)]F^3=A^3 has valuation three. The fourth-power contribution
at that degree has valuation at least three. The polynomial
(1+A z^s)^4 contributes valuation four at l=N. Every coefficient
in the later literal tail has valuation at least r+1>=3, since
that many even letters have already occurred. Every additional
power coefficient involving this tail has the same valuation
lower bound, and its degree is at least N. None can lower N+3.
This last argument uses literal continuation, not an arbitrary
integer continuation of the initial finite prefix.

This is a family of finite positive integer sources. Their C can
grow with s, and the real price of C^4 is still present in the
integer consumer. The estimates neither produce an infinite
positive source nor refute a cofinal estimate with constants
depending on one fixed source. They do refute a universal
subexponential five-image price based only on this bounded real
prefix sum and the additional dyadic content three.

The exponential coefficient cost has rate log2(3/2)/2, below
the native base allowance 2-log2(3), with difference
(5-3log2(3))/2>0. This comparison is conditional on paying the
fixed source and complete prefix price; it is not a finite-orbit
contradiction. For multiplier five, the corresponding base margin
is already negative. The native cycle roots and negative-source
sign are not altered.
