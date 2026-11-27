---
name: theory/g0_cycles/literal_compensation/L10619_reflected_half_clock/_proof
desc: "The reflected half-clock seam and a signed coefficient recurrence give an exact integer-fold consumer, without a nonemptiness theorem."
tags: []
sources: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:34:08Z
---

# theory/g0_cycles/literal_compensation/L10619_reflected_half_clock/_proof

***

The two source coordinates obey

    2^e_i x_(i+1)=3x_i+b,
    2^e_i z_(i+1)=3z_i+b2^d_i.

Indeed d_(i+1)-d_i=e_(i+k)-e_i. The difference x_i-z_i is never
zero: two odd integers cannot have a nontrivial dyadic ratio, and
equality at d_i=0 would repeat a phase before the primitive return.
Since d_k=-d_0, substituting the two affine coordinates in
r_k=2^(-d_0)r_0 gives alpha_k=1-alpha_0.

Subtracting 3r_i from the next clock row gives

    2^e_i r_(i+1)-3r_i
      = b[alpha_(i+1)+(1-alpha_(i+1))2^d_i]
        +3(alpha_(i+1)-alpha_i)(x_i-z_i).

Thus the required forcing b2^h_i is equivalent to

    alpha_(i+1)=
      [3alpha_i(x_i-z_i)+b(2^h_i-2^d_i)]
      /[3(x_i-z_i)+b(1-2^d_i)].

The denominator equals 2^e_i(x_(i+1)-z_(i+1)), which is nonzero.
This solves each row; it does not solve the return condition by itself.

For an integer trace the reflected seam gives h_k=h_0-d_0. Set
f_i=e_i+h_(i+1)-h_i, including this last h_k. Dividing each clock
row by 2^h_i gives 2^f_i y_(i+1)=3y_i+b. Both y values are odd
positive integers, so f_i=v2(3y_i+b)>=1. The seam gives y_k=y_0,
and sum f=sum_(i<k)e_i-d_0=a.

The second half is forced by r_(i+k)=2^(-d_i)r_i. It is integral
precisely when h_i-d_i>=0, and has valuation h_i-d_i. Direct
substitution using the d-difference identity verifies its rows and
full seam. The two cap inequalities and minimum-zero condition
therefore describe exactly the normalized full clock. To prove the
seed bound, iterate the positive row forcing around the full source:
r_0 is b/D times a sum of positive weights times 2^h_i, while x_0
uses the same weights times 1. Thus x_0<=r_0<=2^H x_0. This is
the finite completeness bound, not an existence assertion.

A constant alpha must be 1/2 by the reflected seam. Its forcing is
b(1+2^d_i)/2. For d_i nonzero the reduced odd numerator has a
factor 2^abs(d_i)+1>1, which no common dyadic rescaling removes.
If all d_i=0, the identity for consecutive d values makes the two
source halves identical, contradicting primitivity. This obstruction
is scoped to constant coefficients and dyadic rescaling.

Rational normalization of the mean at each state is also restricted.
Let F_i=(1+2^d_i)/2 and divide that mean by F_i. The next row's
divider becomes 2^e_i F_(i+1)/F_i. This is a power of two only if
adjacent F values have the same odd part, namely 1 at d=0 and
2^abs(d)+1 otherwise. Thus this particular normalization works only
at constant absolute half height. On the native233 source starting
647, d changes from -3 to -2 and F_next/F=10/9; the divider is
20/9, not a literal power of two. Variable signed coefficients avoid
that edge obstruction but still need an admitted reflected return.

At cap four the source-only search recovers all fifteen reduced
native233 classes from each of the sources through 647,727,1015.
For the first source a trace is

    r=(1159,1855,2899,4465,3407,5227,7957,6026), r_8=9272,
    h=(0,0,0,0,0,0,0,1), d=(-3,-3,-2,-2,-2,-1,-1,0).

It closes the target(1159,1855,2899,4465,3407,5227,7957,3013)
with exponents(1,1,1,2,1,1,3,3). The endpoint coefficients are
-3397/699 and 4096/699; their sum is one. This is a signed,
source-selected literal return of primitive period eight below the
original sixteen. Native125 has no such fold at any cap by L10617.
The native successes do not force a unit-forcing return.
