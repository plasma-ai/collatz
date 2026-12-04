---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/seam_arithmetic
title: "Full-word seam arithmetic and preserved controls"
desc: "The exact adaptive-seam residue retains its word-dependent numerator, and gcd bounds alone neither classify transfer nor produce a native output."
created: 2026-10-28T12:40:00Z
updated: 2026-10-28T12:40:00Z
---

# Full-word seam arithmetic and preserved controls

## Ordered insertion seams

For one source with odd gaps ell_j and odd phases n_j at offset s,
put L_j=sum_(i<j) ell_i, Q=2^p, A=3^k, D=Q-A and
h_j=2^L_j 3^(k-j). Insert 10 before the ordered odd seams
b_1<=...<=b_r, allowing repeats. Put D_r=4^rQ-3^rA. The fixed
output value before the seam-zero insertions is exactly

    y_0=n_0-T/D_r,
    T=sum_(m=1..r) h_(b_m)(n_(b_m)-s)4^(m-1)3^(r-m).

One derivation uses g_j=h_j(n_j-s). The native gap recurrence gives
g_(j+1)-g_j=s[(4/3)h_j-h_(j+1)]; summing by parts at the ordered
insertions gives the displayed formula. Equivalently, direct affine
composition of the edited blocks gives it, including repeated seams.

Substitute the source prefix formula for n_j. Then

    T=A(4^r-3^r)n_0+s beta,
    beta=sum_m [sum_(i<b_m)2^L_i 3^(k-1-i)-h_(b_m)]
                *4^(m-1)3^(r-m),
    y_0=s(4^r S-beta)/D_r,  D n_0=sS.

The factor s in the last formula is essential. At unit offset and
for an ordinary integer source, native integrality is equivalent to
D_r dividing A(4^r-3^r)n_0+beta. Set

    G=gcd(D,4^r-3^r)=gcd(D_r,A(4^r-3^r)).

It requires G dividing beta. If this holds, division by G and
inversion of the remaining coefficient determines one residue n*
modulo D_r/G. Also

    D_r/G >= D_r/(4^r-3^r)>Q.

Under the qualified size premise in
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]],
M<Q makes the condition n_0=n* with the least nonnegative residue.
This does not exclude adaptive placements: beta depends on the entire
source word and those placements. The value equation remains open.
The new block constructions use no such external size premise.

## Gcd facts and their limits

[[theory/models_computation/L5211_cycle_transfer_modulus/_index|L5211]]
is the slope-discrepancy gcd bound; it does not prove independence of
the edited numerator from the new divisor. For an integer type
multiple, sigma_a=(Q^a-A^a)/(Q-A) satisfies the exact equality

    gcd(sigma_a,D)=gcd(a,D),

because sigma_a=aA^(a-1) modulo D and gcd(A,D)=1. General
same-slope types need not be integer multiples of a nonprimitive type.

Two examples prevent a stronger arithmetic classification. The types
(13,7) and (5,3) have divisors 6005 and 5, so the different-type
output divisor can divide the source divisor completely. For types
(5,3) and (33,19), the divisors are 5 and 7427673125; after removing
their gcd, the quotient 1485534625 is still divisible by 5. Removing
the gcd need not leave a coprime cofactor. Moreover a structural
numerator factor can cancel an entire added divisor, as repeating an
already constructed word demonstrates.

## Offset 235 and the all-r controls

The source word 11100 at offset 235 is
893,1457,2303,3572,1786. Appending 10 gives
445,785,1295,2060,1030,515,890, with maxima 3572>2060.
More generally the native family is offset s=5t, odd t>0, with
source minimum 19t. Its terminal insertion has

    D_r=4^r*32-3^r*27,
    native exactly when D_r divides 70t,
    t=(D_r/gcd(D_r,70))u, with u positive and odd.

The complete finite candidate range is D_r<=70t. For t=47 it is
r=1,2,3 and only r=1 works. This is a parameterized certificate at
its actual offset; s=1 is not in the source family. The source is
235 times the rational unit cycle through 19/5, or 47 times the
native offset-5 cycle through 19. Neither division supplies a unit
integer cycle. Inserting at each of its three odd seams gives native
maxima 2060,1700,1790; the minimum seam is not uniquely safe.

The terminal unit word 10 remains terminal under the insertion.
For the rational unit words 11100 and 1100, the first positive
denominators 47 and 37 exceed the absolute necessary numerators
14 and 2. Their monotone growth excludes every r>=1.

For the native 3x-1 cycles through 5 and 17, use the fixed-point
word 1 with multiplier ratio 3/2. The first denominator magnitudes
11 and 2465 exceed the numerators 4 and 2224. For the two 5x+1
cycles through 13 and 17, use the fixed-point word 11000 with ratio
25/32. The first denominator is 971, exceeding 36 and 48. In each
case the magnitudes strictly increase and are coprime to the inserted
odd multiplier, proving the all-r exclusions. The evidence also
reconstructs the literal formulas for the first eight values as a
check on signs and word conventions.

These exclusions delimit the original terminal-word family. They
are not promoted to an exclusion of all arithmetic block editing.
