---
name: theory/models_computation/source_elimination/L5512_word_constant_compiler/_proof
desc: "An exact finite grammar compiles all affine pure-exponent companions at a fixed terminal clock."
tags: []
sources: []
created: 2026-10-27T22:50:25Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L5512_word_constant_compiler/_proof

[[theory/models_computation/source_elimination/L5512_word_constant_compiler/_index|..]]

***

Author-recorded mathematics only. Write T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even positive x. If y is the odd part of x, define rho(x)=(y+1)(2/3)^v3(y+1). The original n and its rank R remain fixed. H(R) denotes the induction hypothesis that every smaller canonical rank terminates. A positive companion of rank below R pays n under H(R) when their literal orbits meet. H(R) is not an unconditional convergence assertion.

## A complete finite-clock exponent compiler

This gives a more precise next state than a larger exponent palette.
Let A>=3 and Y=3^A, and let a native source word of length t from Y-10 have o
odd letters. Its endpoint is

    (3^o*Y+c)/2^t,

where the integer numerator starts at c_0=-10 and at letter i is
unchanged by E or changed to 3c_i+2^i by O.

Define the set P_t(c) of possible odd counts of formal length-t words
which start at -1 and have final numerator c. It has the exact recursion

    P_0(-1)={0}, P_0(c)=empty for c!=-1,
    P_t(c)=P_(t-1)(c)
           union {p+1: p in P_(t-1)((c-2^(t-1))/3)},

where the second set is omitted unless its argument is integral. A
stored predecessor word supplies a constructive witness.

For every p in P_t(c), put d=o-p. The companion

    b_d=2*3^(A+d-1)-1

is positive and integral if A+d>=1, has rank 2^(A+d), and after its
first O is 3^d*Y-1. The word witnessing p has exactly the same affine
endpoint as the source. It is automatically native on the actual Y:
for any finite shortcut word, integrality of its final affine numerator
modulo 2^t is equivalent to its full native parity cylinder. This is
proved inductively by first recovering the first parity modulo two and
then dividing by two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Here equality to the native source endpoint
provides exactly that integrality. Positivity follows from the positive
start and native T. The original eligibility test remains

    2^(A+d)<R,

and is not replaced by a local endpoint rank. In L5511's terminal family the easier
sufficient condition A+d<B applies. When t<B-A and A>t, every
possible p passes both exponent bounds, since -t<=d<=t.

Conversely, an affine cylinder merger from Y-10 to a post-first-O
pure-exponent companion has equal head lengths, by unique factorization
of its slopes. Its p must belong to P_t(c), and d=o-p. Thus the
recursion is complete for this stated compiler class at each clock.
It does not exclude isolated integer coincidences with unequal head
clocks, other companion cores, or later arrivals outside the tested clocks.

There are sound finite bounds. Every formal iterate of -1 stays at least
-1, so c<-2^t makes P_t(c) empty for every p and every exponent.
For t>=2 the maximum c is 3^(t-1)-2^t: maximize the affine iterate by
taking E first, either letter second, and then O. Also c is never zero
modulo three. These are pruning rules for the exact grammar, not value
pruning for a canonical-rank inverse search.

For the following examples,
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the exact positive original progression indexed by j]],
its fixed A and its unchanged rank R. These examples test the compiler;
they are not premises for its general recursion theorem.
The first test gives two sharply different outcomes. On L5511's j=0, the source
formal offset first becomes at least -1 at t=35, with
c=-28501252859. Nevertheless P_t(c) is empty at every t from 35
through 46, by exhaustive memoized grammar reconstruction. Before 35
the lower bound already excludes every exponent. Even crossing zero
at t=38, with c=51935194895, does not supply a companion. A sign or
interval test is therefore insufficient. No assertion is made after 46.

On L5511's j=18 the first admissible offset occurs at t=17. The grammar is empty
through t=21 and produces a word at t=22:

    EEEOEOEOOEEEOEOEEOOOEE,

with p=9 and d=4. It gives another eligible companion at the same proved
source meeting. The d=3 word in L5511 is a different witness in the
same grammar. All exclusions and the positive witness were obtained
without a computation cap firing in these retained tests.

The next mathematical input is exact: prove that the one actual source's
constant stream reaches this grammar with an eligible p, or derive native
return rules carrying (t,o,c,A,R) to a proved compiler while preserving
the original labels and clocks. No such coverage theorem is proved.
The finite compiler is a successful first test of that stronger selector,
not a reason to raise a tail-depth cap. It is forward word-constant matching at a changed meeting. No universal
coverage follows from the finite-clock completeness assertion.


## Scope and controls

Native legality, positive original labels and the original rank test are mandatory. A formal word alone licenses no absorption. On L5511's actual original family the literal initial OO guard fails for both control maps, whose four complete positive cycles are retained by the evidence. A grammar witness in another map would have different affine constants and still owe its own rank and terminal-flux checks.
