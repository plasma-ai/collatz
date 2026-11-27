---
name: theory/g0_cycles/L2368_contextual_numerator_rigidity/_proof
desc: "Exact argument and scope for L2368."
tags: []
sources: []
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:45:00Z
---

# theory/g0_cycles/L2368_contextual_numerator_rigidity/_proof

***

For a word w of length m and total E, the unsigned affine map is
(p^m x+R(w))/2^E. Its signed companion has linear part
(prod eps)p^m/2^E and constant part J(w,eps)/2^E. Composition with a
fixed head and tail gives both asserted change formulas. Keeping an
interval's length, total and sign parity fixes its linear map, so the
changes of disjoint intervals add without cross terms.

For j>=1 every positive word has j<=A_j<=E-m+j. The minimum is attained
when all surplus E-m is in the last letter; the maximum puts it all in
the first. Summing the resulting geometric series gives the asserted
minimum and width. At m>=2,

    R(w)-p^(m-1)=2^a_0 R(a_1,...,a_(m-1)),

where the tail numerator is odd. Its exact binary valuation recovers
a_0. Repeating recovers every letter except the last, which the given
total determines. For m=1 there is only one word of a given total.
This proves injectivity. A context coefficient 2^E_head*p^n_tail
is a unit modulo q. Thus q divides the interval numerator difference;
a nonzero difference has magnitude at most the displayed width.

For fixed exponents, expand J as a sum with coefficients +1 or -1.
The signs are the suffix products of the eps_j, up to the common
minus sign, so their sequence determines the flags. At the earliest
changed coefficient, its difference has valuation A_j+1; every later
changed coefficient has strictly higher valuation. Cancellation to
zero is impossible. This proves signed injectivity.

It remains to justify the inverse-grid criterion. The literal word has
positive exponents, positive forcing and positive gain denominator
2^(2a)-p^(2t). Its standard affine fixed point is positive, and every
phase is an odd numerator divided by an odd denominator. Direct
substitution verifies that the paired equations give its l,sigma
coordinates. At every cyclic cut, |J|<=R, so

    |W|/S <= [(B-1)/(B+1)] [(2^a-p^t)/(2^a+p^t)] < (B-1)/(B+1).

Thus 0<sigma<l<B^2*sigma throughout the complete source.
If the full residuals divide R,J, S,W are integers, so
l,sigma can only have dyadic denominators. Their odd-denominator
property makes both integral, and their odd numerators make them odd.
Every subsequent literal phase, obtained by dividing an integer by
a power of two, is again integral by the same odd-denominator property.
Conversely, an ordinary source has integral S,W and therefore the two
full divisibilities. Positivity and the exact exponents came from the
same complete literal word, not from divisibility alone.

For beta=gamma^2, writing X=2^sum(gamma), Y=p^len(gamma), the unsigned
numerator has factor X+Y and the sum denominator is (X-Y)(X+Y).
The correct reduced sum test is therefore
(X-Y)/gcd(X-Y,f(B+1)) dividing R(gamma). The signed denominator
X^2+Y^2 remains complete. This reduction is unavailable for a
primitive, unrepeated normalized sum word.
