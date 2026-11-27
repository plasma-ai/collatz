---
name: theory/g2_divergence/pole_excursions/L4613_guarded_convergent_completions/_proof
title: "Finite convergent completions with an original odd-prime guard \u2014 argument"
desc: "Guard-preserving ordinary completion and its finite terminal bank."
tags: []
sources: []
created: 2026-10-27T02:59:36Z
updated: 2026-10-27T02:59:36Z
---

# Finite convergent completions with an original odd-prime guard — argument

***

Let $T(x)=x/2$ on even ordinary integers and $T(x)=(3x+1)/2$
on odd ones. Write $P_n(t)=3^{O_n(t)}/2^t$,
$K_n(t)=(T^t(n)+1)/P_n(t)$, $d(x)=v_2(x+1)$, and
$D_n(t)=\max_{u\ge0}(3d(T^{t+u}(n))-2u)$. A bounded full-envelope
subsequence is the H2 condition. Negative rationals with odd denominator
are used only to specify finite binary cylinders; every claimed ordinary
history has fixed positive original sources.

## A finite convergent completion with the original 103 guard

Let W end in one, with length L, weight O>=1 and carry C, so
T_W(n)=(3^O n+C)/2^L. Then 3 does not divide C. Fix ANY desired original
residue h modulo 103. There are arbitrarily large positive n realizing W,
satisfying n=h mod103, and ending at a*2^J with 1<=a<=927, 3 not dividing a,
where a reaches one. In particular their complete futures can be controlled,
not merely their finite parity prefixes.

Here is a constructive proof. Define

    r = (3^O h+C) 2^(-L) mod103,
    b = C 2^(-L) mod9.

Choose the unique representative 1<=a<=927 with a=r mod103 and a=b mod9.
It is prime to three. Every one of the 618 such representatives reaches one;
`guarded_departure.py` in the shared evidence checks all of their literal positive
trajectories, and finds D(a)<=27 for the whole bank.

The order of 2 modulo 3^O is M=2*3^(O-1). This follows from order two
modulo three and v3(4^(3^j)-1)=j+1, the latter by induction with the binomial
formula. The order of 2 modulo 103 is 51: 2^51=1, while 2^17 and 2^3 are
not one modulo 103. Let j3 solve

    2^j3 = C (a 2^L)^(-1) mod 3^O.

For O>=2 the construction of a gives j3=0 mod6. Since gcd(M,51)=3 in that
case, the congruences J=j3 mod M and J=0 mod51 are compatible. For O=1
their moduli are coprime. They have arbitrarily large solutions J. Put

    n = (a 2^(L+J)-C)/3^O.

This is an integer, is positive for large J, realizes W literally, and has
residue h modulo 103. Its endpoint is a*2^J, followed by J even steps to a.
Choose J>=14. The endpoint's full depth envelope is then
max(0,D(a)-2J)=0. Hence all full depth envelopes BEFORE that endpoint are
given exactly by the finite word W with zero terminal envelope. This also
leaves arbitrarily large original sources for any additional real positivity
or strict source-cost inequality. No arbitrary-source or infinite-realizer
claim follows: W and n change with the requested horizon.
This lemma guarantees convergence of the input n only. Convergence of a
companion m is separately checked for the reported finite fixtures; it is
not part of the all-parameter construction.

The evidence additionally executes this exponent construction on all 127 words
of length at most seven ending in one, for h=0,6,102: 381 ordinary examples.
The general claim rests on the argument, not on that finite sample.

The literal-word assertion follows because the displayed formula for n gives
n=-C*3^(-O) modulo 2^L, the unique residue for W. Its integrality is an
ordinary integer statement, not merely a rational endpoint identity.

The terminal bank is recomputed by exact positive trajectories in the
shared evidence. Its finite check supplies only this stated finite bank.
The primitive-root and compatible-exponent argument supplies the unbounded
parameter; the finite sample is not extrapolated into that theorem.

The construction is not a cousin exclusion. It uses the specific ternary
carry and binary order arithmetic, plus the finite positive terminal bank.
Analogous finite completions would not exclude the cycles of 3x-1. It
supplies no guard to a fixed hypothetical divergent source.
