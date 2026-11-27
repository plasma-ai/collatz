---
name: theory/g2_divergence/L4872_half_source_balance_price/analysis
title: "Ordinary balance price: partial arguments and exact controls"
desc: "First-balance sign, a negative-root identity and the unproved ordinary-lattice bound."
tags: []
sources: []
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:15:00Z
---

# Ordinary balance price: partial arguments and exact controls

***

The statement concerns actual fixed originals, not independently selected
ballot words. Use X_t=T^(t+1)(n), Y_t=T^t((n-1)/2),
a_t=s_n(t+1)-s_h(t), and B_t=X_t-3^a_t Y_t.

## A proved first-balance sign

Initially a_0=1 and B_0=2. For the actual parities e_x,e_y,

    a'=a+e_x-e_y,
    B'=(3^e_x B+e_x-3^a' e_y)/2.

Before the first zero lag, B is integral and B<=3^a-1 is invariant.
For 00,10,11 substitution proves it directly. For 01 one has a>=1
and B'<=(2*3^(a-1)-1)/2; integrality then gives B'<=3^(a-1)-1.
At the first a=0 one therefore has X<=Y. Equality is a merger.

Let u be n's first L=t+1 letters and v the first L letters of n-1,
namely a zero followed by h's first t. At first balance the two words
have the same weight s, and every proper nonempty prefix of u has more
ones than that of v. Writing C(w)=sum_i 3^(s-i)2^k_i gives

    2^L D=C(v)-C(u)-3^s,    D=Y-X>=0.

The desired remaining bound is C(v)-C(u)-3^s<2^L n. No induction
through later returns from negative lag is supplied by the sign argument.

## Exact first-clearing formulation


Let u,v be these two original words, of length L and common weight s, at their first balance. Thus u is the word of n, v that of n-1, and v begins
with zero. Write C=C(u), and put

    z_0=-(C+3^s)/(2*3^s)=-P/3^s,
    P=(C+3^s)/2 in Z, 3 does not divide P.               (15)

The integer assertion follows because u starts with one, so C is odd; its
last one makes C a ternary unit. The negative rational -C/3^s is the zero
root of the complete input branch. Moreover

    h-z_0 = 2^(L-1) X/3^s,       X=T^L(n).

Consequently z_0 follows h's actual first L-1 parity letters. There are s
output odd steps, with the last at clock L-2, since a first balance ends in
input/output bits 0/1. Its reduced denominator remains 3^(s-j) after j of
these odd steps. Its first integer is therefore reached exactly at clock
L-1 and is

    T^(L-1)(z_0)=Y-X=D.                                  (16)

The sign argument above gives D>=0. Thus the first-balance price is
an ordinary-lattice bound on the first integer reached by this particular
negative rational, not a price proved merely by the ballot order.

If D>0, the first transition from nonpositive to positive starts at an odd
rational in (-1/3,0), and lands below 1/2. Subsequent odd steps multiply
z+1 by 3/2; even steps do not increase z+1. Hence

    D+1 < (3/2)^s.                                      (17)

This pays n whenever (3/2)^s<=n+1, but there is no proved bound of that form
on a general first balance. For example n=4347 has its first balance at
L=65, s=41, with D=310; (17) is far too large to pay n. This is a failure
of that sufficient estimate, not a counterexample to D<n.

The retained `evidence/main.py` exhausts the first-balance binary tree for n=3 modulo 4
through length 21. Its state contains the least original residue r modulo 2^L, both
endpoints and both powers of three. Extending by binary digit b changes
r to r+b*2^L and each endpoint by b times its prefix power of three before
the next actual step. At balance the endpoint difference is independent
of a higher binary lift; testing the least positive r tests that complete
cylinder. There are 283146 visited extensions and 8365 first-balance
leaves, with no price failure. A separate set of 4493 structured and
reproducible random originals, up to 257 bits and at most 2000 paired steps,
has 1881852 zero-lag cuts and no price failure. The latter is a bounded
prefix test, not a claim that every tested orbit was followed to completion.
Neither calculation supplies a theorem on an arbitrary ordinary source.

The positive rational extension of the price is FALSE, even retaining the
two actual histories and the entire displayed input floor. Set

    n=111-2^23/80001=491503/80001,
    h=205751/80001.

These have the same first 23 binary parity letters as the ordinary pair
111,110:

    u=11110110111111001111000,
    v=01110011110101101110111.

The first balance has X=115328/2963, Y=162736/2963 and D=16>n>1.
Every displayed input iterate is at least n. This refutes an argument
using only the ballot words, positivity and the displayed forward floor;
it does not refute the ordinary price. The exact missing input in such an
argument is ordinary integrality of the original, not finite-word
consistency. The example's full future H2 or divergence is not asserted.

There is also a control within the quinary class n=3 modulo 4: for 5x+1,
n=23 and h=11 have a later balance at clocks 17,16 with X=8749, Y=8958,
and D=209>23. In the ternary n=111 example, the first
balance has D=16 and one common odd step gives D=24; a state-only
nonincreasing-difference induction is false.

The price remains OPEN at the ordinary-lattice first-clearing
bound (15)-(16), and at the corresponding bound through later returns.
The binary-cylinder and rational-root attacks did not prove the proposed bound. [[theory/g2_divergence/L4870_recurrent_lag_renewal_transport/_index|The recurrent-lag consumer removes this price from its hypotheses]] but leaves its own cofinal timing supplier open.


## Occurrence and controls

Cofinal zero-lag visits do not follow from the finite tests. The complete
ordinary comparisons for n=27 and n=31 have eventual lags eight and
seven and never visit zero. These convergent controls do not refute a
bad-source-restricted occurrence theorem. If h is bounded and n diverges,
the lag instead tends to positive infinity; that branch remains separate.
For 5x+1, even the first-balance sign fails for n=3 at clocks 2,1,
where X=4,Y=3. For 3x-1 the cycle 5,7,10 retains its inverse-numerator
obstruction. None of these controls is an ordinary divergent ternary orbit.
