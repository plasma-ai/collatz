---
name: theory/g2_divergence/L4735_full_price_first_meetings/_proof
title: Full-price first meetings and gain normalization — argument
desc: Every ordinary first merger factors through an explicit sibling with the complete original price; a paid merger at price at least one admits gain in (1,3/2].
tags: []
sources: []
created: 2026-10-29T01:12:52Z
updated: 2026-10-29T01:12:52Z
---

# Full-price first meetings and gain normalization — argument

***

Prices are multiplicative coefficients of entire literal shortcut paths;
even steps are included. An odd step groups all following halvings up to
the next odd state. No endpoint is selected by a free congruence choice.

## First meeting

Write X=x_(j+1). Both original and competitor predecessors satisfy
3*x_j+1=2^a_j*X and 3*z+1=2^b*X. Their exponents are congruent modulo
two, because 2 has order two modulo 3. Thus b=a_j+2r and

    z=(2^b*X-1)/3=4^r*x_j+(4^r-1)/3.

Every integer r with b>=1 gives a positive odd integer z: divisibility
by three follows from the same congruence, parity from the numerator,
and positivity from 2^b*X>1. The endpoint X is odd, so b is the exact
valuation. Negative r are allowed when the actual a_j permits them.
The complete competitor price is Q=G*3/2^(a_j+2r), while the original
price is P_(j+1)=P_j*3/2^a_j. Division gives

    Q/P_(j+1)=G/(4^r*P_j).

For an arbitrary merger on a distinct original orbit, choose the first
common odd state along the competitor. If the competitor starts at an
original forward state x_j, the ratio is 1/P_j. If the first meeting is
n, it is a direct ancestor. Otherwise the preceding odd states differ,
so r!=0 and the formula applies. Dividing an even competitor by its
initial power of two only improves its price, so an odd competitor
suffices for existence of paid mergers. Cycles require retaining the
actual laps; the distinct-original hypothesis must not be discarded.

Let M(z) be the supremum of ordinary ancestor prices, including the
identity. Positive affine forcing gives Q*m<=z. Any price Q>=1 therefore
has m<=z. An odd source suffices for a maximum. For each of the finitely
many sources, a repeated positive cycle has multiplier <1: its affine
identity z=Q*z+D has D>0. Removing laps improves the price. The supremum
is consequently finite and attained. This does not give a computable
oracle for M, since those finitely many source futures may be unresolved.

## Normalize the entire ratio

Take a finite merger with P>=1, Q>P and R=Q/P>1. Let q_u be the
competitor's cumulative shortcut prices, starting with q_0=1 and ending
with q_v=Q>=R. At the first crossing q_(u+1)>=R>q_u, the step must be
odd and q_(u+1)=(3/2)q_u. Start instead at the actual positive odd state
m_u. The new price ratio, with the original unchanged, is

    R'=R/q_u,       1<R'<=3/2.

This bounds a ratio, not either exponent in R'=3^h/2^d, nor the length
or complexity of the competitor's word.

## Copy an identical incoming word

The only possible source mapping to y by W is

    m=(2^L*y-B)/3^k=n-2^L*(x-y)/3^k.

It is integral exactly when 3^k divides x-y. Since W groups k actual
odd steps with exponents at least one, reverse it one odd step at a
time. Full divisibility implies divisibility at each intermediate step:
modulo three, the last deposited term is a power of two, and after
removing it the argument continues with one fewer odd step. The inverse
(2^a*z-1)/3 of a positive odd z, when integral, is positive odd. Hence
all intermediate steps exist with the exact specified valuations. Both
incoming prefixes have the same price and cancel in the relative gain.

For y<x, divisibility gives x-y>=3^k. Positivity of m then implies
n>2^L. Equivalently, when n<2^L the negative integer n-2^L has the same
first L parity bits, stays negative, and maps to x-3^k<0. There can be
no positive y<x congruent to x modulo 3^k. This restriction does not
exclude an early differing prefix or a paid pair with y>x.

## Controls and target interface

For native 5x+1, the order of two modulo five is four, so the sibling is
16^r*x+(16^r-1)/5 and the threshold is 16^r*P_j. Its normalization
ceiling is 5/2, attained by 5->13 against the empty original at 13.
For 3x-1 the sibling offset has a minus sign. The cycle through 5 has
word 110 and ratio 9/8 against its empty word; normalization preserves
it. Its limiting potential is zero, so these conditional operations do
not exclude that control.

For a hypothetical positive potential minimum all nonempty forward
prices exceed one, and paid ordinary mergers contradict minimality.
That argument still needs existence of a paying sibling and its ordinary
earlier source. This claim gives exact certification and normalization,
not the missing existence theorem.
