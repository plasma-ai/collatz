---
name: theory/models_computation/L9483_padding_rank_increments/_proof
title: "Proof of repeated omega rank increments"
desc: "A unit-preserving odd block creates a pumpable zero-padding interval, and genuine halving paths give the rank bound."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Proof of repeated omega rank increments

***

Write |n| for the binary length of a positive integer. Let a Q-state
automaton recognize S in least-significant-first numeric alignment. A
nondeterministic automaton also suffices: fix one accepting run when pumping.

## A positive integer block with a long zero interval

Fix a positive y with 3 not dividing y. Choose k>=1 so that

    3^k > 2^(k+Q+1) y.

The integer 2 generates the units modulo 3^(k+1). For completeness,
4=1+3 and the binomial expansion inductively give

    v3(4^(3^t)-1)=t+1.

Thus 4 has order 3^k modulo 3^(k+1), and 2 has order 2*3^k,
the number of units. There are arbitrarily large j>=1 satisfying

    2^j y = -1 (mod 3^(k+1)).

For one such j put

    H=(2^j y+1)/3^k,       x=2^k H-1.

Here H is an odd positive multiple of 3. In particular x>1 and
x=-1 modulo 3. For 0<=i<=k the literal formula is

    T^i(x)=3^i 2^(k-i) H-1.

Every source with i<k is odd and exceeds one; the endpoint is 2^j y.
These are actual positive integer paths obeying the halt rule. The next j
halvings reach y. No behavior after y is assumed.

The choice of k gives

    x < (2^k/3^k) 2^(j+1) y < 2^(j-Q).

The first strict inequality uses 2^j y+1<=2^(j+1)y and the final subtraction
of one. Therefore |x|<=j-Q. In the convolution of (x,2^j y), columns
|x| through j-1 have ended source track and zero target digit. There are
at least Q such identical columns.

## Pumping keeps the source fixed

The pair (x,2^j y) belongs to S by the finite-orbit-pair hypothesis.
Among the Q+1 run states at the boundaries of the indicated zero interval,
two coincide. Pump the intervening p columns, where 1<=p<=Q. In zero
padding these columns are (0,0); in end-marker padding they are
(end,0). For every t>=0 the resulting accepted canonical pair is

    (x, 2^(j+p*t) y).

The source is the same ordinary integer x. The target's top word y merely
moves p*t positions higher. The last non-padding column and both canonical
word guards are preserved. The pumped targets are not asserted to lie on
x's actual orbit: they are forced members of the comparison S.

For each such target there is, independently, the actual positive integer
halving path of length j+p*t to y. Every edge of this path belongs to S.
Well-founded rank therefore satisfies

    rho(x) >= rho(2^(j+p*t)y)+1
           >= rho(y)+(j+p*t)+1.

Taking the supremum over t gives rho(x)>=rho(y)+omega. This is ordinal
addition on the right. Transitivity of S is not used here beyond any use
needed to obtain its finite-orbit-pair hypothesis.

## Iteration and the finite-layer consequence

Set y_0=1 and repeatedly apply the construction to y_i, obtaining y_(i+1)
not divisible by 3. It follows by induction that

    rho(y_i) >= omega*i.

Consequently the height sup_x(rho(x)+1) is at least omega^2. This sequence
is a sequence of different constructed predecessors, not an infinite forward
Collatz orbit.

Suppose instead that a function F maps the domain into
{0,...,d-1} x N and strictly decreases on S. The ordinal value

    r(n)=omega*F_1(n)+F_2(n)

decreases on S, so well-founded induction gives rho(n)<=r(n). The height
is at most omega*d, strictly below omega^2 for every finite d. This
contradicts the preceding bound. The coordinates need not be automatic
functions; only S was assumed regular.

A transitive relation containing every nonterminal T edge contains all its
nonempty finite orbit pairs by induction. The strict comparisons sought by
the automatic-order certificate would therefore satisfy the hypotheses, but
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486]]
shows that no synchronous irreflexive transitive all-edge relation exists, so
this application is empty.

## Controls and scope

For the signed map the literal cycle 5->7->10->5 already precludes an
irreflexive transitive all-edge relation. For the quinary map the cycle
13->33->83->208->104->52->26->13 does the same. The height argument does
not claim that these controls admit a well-founded comparison. The binary
halving map alone has numerical greater-than as an automatic order of height
omega; it lacks the odd block that creates the required padding interval.

No relation meets these hypotheses, at any height. For transitive relations
this follows from
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486]],
since a well-founded relation is irreflexive and the orbit pairs include every
edge. In general,
[[theory/models_computation/L13430_orbit_pair_relation_cycles/_index|L13430]]
adds a closing pair from a repeated automaton state to the block above and
gives every synchronous relation containing the halted orbit pairs a cycle
through a ternary unit. The rank bounds proved here therefore hold only
vacuously; the block and pumping sections are the substantive content. This
proof does not iterate an omega increment into an omega-squared increment
below one fixed source. That stronger step would require another construction.
