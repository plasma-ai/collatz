---
name: theory/models_computation/source_elimination/L5492_scaled_pair_automaton/_proof
desc: "Four exact parity transitions, coefficient matching, and the precise scope of the stopping-time parity obstruction."
tags: []
sources: []
created: 2026-10-27T07:00:00Z
updated: 2026-10-27T07:00:00Z
---

# theory/models_computation/source_elimination/L5492_scaled_pair_automaton/_proof

***

This proves the [scaled-pair statement](_index.md) at author standing.
Write T(x)=x/2 for even integers and T(x)=(3x+1)/2 for odd integers.
The same formulas define T on rationals with odd denominator, reading
parity modulo two.

Let S=3^a P+b with S,P positive integers and a an integer. Then
b belongs to Z[1/3], and the parity of S is the parity of P plus
the parity of b, modulo two. Substitution into T(S) and T(P) gives
the complete table:

| Companion letter | Parity of b | Source letter | New a | New b |
| --- | --- | --- | --- | --- |
| E | even | E | a | b/2 |
| E | odd | O | a+1 | (3b+1)/2 |
| O | odd | E | a-1 | (b-3^(a-1))/2 |
| O | even | O | a | (3b+1-3^a)/2 |

Every new offset still has odd denominator. Thus a companion run of
e even letters sends b to T^e(b), and adds the number of odd letters
of this offset orbit to a. For c=2b+3^a, a companion odd step makes
the new c equal to b when b is odd, and to 3b+1 when b is even.

Starting from (a,b)=(1,2), one has
a=1+o_S-o_P after any common number of steps. A cylinder identity
is precisely the state (0,0). Its nontrivial incoming states are
(1,1) with companion O and (-1,-1/3) with companion E; (0,0)
also has its two self-transitions. These are statements about affine
identities, not about equality at a single integer input.

For example q=5 gives S=3q-1=14 and P=q-1=4. Their first equal-time
meeting is at time eleven, with both values two. The symbolic state
is (1,-4), so equality there is 2=3*2-4, not a cylinder identity.

## Coefficients and phase

On any fixed pair of finite parity words, the slopes in the variable
P of T^i(3P+2) and T^j(P) are 3^(o_S+1)/2^i and 3^o_P/2^j.
An affine identity on a nonempty binary cylinder equates these slopes.
Unique prime factorization gives i=j and o_P=o_S+1. Equality of
the constants is the remaining state condition b=0. If the slopes
differ, their equality selects at most one P; it is not a cylinder
identity. This conclusion also holds after refining by any finite
ternary congruence, since an inhabited progression has infinitely
many positive lifts.

If x,y both reach one, let sigma(x),sigma(y) be their first hitting
times. An equal-time meeting before either has entered {1,2} forces
the two first hitting times to agree. If one has already entered the
cycle when they meet, both have then entered it, and their phases
give sigma(x)=sigma(y) modulo two. Conversely equal parity makes
the orbits equal at every sufficiently late common time.

Hence opposite parity excludes equal-time meetings and therefore
cylinder identities for the scaled pair. It does not exclude a
meeting at different times. The positive carry-43 input has

    n=920022333136044027,
    p=1063460026624866143,
    T^344(n)=T^322(p)=20.

At the scaled-pair interface, source clock46 and companion clock5,
the first hitting times are304 and323. Their different parity is
fully consistent with the displayed unequal-time meeting. That
meeting follows the original's first rank decrease at clock58 and
does not add early coverage.

## Controls

The table is algebra for the native plus-three map. With odd multiplier
d and additive constant c, the corresponding odd rows contain c
and d instead of one and three. The stopping-phase statement becomes
phase congruence modulo the length of the actual terminal cycle.
Nothing here deletes a nonterminal cycle or proves convergence for
3x-1 or 5x+1. The finite control checks retain every vertex of the
four stated nonterminal cycles.
