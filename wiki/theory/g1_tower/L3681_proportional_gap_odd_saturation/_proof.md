---
name: theory/g1_tower/L3681_proportional_gap_odd_saturation/_proof
desc: Odd saturation of the complete source image admits exact odd lifts and preserves
  full primitive output payment; an independent pair replaces the ternary guard. Proof
  and exact scope.
tags: []
sources: []
created: '2026-10-27T21:40:00Z'
updated: '2026-10-27T21:40:00Z'
---

# theory/g1_tower/L3681_proportional_gap_odd_saturation/_proof

***

## Exact odd lifts and full coefficient payment

Let I=I_h be the canonical integral rank-two source image, J=det I,
k=v_2(J), J_odd=J/2^k. Its odd saturation is

    I^(2)=(I tensor Z_2) intersect Z^2
         =I+2^k Z^2.                                  (OS)

Indeed the right side has two-primary quotient in Z^2, has the same
two-adic completion as I, and has index 2^k. The exponent of the
two-primary quotient of Z^2/I divides 2^k, which proves the equality
of completions and the index assertion. Equivalently, use Smith normal
form over Z and replace each elementary divisor by its two-part.

The finite group I^(2)/I has order J_odd. Consequently every u in
I^(2) has the explicit integral odd lift J_odd u in I. Such a lift
is an actual integral combination of outputs of S_h, hence of actual
source inputs. This uses the SAME original bank and the same bound
v_2 Q(rho)>=K_h. Since J_odd is odd, the bound also holds for u.

Write c=gcd(u_0,u_1)>0. The lift has full content J_odd c and
exactly the same primitive polynomial as u/c. Its complete coefficient
one-norm is (|u_0|+|u_1|)/c and its proved value is K_h-v_2(c).
The odd factor cancels EXACTLY; no input size or missing coefficient
is discarded. A uniform odd lift is used only for certification and
does not inflate the primitive output height.

Thus every odd part of the integral image index is avoidable for this
projectivized output criterion: the power of three in the leading
coordinate, extra source primes, and the source-ideal index alike.
The dyadic quotient is not avoidable this way because a dyadic lift
would consume precision. The all-prime upper theorem remains a valid
result for the original integral image and its original guard, but is
unnecessary for this alternative.

## The guard must be replaced

The old bad lattice B={Q in I:3^e divides c_0} has odd index 3^e in I,
so B^(2)=I^(2). Its fixed congruence cannot distinguish any
odd-saturated module. The projective statement v_3(c_0)<v_3(c_1) still
excludes integer roots for an individual direction, but the old
fixed-modulus counting proof does not pass through (OS).

Use an independent pair instead. Let b_1,b_2 be an exact
Lagrange--Gauss reduced basis of I^(2). Their lengths are its first
and second Euclidean successive minima. Their primitive polynomials
remain independent, so at most one vanishes at any proposed fixed
integer M. If both have unbounded value-minus-full-height margin,
one nonzero value contradicts the divisibility bound for that SAME M.
One short vector alone does not give this argument.

In two dimensions the exact inequalities

    ||b_1||^2<=||b_2||^2,
    2|<b_1,b_2>|<=||b_1||^2

certify the stated successive minima, not just two LLL row lengths.
For an independent vector with second basis coordinate of magnitude
at least two, its perpendicular component exceeds ||b_2||; for
coordinate one, Gauss reduction chooses the least parallel component.
The full coefficient one-norm is paid after this Euclidean reduction.


## Controls and scope

Changing eta reverses the constant coordinate. The argument respects
the a=5 chart requirement 2^d M=eta modulo three. Two independent
polynomials refer to one fixed original integer M, not two finite
realizers. Constant-depth cycles have rational banks and are not
excluded by a finite pair or by odd saturation alone.
