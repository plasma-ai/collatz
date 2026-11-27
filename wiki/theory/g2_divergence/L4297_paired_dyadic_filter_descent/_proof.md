---
name: theory/g2_divergence/L4297_paired_dyadic_filter_descent/_proof
title: "Dyadic filters giving strict descent on paired integer orbits \u2014 proof"
desc: "Exact argument, hypotheses, computational reduction and remaining scope."
tags: []
sources: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:43:13Z
---

# Dyadic filters giving strict descent on paired integer orbits — proof

Write p=243, q=128, R=p-q=115 and r=p/q. The coordinate x=36v-5
identifies epsilon=0 with the literal depth pair 32 and epsilon=1 with
23, one even step following each odd run. Their parity words are 1110110
and 1101110, with deposits 251 and 287. Thus

    128x'=243x+251+36epsilon
    if and only if 128v'=243v-9+epsilon.

An integer endpoint of either identity forces the indicated parity word:
the source residue modulo 128 is unique because 243 is odd. Hence every
positive integral chain in the statement gives actual shortcut dynamics.

Let G=sum c_i X^i have dyadic rational coefficients, sum c_i=1, and set
w_t=sum c_i v_(t+i), delta_t=sum c_i epsilon_(t+i). Exact summation gives

    q w_(t+1)=p w_t-9+delta_t.

Take a fixed a>=0 clearing the powers of two in all coefficients. Then
2^a w_t is an integer for every t. Iterating the recurrence k times with
7k>=a gives q^k w_(t+k)=p^k w_t+D, with D an integer. The left side is
integral, so p^k w_t is integral. Since w_t is dyadic and p is odd, w_t
is an ordinary integer. This uses the entire binary output and enough
future integral inputs, not a finite rounded approximation.

For any binary tape define its bounded real shadow

    b_t=sum_(j>=0) (9-epsilon_(t+j)) q^j/p^(j+1).

It satisfies 8/115<=b_t<=9/115 and the same affine recurrence. Therefore

    v_t=C r^t+b_t,  C=v_0-b_0>0.

The finite combination G(S)b is bounded and satisfies the delta recurrence.
It equals the corresponding shadow b'_t: their difference multiplies by
r>1 each step and is bounded, so it is zero. With rho=G(r), this proves

    w_t=C rho r^t+b'_t,  8/115<=b'_t<=9/115.

For 0<rho<1, the integer w_t is positive and tends to infinity. Moreover

    w_0-v_0=-(1-rho)C+(b'_0-b_0)<1/115<1.

The integral difference is at most zero. Equality would force the two
integer chains to coincide: at any integer v the recurrence admits at most
one of the digits 0,1 modulo 128. Their leading real coefficients would
then be equal, contradicting C rho<C. Thus w_0<v_0 strictly. The x output
36w_t-5 is positive, divergent and smaller at its source.

The output parity words have all odd-run depths at most three. For any
bounded-depth infinite orbit, 3d_t-2t tends to minus infinity. It attains
a future maximum after every time, and each such maximum is a pd time.
Thus the output is H2, without a density or bounded-gap assumption on an
arbitrary H2 input.

The ordinary integer hypothesis is used twice: it forces the dyadic
filtered values to be integers, and then turns the real inequality into
strict descent. A formal tape need not have any positive integer realizer.
The conclusion is conditional on the complete binary output language;
it supplies neither coverage of H2 nor closure for repeated filtering.

## An explicit contracting domain

The polynomial

    F=-1-X^2+X^4+X^5+X^6+X^7-X^8

has F(1)=1 and

    F(243/128)=804341908383071/72057594037927936 in (0,1).

Its accepted binary graph has a strongly connected subgraph on states
42,74,82,84,85,86,90,106,149,165,169,170,171,173,181,213, interpreted as
eight-bit prefixes. An edge appends a bit and is accepted when F on the
resulting nine-bit word is binary. At state 42, the appended input words
A=0101010 and B=1101010100101010 return to 42 and have outputs
A'=1000011 and B'=0111110010000011. Arbitrary concatenations of AB and
BA are legal, giving positive entropy at least log(2)/23 and nonperiodic
formal input tapes. The binary output is nonperiodic when the input is:
an eventually periodic output and the nonzero final coefficient of F
give a finite deterministic recurrence with periodic forcing for the input.
No infinite positive integer realization is inferred.

The graph does not remain in the domain under a second F. The path
42,84,169,82,165,74,149,42,84,169 has first output 100001110, on which F
equals 2. The shared evidence realizes the extended path at a positive
integer, checks the first filtered literal orbit, and shows that the
second formal endpoint differs from the actual seven-step endpoint.

For a bounded integral correction h, repaired binary digits eta would give

    q h_(t+1)=p h_t+eta_t-delta_t.

Since -3<=delta_t<=4, the bounded solution has |h_t|<=4/115<1 and is
zero. The same holds for corrections o(r^t), by subtracting that bounded
solution. A repair must change the leading real component or the profile.

The evidence also checks positive finite lifts of four increasingly long
nonperiodic-selector prefixes. Their sources vary; they are finite tests of
the operation. Its quinary multiplier F(3125/128) is negative, and the
same time-seven formula fails to commute on the signed cycle 5,7,10.
These controls identify specific failed transfers. The real-shadow part
alone is not a ternary orbit-exclusion argument.
