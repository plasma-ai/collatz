---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/cofactor_selection
title: "Geometric cofactor selection"
desc: "Exact cofactor splitting, periodic embedding ranks and a height-failing primitive collision isolate the unpaid unit selector."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Geometric cofactor selection

***

These are author-recorded arithmetic identities, exact counterexamples to
specified intermediate inferences, and an unresolved selection problem.
They use the notation and full signed certificate A5 of
[signed insertions](signed_insertions.md), including the source-scaled count
law A8 and signed retained-run lemma A1. The integral source quotient from
[[theory/models_computation/L9627_integral_source_quotient/_index|L9627]] retains
all source phases but supplies no target by itself. The
[local evidence](evidence/_index.md) replays the words, ranks and costs.

## The two factors and their multiplicities

Put r=n+t for the count law A8, and define

    H_r = (Q^r-A^r)/(Q-A)
        = sum_(j=0)^(r-1) Q^(r-1-j)*A^j.

The full target divisor is D_r=D*H_r. Since gcd(A,D)=1,

    gcd(D,H_r)=gcd(D,r).                              (P1)

Indeed H_r is r*A^(r-1) modulo D. The completely safe divisibility split is

    D_r | N  iff  D | N and H_r | (N/D).             (P2)

Checking D|N and H_r|N separately suffices only when gcd(D,r)=1. This caveat
also applies when r is selected from the source. No coprime-factor shortcut
is used in the full certificate.

At an ordinary source, the signed identity A5 can also be written

    N=D_r*x_0-d*S_W.

Consequently D|N is equivalent to D|d*S_W. The source premise D|d*S_w
does not already give this condition for W. Thus there are two open payments,
not just H_r, unless a separate word identity pays the old factor too.

The integral source quotient in L9627 supplies that identity for w. Repeating
it supplies it for w^r, which retains the same cycle and maximum. Extending
the old quotient relation to an arbitrarily edited word in the larger ring
would assume exactly the new integrality being sought. This is the exact
failure point of the attempted automatic source-quotient lift, not a refutation
of all source-dependent quotient constructions.

Two first tests isolate the missing payment without a larger r search:

For the ordinary terminal source w=10, d=1, inserting J at cuts 0,1,2 gives
respectively W=0110,1010,1001. All have D_r=7. Their A5 numerators are
-3,0,-4 and starts are 10/7,1,11/7. The integral output is the unchanged
terminal cycle repeated. This disproves automatic cofactor payment from
source integrality and the count law alone. It does not refute the
nonterminal unit supplier, because E=0 for this control.

For the complete offset-13 source in the mixed-insertion construction, move its first J from cut
1 to cut 0 and leave the other three insertions fixed. Then

      W=0111010110110101, D_r=6487=13*499,
      N=-606177,       N mod 13=0, N mod 499=108,
      start=261698/499,
      minimum=130849/499, maximum=457022/499 < 986.

Every rational phase is positive and strictly below the old maximum. The
source remains ordinary, the insertion counts are unchanged, and the old
factor is paid. The output is not integral. The rational height interval
cannot pay the new cofactor. The other six one-step neighboring placements
are also retained in the exact data; three of the seven pass the strict
rational height cap, and none pays 499.

These are scoped counterexamples to proposed intermediate inferences. Neither
is an ordinary nonterminal unit counterexample.

### What the successful repeated targets actually transfer

If v has the same signature (p,k) as w and the selected output is W=v^r,
then direct composition gives

    S_W=H_r*S_v,
    N=H_r*d*(S_w-S_v).

After cancellation of H_r, the full native integrality condition is precisely

    D | d*S_v.                                      (P3)

Thus an exact embedding of w^n into v^r pays the geometric factor, but it
does not find a new zero of the original full-D numerator. At unit offset,
given D|S_w, the remaining condition is still D|S_v. This connects the live
placement route directly to the exact zero fiber without replacing it by an
all-residue bound.

Both successful same-density calibrations in the mixed-insertion construction are of this form. At
offset 13 their base divisor is 13; at offset 235 it is 5. In both cases
D divides d, so every positive word of that base signature has native integral
closure. The complete divisibility checks in the mixed-insertion construction are correct, but these
fixtures do not test transmission of a nontrivial old factor. Their unit
versions still have denominators 13 and 5. This is why a successful native
placement cannot be promoted to a unit arithmetic selector.

The distinction does not invalidate the signed-height repair: the offset-13
global-cap construction still succeeds where its pointwise version fails.
It specifies what that first test bought and what it did not buy.

### Periodic word embedding is a separate, decidable constraint

For fixed cyclic source word w and proposed target word v, form the torus of
states (i,j), with i modulo |w| and j modulo |v|. There are two kinds of edge:

    (i,j) -> (i+1,j+1)  if w_i=v_j,                  [retain]
    (i,j) -> (i,j+2)    if v_(j+1)=1.                [insert J or K]

A closed walk with both kinds of edge is exactly a mixed-pair embedding of
some w^n into a rotation of v^s, with at least one insertion. This follows by
reading each edge; closure gives integral windings. Conversely every such
embedding supplies the walk. An SCC containing both edge kinds is sufficient:
join the two edges by paths inside it. An augmented BFS records that a retained
edge was actually used, so an insertion-only loop is not accepted by itself.

