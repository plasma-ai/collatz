---
name: theory/models_computation/source_elimination/L10491_constant_shift_shadow_obstruction/_proof
title: "No fixed-word merger from a positive constant shift of the original head \u2014 proof"
desc: "A reflected three-adic shadow and exact cocycle bound exclude every positive constant shift from a fixed finite-word merger with the same leading term."
tags: []
sources: []
created: 2026-10-28T14:30:00Z
updated: 2026-10-28T14:30:00Z
---

# No fixed-word merger from a positive constant shift of the original head — proof

***

Consider nearby smaller original heads in the positive integral progression of L5511. The family has

    n(N)=a*2^N+D,
    a=2^36/3^23,
    D=17*2^30/3^23-5=-452462283127/3^23.

The native parameter progression makes n(N) a positive odd integer.
For a fixed positive integer delta, n_delta(N)=n(N)-2*delta is an
odd smaller head whenever positive. Its even head index R-2*delta
normalizes to a canonical rank at most R-2*delta<R. Thus an actual
merger would be a valid payment. The attempted construction was a
fixed finite-word identity, uniform in large N, between these heads.

Here is an exact obstruction to that attempted construction:

**No fixed delta>0 admits two fixed finite native words giving a
formal merger between n(N) and n_delta(N). In particular no bounded
word-length pair works uniformly for arbitrarily large N in the
given progression.**

This is a statement about fixed words and equal leading coefficients.
It does not exclude a merger for one actual N after N-dependent words,
a shift depending on N, or a donor with a different leading coefficient.

Proof. A finite native word sends a*2^N+D to

    (3^o*a/2^t)*2^N + T_word(D).

For sufficiently large N its parity decisions are those of its
rational shadow D, whose denominator is odd. Equality of two formal
maps with the same initial a forces t=s and o=p by unique
factorization of 2 and 3. The shadow trajectories must then meet
at the same clock with the same odd count. Equality for infinitely
many N also forces this formal coefficient equality.

Set a0=-D=452462283127/3^23 and reflect the negative shadow. The
positive rational map is

    U(b)=b/2 for even numerator,
    U(b)=(3*b-1)/2 for odd numerator.

The exact shadow word of a0 is

    OOE OOE OOE OOE OOE OOE OOE OOE OOE OOE EOOO

(binary `1101101101101101101101101101100111`). It reaches 5 in
34 letters, with 23 odd and 11 even letters. Define I=3*o-2*t=o-2*e.
Thus I=1. The native cycle 5->7->10->5 has I=0 per period. Any
same-clock, same-odd-count shadow merger must put a0+2*delta in
this 5 basin with total cocycle I=1. Conversely equal I at 5 permits
alignment by whole 5-cycle periods, so this is the exact shadow
condition, not just a chosen search criterion.

First bound all such shifts. If an ordinary integer B reaches 5
under U, every state is at least 5. Every even state is at least
10: 6 and 8 enter the 1 basin. For V=B-1 the odd and even steps obey

    V'=(3/2)*V                       on odd B;
    V'=(V-1)/2 >= (4/9)*V            on even B>=10.

Therefore a tail from B to 5 of cocycle I_tail satisfies

    4 >= (3/2)^I_tail * (B-1).

In particular I_tail<=0. This is conditional on reaching 5; it does
not classify all positive integer U orbits.

The initial rational a0+2*delta has exact denominator 3^23.
Until it is an integer, every odd step removes exactly one factor
3 and an even step removes none. The first integer B therefore
occurs after exactly 23 odd letters. If the prefix has e even
letters, the required tail cocycle is 2*e-22. Hence e<=11 and

    B-1 <= 4*(3/2)^(22-2*e).

The inverse odd map is Oinv(b)=1+(2/3)*(b-1), and the inverse even
map is Einv(b)=2*b. For any b,
Einv(Oinv(b))-Oinv(Einv(b))=1/3>0. Both are increasing, so among
all inverse prefixes with 23 odd and e even inverses the maximum
initial value is obtained by doing all odd inverses first. It follows
that

    a0+2*delta
      <= 2^e*(1+(2/3)^23*(B-1))
      <= 2^e+(8/3)*(8/9)^e.

For 0<=e<=11 the maximum is the e=11 value, equivalently
2048+2^36/3^23. Thus

    delta <= floor((2048+2^36/3^23-a0)/2)=1021.

This reduces infinitely many shifts to a finite exact certificate.
For delta=0,...,1021, follow the rational prefix only until its
23rd odd step, its 12th even step, or a value at most 1. The latter
region is forward invariant and cannot reach 5. At an integer entrance
test the displayed necessary potential bound. The outcomes are

| Outcome | Number of shifts |
| --- | ---: |
| More than 11 even letters before an eligible entrance | 912 |
| Integer-5-basin potential bound fails | 46 |
| Reaches a rational value at most 1 | 63 |
| Eligible | 1: delta=0 only |

No tested prefix exceeds 34 letters. The only eligible entrance is
the original a0 itself, with B=5, o=23, e=11. There is no unknown
integer convergence premise in this exhaustion. A second program
reconstructs all 1022 decisions with integer numerators and explicit
3-exponents, independently of Fraction arithmetic, and agrees with
the full certificate. This proves the scoped obstruction.

## Controls and verification

Negation identifies the relevant negative +1 shadow with the positive
3x-1 map, including its actual cycle5->7->10->5. The proof uses that
cycle and its cocycle; it does not purport to rule it out. The 5x+1
map has different multiplier and carry, so the same potential and
cutoff are not transplanted. All four stipulated integer control cycles
are retained by the shared calibration evidence.

The nearby group recomputes the cutoff, every first entrance and all
1022 decisions using rational arithmetic, then reconstructs the full
certificate using only integer numerators and explicit denominator
exponents. Both run in this invocation; no cached success flag is used.
The conditional integer-basin estimate and sorting argument above are
essential to the infinite conclusion. Standing remains author-recorded.
