---
name: theory/g0_cycles/L2926_isolated_one_block_descent/_proof
desc: "Explicit return-word conjugacy, full ordinary reconstruction and strict block and minimum descent."
tags: []
sources: []
created: 2026-10-27T07:12:28Z
updated: 2026-10-27T07:12:28Z
---

# theory/g0_cycles/L2926_isolated_one_block_descent/_proof

For a positive exponent word w of length K and total A, write

    F_w(x)=(3^K*x+rho_w)/2^A,
    Delta_w=2^A-3^K.

Here length means number of odd steps, without requiring K to be odd.
The numerator rho_w is the sum of 3^(K-1-j)2^E_j over prefix
exponents E_j. It is an odd positive integer. A closed positive source
has Delta_w>0 and x=rho_w/Delta_w. Every rotated phase has this
same unreduced denominator, which is coprime to six.

## The source decomposition

A word with isolated ones pairs each one with its following two to form
P=(1,2). Every unpaired two is E=(2). A positive cycle cannot consist
only of P: its affine slope is a power of 9/8 greater than one and its
translation is positive. If it consists only of E, its unique positive
fixed point is one, so it is trivial. Thus there is at least one E and
one P. Cutting after each E gives W_r=P^r E, including r=0 when
two E letters occur consecutively.

The source word is primitive, so its number m of exponents above one is
the primitive block count. The decomposition gives m=sum(r+1).

## The actual target words

Fix 0<=h<=min r. Put H_h(x)=lambda_h*x+mu_h as on the card, and
define V_h=(1^(2h),h+2) and

    V_r=(1^(2h+2),(2,1)^(r-h-1),h+3),  r>h.

Both W_r and V_r have length 2r+1 and total 3r+2. Direct composition
of P and E gives

    rho_(W_r)=15*9^r-14*8^r,
    Delta_(W_r)=4*8^r-3*9^r.

The identities

    15lambda_h-3mu_h=3+8(4/9)^h,
    4mu_h-14lambda_h=-10/2^h

therefore give

    lambda_h*rho_(W_r)+mu_h*Delta_(W_r)
      =(3+8(4/9)^h)9^r-10*8^r/2^h.                 (1)

At r=h, (1) is 3^(2h+1)-2^(2h+1), the numerator of V_h.
For r=h+1+j, compose a prefix of 2h+2 ones, j copies of (2,1),
and the final exponent h+3. The prefix has numerator
3^(2h+2)-2^(2h+2), and (2,1)^j has numerator
7(9^j-8^j). The resulting numerator is

    (3^(2h+3)+72*4^h)9^j-80*4^h*8^j,

which is exactly (1). Thus, as affine maps over the rationals,

    F_(V_r) H_h = H_h F_(W_r)                     (2)

for every r>=h. This constructs the target word; it does not assume
that a target satisfying a conductor test has already been selected.

Concatenate (2) around the actual closed source. Its image at each
boundary is H_h(x), and the concatenated V word closes with the
original presented K,A. Its within-block values are obtained using the
literal positive branches (3z+1)/2^e.

## Positivity and ordinary integrality

One has 0<lambda_h<1 and mu_h>0. At h=0 these numbers are 7/9
and 2/9; at h=1 they are 101/162 and 151/162. For h>=2 the
lower estimates lambda_h>=2/3-5/12>0 and
mu_h>=7/3-25/12>0 suffice. Since (4/9)^h<=2^(-h),
lambda_h<=2/3+2^(-h)/9<1 for h>=1. Consequently all target
boundary values, and then all literal intermediate values, are positive.

Both coefficients of H_h belong to Z[1/6]. An ordinary source therefore
puts every target boundary in Z[1/6]. On the other hand, the full target
word has exactly the source's K,A and has integer forcing numerator.
Its boundary fixed point is rho_target/Delta, where
Delta=2^A-3^K is coprime to six. Hence each boundary value lies in

    Z[1/6] intersect (1/Delta)Z = Z.              (3)

The same argument applies to every intermediate phase: forward literal
transport from an integral boundary has only dyadic denominators, while
rotation of the full closed target gives an odd denominator dividing
Delta. Thus every phase is an ordinary integer. Its rotated numerator
and Delta are odd, so it is odd. The relation
3z_i+1=2^e_i z_(i+1) then has exactly the stated valuation e_i.

This is where one closed ordinary source is used. A rational source is
only known to produce a target whose reduced denominator divides its
own. A finite ordinary source path alone does not justify (3).

## The ranks and nontriviality

W_r has r+1 exponents above one. V_h has one; V_r for r>h has
r-h. Thus the loss is h at r=h and h+1 at r>h. For h>=1 every
block loses at least one. For h=0 at least one r is positive and loses
one; the r=0 blocks are unchanged. The total presented block count
strictly decreases. Passing to the target's primitive period can only
decrease it further.

The target contains an exponent one. For h=0 this follows from any
positive r; for h>=1 it follows from every target prefix. The positive
ordinary fixed point one has exponent two at every step. The constructed
target is therefore nontrivial, even if its word has a shorter period.

For the independent minimum comparison, every source minimum occurs at
a W boundary. Indeed P(x)=(9x+5)/8>x for x>0, and its first odd
step (3x+1)/2 also exceeds x. No state strictly inside a P run is
smaller than its initial boundary; the final E endpoint is the next
boundary. Moreover

    7(1-lambda_h)-mu_h
      =20*2^(-h)-(56/3)(4/9)^h > 0.               (4)

The inequality follows on factoring 2^(-h) and using (8/9)^h<=1.
Every nontrivial positive ordinary cycle has minimum greater than seven:
1 is fixed, 3 goes to 5 and then 1, and 7 goes through
11,17,13,5 to 1. For its minimum x_min, (4) gives
H_h(x_min)<x_min. The target contains that boundary value, so its
own minimum is strictly smaller as well. No maximum decrease is asserted.

Choosing a globally least primitive block count among hypothetical
nontrivial positive cycles now excludes the stated isolated-one binary
source class from that choice. This is a subclass descent. Its target
can have consecutive ones or exponents above two, so iteration within
the source class and exclusion of every cycle in that class do not follow.

## Controls

For ax+c with odd multiplier a, the h=0 identity transports with

    H_(a,c)(x)=((a*a+2*a-8)x+2c)/(a*a).

At a=5 its slope is 27/25, so the positive minimum contraction is
lost. At a=3,c=-1 the positive cycle through five is the pure P word:
it has no E and its conductor is negative. The cycle through seventeen
has consecutive ones and an exponent four. The known multiplier-five
cycles have consecutive ones or exponents at least three. Negative
3x+1 cycles fail positivity. Thus the scope and the strict comparison
retain the required sign and multiplier distinctions.
