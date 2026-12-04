---
name: theory/models_computation/minimum_heads/L12183_bounded_merge_mixed_scale_obstruction/_proof
desc: "Derived finite scale graphs and eventual de-merging under exact deep-run hypotheses."
tags: []
sources: []
created: 2026-10-29T22:33:34Z
updated: 2026-10-29T22:33:34Z
---

# theory/models_computation/minimum_heads/L12183_bounded_merge_mixed_scale_obstruction/_proof

***

## Finite scale states

For a 0-starting stretch R put delta(R)=D(R)/3^O(R), and E(R) its zero
count. Then

    1 <= delta(R) <= 2^E(R)-1.                          (H1)

The first zero contributes one; the i-th zero contributes
2^(i-1)(2/3)^(preceding odd count), at most 2^(i-1).

Write a pure-scaling state as alpha=u3^e/2^a with fixed reduced
prime-to-six core u=p/q, and phi=e-a. Comparing linear and constant coefficients for input 1^d R, output
1^(d-a) S and the endpoint scales gives
a'=|S|-|R|, e'=e+O(S)-O(R)-a and D(S)=u3^e' D(R).
Dividing the last identity by the output odd multiplier, and writing
phi'=e'-a', gives

    delta(S) = u3^phi delta(R),
    phi' = phi + E(R)-E(S),
    a' = |S|-|R|,       e'=phi'+a'.                    (H2)

The canonical S starts and ends with zero. It is the native rational
3x-1 itinerary of 1+kappa up to its first arrival at 1, where
kappa=u3^phi delta(R). Directly substituting the affine word formula
proves this decoder. Trailing ones in an output may be absorbed into
the following odd run: removing h of them changes (e',a') to
(e'-h,a'-h), leaves phi' unchanged, and leaves the concatenated output
word and initial donor unchanged. Thus they add no accepted input words.

For a finite input alphabet with delta in [d_min,d_max] and zero count
at most E_max, every infinite chain has

    phi >= L = min{z integer : u3^z d_max >= 1}.

Also (H1) and the next state's lower bound imply

    E(S) <= phi+E_max-L,
    1+u3^phi d_min <= 2^(phi+E_max-L).                  (H3)

Choose U>=L so that u3^U d_min>=1 and the second inequality is strictly
reversed. It remains reversed at every larger integer: after division
by 2^phi, the left side is 2^-phi+u d_min(3/2)^phi, nondecreasing
once u3^phi d_min>=1. Hence every state of an infinite chain lies in
the FINITE interval [L,U). These are derived bounds, not a search box.

For each state/input, decode until reaching 1, falling below 1, repeating
a value, or exceeding the zero budget phi+E(R)-L. This is an exact
decision. A positive rational native minus orbit other than the fixed
point 1 cannot remain all odd indefinitely: an odd run has length
v2(x-1), finite for x!=1. Thus a never-terminating decode must eventually
exceed its finite zero budget or repeat. A point below 1 cannot later
reach 1. There is no output-length cap and no imposed bound on temporary
scale expansion in this graph construction.

## Shared-divisor pairs

Consider the alphabets

    A7 = {010, 0110110},       deposits {7,217},
    A5 = {01110110,01011110},  deposits {515,695}.

Their deposit gcds are 7 and 5. For a fixed parse using both symbols,
the invariant prime-to-six denominator is q=1 or respectively 7,5.
At an ordinary completion minimum, the odd predecessor excludes
n=2 modulo3, so 3 does not divide n+1 and initial admission forces e_0>=0.

Both alphabets have d_max<3. More generally, when the initial stretch
has delta<3, initial contraction and its wall give

    1 <= u3^(e_0-a_0) delta
      < (2/3)^a_0 delta,

so a_0<=2. Since e_0>=0, p<4q. If q=1, p prime to six forces p=1;
contraction forces e_0<a_0, so kappa<=delta/3<1, impossible.
The remaining complete core lists are

    q=7: p in {1,5,11,13,17,19,23,25},
    q=5: p in {1,7,11,13,17,19}.

The exact finite graphs from (H3) have only the following recurrent
components for these nontrivial denominators:

| Alphabet | Core p/q | phi | Recurrent input | Canonical output |
| --- | --- | --- | --- | --- |
| A7 | 1/7 | 2 | 010 | 00 |
| A7 | 17/7 | -1 | 010 | 0110 |
| A5 | 19/5 | -1 | 01110110 | 010111110 |