This graph has only |w|*|v| states and contains no arithmetic labels. It is
not a substitute for the ordinary source or for constructing v. Its first
tests reconstruct the two successful native target words from the mixed-insertion construction.
For w=v=11010101 it also produces a trivial self-embedding: insert
11,01,01,01 at cut 0. The output is w^2, N=0, and the maximum is unchanged.
For w=v=11100 there is no mixed closed walk, for any number of windings.
This has a short certificate, not just an SCC report. For i indexing rows
and j indexing columns, use the following nonnegative rank:

    4 1 0 0 2
    1 4 0 0 5
    5 1 4 0 2
    1 5 0 4 6
    1 3 0 2 4

It never increases on any of the thirteen retained edges and decreases by
at least one on each of the fifteen insertion edges. A closed walk therefore
cannot contain an insertion. Every inequality is checked in the exact script.
The same finite test gives no self-embedding for 1111000 or 111110000. These
are word statements, not cycle exclusions. They refute the tentative shortcut
that positive excess alone makes every same-density pair automatically
embeddable. The terminal self-embedding is accepted and remains terminal.

Post-mortem: a supplied target can pass both the word embedding and P3, but
selecting that target is the unpaid implication. The transducer does not turn
the source quotient into a target supplier. Its usefulness is to test a
specific placement proposal without enumerating larger output periods.

## Repair: pay the cofactor before choosing the height

### A complete two-block arithmetic criterion

Take two words U,V of common signature (p,k), with numerators S_U,S_V, and
form W=UV. Then

    S_W=A*S_U+Q*S_V,
    D_W=(Q-A)*(Q+A).

For H=Q+A, gcd(A,H)=1, and therefore

    H | S_W  iff  S_U=S_V mod H.                    (P4)

For native offset d coprime to H, P4 is also necessary for native closure.
This suggested a repair: select distinct complete half-words whose numerators
collide modulo H, thereby paying the cofactor explicitly rather than guessing
placements. The old D factor and all phases still need separate payment.

The first tests at (p,k)=(5,3) and (8,5) checked their 10 and 56 half-words.
Their numerators are all distinct modulo 59 and 499, respectively. Hence
this balanced two-block repair at those exact types can pay H only with
U=V. At p=5 this is a test of P4; it is not an assertion that odd-length
insertion counts satisfy the count law A8 with t=1.

It would be wrong to infer a general injectivity or forced-power theorem.
The explicit next counterexample is

    p=10, k=6, Q=1024, A=729, D=295, H=1753,
    U=1111101000, S_U=697,
    V=0111100011, S_V=2450,
    S_V-S_U=1753=H.

At literal native offset d=295, W=UV has full divisor 517135 and numerator
3016913=1753*1721. Its ordinary primitive 20-cycle is

    1721,2729,4241,6509,9911,15014,7507,11408,5704,2852,
    1426,713,1217,1973,3107,4808,2404,1202,601,1049.

Every phase and parity was replayed, and all twenty labels are distinct.
Thus explicit cofactor payment can give a genuinely longer least period;
the method is not confined to powers of shorter target words. At unit offset
its start is 1721/295, not an ordinary integer. Dividing the phases by 295
does not transfer the native construction.

### The exact failure is height, including all possible source cuts

This candidate fails descent. The native source V at d=295 has phases

    2450,1225,1985,3125,4835,7400,3700,1850,925,1535,

and maximum 7400, while the target maximum is 15014. Changing to another
source of the same signature at this offset cannot repair the failure.
For every (p,k) word, moving ones to later positions increases its numerator,
so

    S <= S_max=2^(p-k)*(3^k-2^k).                    (P5)

Each rotated word satisfies the same bound. At d=D every native phase is
its rotated numerator. Here P5 gives maximum at most 10640 for EVERY source
of signature (10,6), still below 15014. This exact bound replaces a larger
source panel. The failure persists under common positive odd scaling of d
and all phases. No ordinary smaller output or accepted splice is claimed.

The rejected output's actual canonical prefix is retained too. At its minimum
601 it has U=1111111010000111100, length 19. The native total exponent is
101844, and the ordinary unit total exponent is 332684. Their endpoint
exponents are respectively 101825 and 332665. Both complete prefix maxima
occur at prefix 7. The unit maximum is exactly

    (2187*2^332684-1209883392)/68024448.

These enormous costs are not paid by the native cycle height. In this test
the strict cycle-height requirement already fails, before any affordability
claim could be made.

There is also a general unit obstruction to using this repair with one
whole source word as a contiguous half. If a lower ordinary output retains
that p-bit source segment, A1 gives 2^p | (x-y) and 0<|x-y|<M. Under the
qualified unit size input M<Q=2^p this is impossible. Thus contiguous full-word cofactor collisions cannot supply the unit descent even when P4 is
solved. A usable collision would have to distribute the retained source
letters and enforce their correlated signed caps, as the signed identity A5 already requires.

Post-mortem: the cofactor-first repair is arithmetically nonempty and need
not produce a repeated least period. Its tested primitive candidate fails
every same-type source height, and retaining a whole source block has the
general unit obstruction just proved. The surviving distributed signed J/K
construction lies outside that contiguous-retention hypothesis; no theorem
here supplies its joint full-divisor and height selection.
