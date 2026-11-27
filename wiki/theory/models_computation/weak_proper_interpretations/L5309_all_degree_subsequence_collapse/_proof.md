---
name: theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse/_proof
desc: "The four carry differences identify the top tensor, and a finite rewrite squeeze removes it in every degree."
tags: []
sources: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:20:00Z
---

# theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse/_proof

***

We write P(w) for P(LwR), omitting the fixed delimiters. The alphabet
is A={f,t,0,1,2}, and e_a denotes its coordinate basis. All contexts below
are finite words, so each is a canonical numeral starting at its actual
leading 1. The proof is by downward induction on the degree D. Degree zero
is constant. Fix D>=1.

## The coefficient of a carry difference

For an ordered block word U(k)=a_1^(u_1 k)...a_r^(u_r k), where u_i are
positive integers, the leading tensor for subsequences is the homogeneous
part of

    S(U)=exp(u_1 e_(a_1)) tensor ... tensor exp(u_r e_(a_r)),
    exp(v)=sum_(j>=0) v^(tensor j)/j!.

Only degrees through D are needed, so this is a finite polynomial identity.
Indeed, choosing j letters from a block of length u_i k contributes
binomial(u_i k,j), whose leading term is (u_i k)^j/j!.
Let c_D be the linear functional whose value on the basis tensor of p is
c_p for |p|=D.

For an A-rule l->r in any fixed pair of block contexts U(k),W(k), the
difference P(U(k)lW(k))-P(U(k)rW(k)) is a polynomial of degree at most D-1.
Its k^(D-1) coefficient is

    <[S(U) tensor delta tensor S(W)]_D, c_D>,
    delta=lin(l)-lin(r).

Terms using no local rule letter cancel. Terms using two or more local
letters have at most D-2 context letters. Lower-degree patterns also have
at most D-2 context letters when they use a local letter. This proves the
formula, including D=1 with the empty context tensor.

The four count-changing carries have differences

    f1->0t: e_f+e_1-e_0-e_t;
    t0->1t: e_0-e_1;
    t1->2f: e_t+e_1-e_2-e_f;
    f2->1f: e_2-e_1.

Their sum is zero. Weakness makes each of their leading coefficients
nonnegative for the same U,W, so each is zero.

Vary the positive integer block lengths u_i and the corresponding suffix
lengths independently. A polynomial vanishing on every tuple of positive
integers is identically zero. For prescribed ordered words X,Y of combined
length D-1, use one block for each of their letters and take the coefficient
of the product of all block lengths. It is exactly

    <X tensor delta tensor Y, c_D>=0.

Thus any occurrence of 0,1,2 in a top-degree pattern has the same
coefficient; after these equalities, the first carry also identifies f,t.
The coefficient c_p depends only on the ordered binary/ternary type of p.
Write it as g(s), s in {b,q}^D. Arbitrarily many ordered blocks are allowed;
no fixed bound on the number of context blocks is asserted.

## The binary coefficient vanishes

On every binary word w of length N, its degree-D contribution is

    g(b^D) binomial(N,D).

The remaining terms are uniformly O((1+N)^(D-1)): every j-letter pattern
has at most binomial(N,j) occurrences, and there are finitely many
coefficients. The bound is independent of the bits of w.

Repeated fR->R gives P(f^N)>=P(empty), hence g(b^D)>=0. On the other hand,
the actual finite rewrite chain

    t^N ->* 2^N ->* b(2*3^N-1)

has binary endpoint length N log_2(3)+O(1). To produce the first chain,
move the last remaining t through the terminal block of 2s by t2->2t and
then apply tR->2R. Normalize the resulting ternary word by the A/B rules.
Weakness, divided by N^D, implies

    g(b^D) (1-(log_2 3)^D)/D! >= 0.

Since log_2 3>1, g(b^D)<=0. Therefore g(b^D)=0, and every binary word of
length O(k) has value O(k^(D-1)), uniformly over its bits.

## Squeezing all type profiles

Choose an arbitrary ordered profile of t and 2 blocks whose lengths are
positive integer multiples of k. Let Bk and Qk be its total numbers of t
and 2 letters. The exact paths are

    t^((B+Q)k) ->* t^(Bk)2^(Qk) ->* profile
       ->* 2^(Qk)t^(Bk) ->* b(2*3^(Qk)-1)t^(Bk).

The first step is the same terminal conversion. Moving 2s left across t
by t2->2t reaches every arrangement between the two sorted words: move
the leftmost required 2 to its prescribed position, then the next one,
and continue. All 2s can subsequently move to the front. Normalize that
front block by A/B, leaving the binary suffix untouched. Both endpoints
are binary and have length O(k), even when B=0 or Q=0.

Their values are O(k^(D-1)); weakness puts P(profile) between them. Hence
the k^D coefficient for every such profile is zero. Taking D ordered type
blocks and varying their positive integer lengths, the coefficient using
each block length once isolates any desired g(s). Thus every g(s)=0.

Consequently all degree-D coefficients vanish. The remaining polynomial
satisfies the same weak inequalities, so induction proves c_p=0 for all
nonempty p.

## Controls and integrality

The finite chain above starts at the positive integer 2^(N+1)-1 and ends
at 2*3^N-1 after N actual shortcut steps. It is never an infinite orbit
inferred from a growing family. The proof uses this particular rule table
and its two normalization boundaries. A balanced carry table in another
base does not alone establish the same squeeze. No divergence statement
for 5x+1 or exclusion of bounded 3x-1 cycles is used.