Every other component is transient or has no edge. None has both input
labels. Consequently no such fixed-parse infinite contracting chain at
the minimum can use both symbols infinitely often. More sharply, among
contracting entries of A7 the only continuing paths are the 1/7 collapse
on 010 forever; the first 0110110 kills them. For A5 every contracting
entry dies within two stretches (the sole one-step survivor uses
01011110 at phi=2 and moves to phi=1).

The full state lists and 154 state/input records are retained in
`wiki/research/minimum_source_descent/ordinary_heads/evidence/assets/mixed_graphs.json`.
The evidence regenerates them from the derived bounds and verifies their
complete recurrent-component classification. It also checks the ordinary
6/7 collapse and the 29/32 nonjoining class as positive controls. Direct
enumeration of all 8,192 core words through length 14 checks the decoder
and the graph overlaps in that range. The all-length reduction is (H3),
not an extrapolation of the word enumeration.

## Bounded whole-block merges

There is a stronger, scoped obstruction. Suppose the input is
prod_i 1^d_i R_i over either alphabet, both symbols occur infinitely,
every d_i>=8, and d_i tends to infinity. Permit any partition into
groups of at most K whole blocks, for any fixed finite K. There is no
infinite contracting pure-scaling chain admitted at the original minimum
on such a partition. Shifted parses, unbounded group sizes, shallow
exceptional initial gaps and later unpaid anchors are outside this statement.

First, every grouped stretch has delta<3. Concatenation gives

    delta(R 1^m V) = delta(R) + 2^E(R) (2/3)^(O(R)+m) delta(V).

For each of the four base words, the right side with m=8 and delta(V)=3
is strictly less than 3. The four exact bounds are

    17357/6561, 507347/177147,
    1191841/531441, 1585501/531441.

Reverse induction proves the assertion for every finite group, irrespective
of its number of blocks. Thus the initial a_0<=2 and p<4q bounds above
hold for every grouped entry too.

Here is the required de-merging argument, re-derived rather than imported
as a premise. For groups of at most K blocks, E(group)<=3K and delta lies
between the positive minimum base delta and 3. Equations (H1)--(H3) give
a finite interval of phi states, and a uniform bound on output zeros.
These bounds may depend on the fixed core and K.

At an internal gap m, compare the decoder's initial value to
1+u3^phi delta(R). Their positive difference is

    epsilon=u3^phi 2^E(R)(2/3)^(O(R)+m) delta(V),

whose 2-adic valuation is |R|+m and whose real size tends to zero.
Thus the native rational parity trajectories agree for |R|+m steps.
If the reference trajectory fails to reach 1, it either falls below 1
(the perturbed trajectory also does so for all sufficiently large m),
or accumulates more than the bounded number of allowable zeros. Neither
can be part of a full decode. If it reaches 1 along a word S, the exact
composition identity forces

    S 1^(m-(|S|-|R|)) followed by the next block decode,

with phi'=phi+E(R)-E(S). Because there are finitely many relevant states,
base words and at most K pieces, one threshold suffices for every group.
All d_i eventually exceed it. The tail therefore has a fixed-parse chain
at the same common boundaries. No original completion price is reset
or claimed equal to its price at that later boundary.

The denominator q must consequently divide every late base deposit.
Both symbols recur, so q=1 or the shared prime. The original grouped
entry still satisfies p<4q. The q=1 start is impossible; for q=7 or 5
the complete base-word graphs above have no recurrent component carrying
both labels. An infinite path in a finite graph eventually stays in a
recurrent component. This is the contradiction.

This blocks a specific proposed coverage repair: mixing the two shared
deposit pairs through bounded whole-block merges. It is a theorem about
the compiler, NOT about existence of a minimum with that input tape.

## Verification record and limitations

Author-recorded, with exact finite graph arithmetic. No independent
review or formal verification is claimed. The source state hypothesis
e_0>=0 is forced by ordinary admission at a global completion minimum:
an odd predecessor excludes n=2 modulo3, so 3 does not divide n+1.
The proof uses p<4q at that original entry and only recurrent labels in
the de-merged tail. It does not equate the later tail's completion price
with the original entry price.

[[research/minimum_source_descent/ordinary_heads/finite_tests|Fixed-depth grouped collapses]] give conditional positive controls outside the requirement that every canonical depth tends to infinity. Shifted parses, unbounded merges and larger native denominators under such changed hypotheses are not excluded. The native sign and multiplier controls use their own deposits and admission guards; the displayed positive cycles have completion zero for 3x-1 and infinite completion for 5x+1.
