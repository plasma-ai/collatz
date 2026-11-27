---
name: theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_proof
desc: "Proof of L8230, with exact native guards and its stated scope."
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_proof

***

Write O and E for actual odd and even shortcut steps. Since
n=-1 mod 2^j, its first j steps are odd and

    y+1=(3/2)^j(n+1).

Transport an arbitrary native incoming path backwards using
z+1=alpha*n+beta. Initially alpha=beta=(3/2)^j. Odd and even inverses
act respectively by

    (alpha,beta) -> (2alpha/3,2beta/3),
    (alpha,beta) -> (2alpha,2beta-1).

After l steps, of which k are odd inverses,
alpha=3^(j-k)2^(l-j), and alpha>=beta is invariant.

Before any permitted odd inverse k<j+e. Therefore alpha*n is divisible
by 3 in the ring of rationals with denominator prime to 3. The native
guard is 3|(z+1), so beta is divisible by 3 in that ring as well.
Consequently beta never acquires a denominator divisible by 3. Its
remaining denominator after l steps divides 2^max(j-l,0).

For l<=j, induction gives beta>=(3/2)^(j-l). The odd inverse has the
required factor 2/3, while 2beta-1>=(2/3)beta whenever beta>=1.
At l=j, beta is a positive integer. Thereafter an odd inverse takes
a positive multiple of 3 to an integer at least 2, and an even inverse
takes beta to 2beta-1>=1. Before and after l=j we thus have
alpha>=beta>=1. At the final state,

    h=alpha*n+beta-1 >= n.

This proves the incoming-word assertion, including j=0 and any amount
of even work.

For the catalogue consequence, fix J,R. Chinese remaindering gives
infinitely many positive n with n=-1 mod 2^J and 3^R|n. At any
forward clock j<=J apply the result with e=R; every incoming word with
at most R odd steps is within its allowed j+R budget. A finite set of
fixed word pairs has finite bounds J,R and therefore misses that
progression.

The positive integer n is fixed throughout each application. No infinite
ordinary orbit is inferred by choosing a different CRT representative at
each depth. In the product of the two adic spaces the compatible formal
obstruction is (-1 at 2,0 at 3), not the diagonal -1. In particular,
the valid clause n=6a+5, h=4a+3 merges h with n at clocks 1 and 0
and already covers the diagonal -1 as a congruence parameter. Substituting
a negative parameter into an inequality proved for positive n is invalid.

The argument concerns literal bounded-word catalogues. It does not
flatten a recursively parameterized co-orbit lemma into such a catalogue.
