---
name: theory/g2_divergence/L4730_ge_inverse_entry_factorization/_proof
title: Proof of the GE entry factorization
desc: The small ternary suffix-offset window prevents a first negative scale and yields the exact inverse-maximum formula.
tags: []
sources: []
created: 2026-10-28T22:37:28Z
updated: 2026-10-28T22:37:28Z
---

# Proof of the GE entry factorization

***

**Verification.** Author-recorded proof only; no independent review.

Let x=36m+31>0 be an odd normalized head, with m a nonnegative integer.
Use the shortcut map and prices defined on the claim card.

## Same-count comparison

Use odd clocks, with U_a(z)=(3z+1)/2^a. The two GE exponent blocks are

    a(0)=(1,1,2,1,2),   a(1)=(1,2,1,1,2).

For an exponent word a of length k and total A, write

    U_a(z)=(3^k z+C_a)/2^A,   D(a)=C_a/3^k.

At a head the two deposits are 251 and 287, so every finite complete GE
suffix has D< H=287/115. This follows either by summing its affine maps or
by the invariant inequalities

    251/243+(128/243)H < H,
    287/243+(128/243)H = H.

Of special relevance is a suffix starting immediately AFTER an exponent
two. Its remaining partial block is respectively (1,2), empty, (1,1,2),
or empty. Adding an arbitrary finite GE continuation bounds its D by

    319/115, 287/115, 251/115, 287/115,

all strictly less than 4. These are bounds on literal finite words; no
infinite ordinary realization is assumed.

Compare any ordinary inverse word b of the SAME odd count with such an
original suffix, both ending at the same odd head. Reverse the two words
together. At each aligned pair write

    y=2^s x+d,   s=B_reversed-A_reversed.

At the common endpoint (s,d)=(0,0). Reversing original exponent a and
competitor exponent b gives exactly

    s'=s+b-a,
    d'=(2^s'+2^b d-1)/3,
    q'=(1+2^a q-2^(-s'))/3,   q=d/2^s.

As long as s>=0, d is an integer because x and y are actual integers.
Until a first negative s, induction gives d>=0. Dropping the last negative
term in the q recurrence bounds q by D of the original suffix already
reversed.

Since a is 1 or 2 and b>=1, a first negative s could occur only from s=0
with a=2,b=1. Both aligned states are odd, so d is even. Integrality of

    y_before=x_before/2+(4d-1)/6

forces d=1 modulo 3. Hence nonnegative even d must be at least 4. But the
previous q=d is bounded by one of the four displayed constants, at most
319/115. This is impossible. Therefore s>=0 throughout, d>=0 throughout,
and the competitor's total halving cost is at least the original's.

This proof applies to any odd suffix of a finite GE word ending at a head,
not just a suffix beginning at a head. It proves

    Q_competing <= P_original_suffix

whenever their odd counts agree. It does not cover additional earlier odd
steps of the competitor; those are precisely the remaining construction.

## Entry factorization

Fix a positive head x and J actual following GE blocks, with endpoint X,
k=5J odd steps and multiplier beta^J, beta=243/128. Define S_J to consist
of all pairs (s,d) realized by literal ordinary inverse words of exactly k
odd steps to X, as above. The proof gives

    s>=0,  d>=0,  d/2^s <= D(original J blocks) < H,
    y=2^s x+d,  Q(y->X)=beta^J/2^s.

The pairs encode uniform affine word identities, but the applications here
always use the fixed actual positive x. No new representative is substituted.

An ancestor z of X using K>=k odd steps splits uniquely at its last k
steps. If its earlier gain to y is G, then

    Q(z->X)=G beta^J/2^s.

For an unchanged original n reaching x with price P_entry, the full original
price to X is P_entry beta^J. Strict payment is therefore exactly

    G > 2^s P_entry.                                  (entry inequality)

For K<k, apply the same-count result to the final K odd steps of the original. At a Lambda
minimum the multiplier from n to their initial state is at least one, so
the competitor cannot beat the full original price. Thus every paying
competitor must cross the binary entry in odd count.

There is also an unconditional finite-head identity. Let M(z) denote the
attained maximum of all ordinary ancestor multipliers, as proved below.
Every nonempty odd-clock prefix of a GE path beginning at a head has price
strictly greater than one. Consequently K<k ancestors have Q<beta^J, while
the original head itself gives beta^J. Maximizing ancestors may be taken odd
(removing initial even divisions strictly increases their multiplier), and
the longer case gives

    M(X)/beta^J = max_(s,d in S_J) 2^(-s) M(2^s x+d).    (maximum identity)

The maximum is attained, even though S_J need not be finite: an attained
maximizing ancestor of X supplies a maximizing pair. At a hypothetical
Lambda-minimum original, M(x)=P_entry, so the exact missing inequality is
that the right side of maximum identity eventually exceeds M(x). No assertion that
it must do so has been proved. Its equality at a hypothetical minimum is
still the intended contradiction interface, not a prohibition on proving
the strict inequality.

For a fixed actual future, S_J is nested as J grows: append the original
next block after any existing merger. Its restriction to bounded s is
finite. This does not give a uniform stabilization time or an improving
prefix. The finite tests impose the stronger bound s<=10 at EVERY reverse
intermediate state, not just at the final entry, and cannot certify the
whole bounded-final-scale set.

## Attainment and the minimum interface

For any positive ordinary path z to X with price Q, its affine identity
gives Q*z<=X. Thus sources with Q>=1 lie in the finite set 1,...,X.
For each source the trajectory is unique. If X repeats, its positive
cycle has multiplier strictly below one: X=Q_cycle*X+c with c>0.
Repeated circuits therefore decrease Q geometrically. There are only
finitely many ancestor-price values at least one, so M(X) is finite and
attained. Removing initial even steps raises price, hence a maximizing
source may be taken odd when X is odd.

For completeness, the prices of the nonempty odd prefixes of the two
GE blocks are respectively

    3/2,9/4,27/16,81/32,243/128;
    3/2,9/8,27/16,81/32,243/128.

All exceed one. This justifies the strict bound for a competitor with
fewer than k odd steps in the maximum identity. A competitor with initial
even steps is bounded by the odd competitor obtained by deleting them.

At a hypothetical attained positive-potential minimum n in a class
closed under inverse prefixes and actual mergers, every state of n and
every ancestor of that state belongs to the class. The scaling identity
Lambda(x_t)=P_t*Lambda(n) gives P_t>=1 and Q<=P_t for every ancestor
price Q at x_t. Since n supplies P_t, M(x_t)=P_t. This equality is the
intended contradiction interface: it is not a prohibition on constructing
a strictly improving ancestor. Existence and attainment of that minimum
are separate premises, supplied for the divergent-H2 class by
[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|L4706]] and
[[theory/g2_divergence/L4721_positive_potential_minimum/_index|L4721]].

## Scope and controls

All states in the comparison are actual positive odd integers, so their
differences are integral and their chosen exponents are exact valuations.
No new CRT representative replaces the original. At the first negative
scale the division by three forces d=1 modulo 3; the finite GE offset
window is essential. Outside GE, 1 with 41 exponent-two steps and 27 with
its actual 41 odd steps both reach 1, at halving costs 82 and 70. The
latter crosses from (s,d)=(0,376) at reverse step 22.

For native 5x+1 the recurrence is divided by five, the crossing congruence
is d=4 modulo 5, and the block price is 5^5/2^7. The positive affine
inequality used for M is false for the positive 3x-1 cycle through 5:
(9/8)*5>5. No control exclusion follows from this comparison theorem.
