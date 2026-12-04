---
name: theory/models_computation/source_elimination/L10018_additional_block_reductions/_proof
desc: "Native affine words and integer inverse maps give the two reductions and the elementary one-way Z-number bridge."
tags: []
sources: []
created: "2026-10-28T20:15:00Z"
updated: "2026-10-28T20:15:00Z"
---

# theory/models_computation/source_elimination/L10018_additional_block_reductions/_proof

***

## Two exact integer recurrences

Use the shortcut map T and 1=odd. The two three-letter words have affine
maps

    110: 8x'=9x+5, x=3 mod8,
    101: 8x'=9x+7, x=1 mod8.

For an infinite concatenation every boundary x is odd. Put h=(x+5)/2.
Then the path is equivalent to the positive integer recurrence

    8h'=9h+epsilon, h=-epsilon mod8, epsilon in {0,1}, h>=3.

The formulas reconstruct x=2h-5 and its actual native word; they also
preserve positivity. The condition h=-epsilon mod8 includes that the next
block input is odd. Native legality is not inferred from the unnormalized
affine equation alone.

The two eleven-letter words similarly give

    11110111000: 2048x'=2187x+2363, x=2031 mod2048,
    11110110100: 2048x'=2187x+2491, x=1647 mod2048.

Both native cylinders have x=-17 mod128. Therefore

    h=139(x+17)/128, x=128h/139-17

are integral inverse maps on the relevant classes. The equivalent positive
integer recurrence is

    2048h'=2187h+139*epsilon,
    h=-epsilon mod2048, h=0 mod139, h>=139.

The residue modulo 139 is preserved, since 2187 and 2048 are congruent and
invertible modulo 139. Conversely these h conditions give exactly the two
native x cylinders and a positive next integer. Thus these are exact
ordinary-integer obligations, not unrestricted 2-adic paths.

Every original block path grows by strictly more than 9/8 or 2187/2048 per
block because its additive constant is positive. The largest odd run is
three or four, including block joins. Therefore v2(x_t+1) is at most three
or four at every native clock. The C target necessarily excludes both
families. No embedding of their arbitrary positive starts into the L5511
progression is supplied by these reductions.

## The one-way generalized Z-number bridge, rederived

The notation for generalized Z-number sets is that of
[[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto, Lagarias and Pollington, definition (1.4)]].
Only terminology is used; the elementary implication is derived here.

Suppose xi>0 and 0<=frac(xi*(p/q)^n)<1/q for every n, for either of these
two p,q. Write xi*(p/q)^n=g_n+theta_n. Then

    q*g_(n+1)-p*g_n=p*theta_n-q*theta_(n+1)

is an integer strictly between -1 and p/q<2. It is therefore epsilon_n in
{0,1}. For 9/8 set h_n=g_n; for 2187/2048 set h_n=139*g_n. This is exactly
the respective recurrence above, with its retained residue. Discard a
finite prefix to make x=2g-5 or x=128g-17 positive. The native conjugacies
then produce a divergent positive Collatz orbit of the required block type.

Consequently C implies emptiness of each of

    Z_(9/8)(0,1/8), Z_(2187/2048)(0,1/2048).

The argument is one-way. An arbitrary positive block survivor need not have
the small real fractional-part window defining Z. The real correction of
the integer recurrence ranges over a larger interval. No converse, no
reduction to the classical Z_(3/2)(0,1/2) problem, and no proof that either
new block exclusion is strictly weaker than C is asserted. The separate
literature status of these two specific generalized instances has not been
established here. This is not a newly recognized open-problem equivalence
for PAY on the L5511 family.

## Finite lifts, periodic tails and the least-lift criterion

For either recurrence write p,q,d=p-q as (9,8,1) or
(2187,2048,139). A length-n branch word determines the residue

    h_0=-d*sum_(i<n) epsilon_i*q^i/p^(i+1) modulo q^n.

The inverse of p exists modulo q^n. In the second case impose h=0 modulo
139 by CRT. Adding multiples of d*q^n gives positive lifts satisfying the
stated lower threshold. Thus every finite word has such a lift, with no
claim that these lifts represent one fixed infinite survivor.

For an eventually periodic infinite word the convergent q-adic sum above
is rational. As an ordinary real geometric sum its value is in [-1,0].
It cannot be a positive h. If periodicity begins later, apply this to
that positive boundary. This excludes eventual periodicity, not all paths.

Let m_n be the least admissible positive h surviving n blocks. These
integers exist and are nondecreasing. A positive infinite survivor bounds
them. Conversely, if they are bounded they eventually equal one integer M;
that M survives every depth and is an infinite survivor. Exclusion is
therefore equivalent to m_n tending to infinity. The finite evidence
enumerates every word only through depth 16 and does not prove this limit.

## Controls

For 3x-1 the words 110 and 11110111000 are positive cycles through 5
and 17. They have the same homogeneous multipliers, with different affine
constants. No conclusion is drawn from expansion alone. The 5x+1 native
constants and cylinders also differ. Positivity and the exact plus-sign
integer recurrences are retained throughout the asserted implications.
