---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/resolution_bounds
desc: |
  Author-recorded derivation of necessary congruence resolution for two
  finite certificate grammars, a sharp compatibility relaxation, and
  exact endpoint, continuation and Haar counterexamples.
tags: []
sources: []
created: 2026-09-13T04:54:26Z
updated: 2026-10-07T21:22:21Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/resolution_bounds

***

This editable argument supports the
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/_index|finite route choice and its 152-object question]].
The algebra below is author-recorded. The graph bounds are checked on the
332 retained starts; an attained tail partition is not an input to these
baseline diagnostics.

## Domain and certificate grammars

Use the odd-to-odd map `y_0=x`,
`y_j=(3y_(j-1)+1)/2^a_j`, where `a_j=v_2(3y_(j-1)+1)>=1`.
Depth counts odd steps. Set

    K = 205632218873398596256,
    A = 325919355854421968365,
    T' = (3^K-2^K)/(2^A-3^K),
    f = floor(T') = 11235001691093021257301,
    T220 = floor(T' 2^220),  Q = 2^100.

Let P be exactly the safe PINCH complement in the odd slice
`f<x<=f+2^50`, as defined by
[[theory/g0_cycles/L369_corner_slice_2e58/_proof|L369 section 4's integer keep inequality]].
It contains 332 starts. This is a candidate superset for cycle minima, not
an assertion that any retained start can be a cycle minimum.

Each orbit object has nonempty support
`C={x: l<x<=u, x=a mod 2^m}` contained in P. Interval endpoints are
integers; supports may refine congruences. A partition must be disjoint
and cover P. Its occupancy is exactly
`floor((u-a)/2^m)-floor((l-a)/2^m)`.

The **word grammar** fixes one complete valuation word through a legal
depth n and certifies every member by DIP or by BUDGET there. The **tail
grammar** fixes only `p=(a_1,...,a_(n-1))` and `a_n>=e`, for an integer
`e>=1`; it tests one of the same inequalities using the minimum terminal
letter e. A support must force p and the tail assertion. Sufficient bit
conditions are respectively `m>=c_n+1` and `m>=c_(n-1)+e`, with the
appropriate residue. Further refinement is allowed. Both grammars require
`1<=n<=3000`, `n<K` for DIP and `n<=K-172` for BUDGET.

The tail grammar can express a delivered word object by keeping its
support and choosing e equal to its last letter. This inclusion does not
prove a strict improvement or an optimal construction. Bounds that aggregate
different later continuations are outside this tail grammar.

## Algebra and endpoint direction

For an exact earlier prefix set

    c_0 = R_0 = W_0 = 0,
    c_j = c_(j-1)+a_j,
    R_j = 3R_(j-1)+2^c_(j-1),
    W_j = 3W_(j-1)+2^c_j-2^j.

The affine identity is `2^c_j y_j=3^j x+R_j`. W is the budget sum,
not the affine offset. At depth n the tests are

    DIP:     (2^c_n-3^n)x > R_n,
    BUDGET:  Q_w T220 > D_n (x 2^220-T220),
    Q_w = Q W_n + (2^(c_n-n)-1)(Q-1)2^(n+1),
    D_n = 3^(n+1)Q.

For a tail put `c=c_(n-1)`. Its affine offset
`R_n=3R_(n-1)+2^c` does not depend on its last letter, and expansion gives

    Q_(p,e) = 3Q W_(n-1) + (3Q-2)(2^(c+e)-2^n).

Both left sides increase strictly with e for positive x. DIP, when its
coefficient is positive, is weakest at the smallest actual support member;
otherwise it cannot hold at any positive member. BUDGET is weakest at the
largest member. In particular its exact integer cutoff is

    X_cut(p,e) = ceil((Q_(p,e)+D_n)T220/(D_n 2^220))-1.

Clipping at this cutoff gives a sound piece of a tail; it need not cover
the original support. These implications consume the proper-depth
soundness in L369 section 5 and its numerical lower bound T220. They use
no Haar premise or conditional crossing certificate.

## Necessary resolution at the first firing

If x and y share an exact length-n word, subtracting their affine
identities shows that `3^n(x-y)/2^c_n` is an even integer: both terminal
values are odd. Thus `x-y` is divisible by `2^(c_n+1)`. For a full clipped
residue support with at least two members, consecutive members differ by
`2^m`, so `m>=c_n+1` is necessary as well as sufficient.

If x and y share p and have `a_n>=e`, both satisfy
`3^n x+R_n=0 mod 2^(c+e)`. Since 3 is odd, their difference is divisible
by `2^(c+e)`. The corresponding necessary support bound is `m>=c+e`.
Singleton supports require no two-member argument.

For each x in P, let n_*(x) be the first legal pointwise DIP or BUDGET
firing along its actual orbit. Write c_j(x) for its actual prefix sums.
At that depth let e_*(x) be the least integer e>=1 for which either
minimum-letter inequality fires at x, using its actual earlier prefix.
The first firing guarantees `e_*(x)<=a_(n_*)(x)`. Define

    b_word(x) = c_(n_*)(x)+1,
    b_tail(x) = c_(n_*-1)(x)+e_*(x).

A sound object containing x cannot stop before n_*(x): terminal
monotonicity would make the actual pointwise test fire earlier. A tail
stopping at n_* must use `e>=e_*`. One stopping later has necessary
exponent at least `c_(n_*)+1>b_tail(x)`. For words, later prefix sums
also cannot reduce b_word. Consequently, in the respective grammar, any
two members x,y of one object must satisfy

    x = y mod 2^max(b(x),b(y)).

This argument allows certificates later than a member's first firing.
It does not assume the producer stopped every member at its earliest depth.
The evidence computes e_* with exact strict inequalities and compares
their threshold form against each directly evaluated odd step.

## A sharper bound than graph components

Join distinct starts exactly when the displayed necessary congruence
holds. Every certificate's members form a clique. Isolated vertices force
singleton objects, and `b(x)>=50` suffices for isolation because two
integers in `(f,f+2^50]` differ by less than 2^50. Components give a lower
bound on the number of objects, but need not be cliques.

The graph relaxation can be solved by a short argument. In any remaining
induced graph choose a vertex v with maximal b(v). Every neighbor agrees
with v modulo `2^b(v)` and has threshold at most b(v). Any two neighbors
therefore satisfy each other's necessary congruence. Hence the closed
neighborhood of v is a clique. Remove it, retain v, and repeat. The
retained vertices are mutually nonadjacent, while the removed sets form
a clique partition of the same size. Each clique can contain at most one
retained vertex, so this number is both the maximum independent-set size
and the minimum clique-partition size of the compatibility graph.

For the 332 starts these sizes are **153 for words and 96 for tails**.
The evidence checks both finite witnesses: every removed neighborhood is
a clique and every pair of retained vertices is incompatible. It also
counts 107 and 59 isolated vertices respectively. These finite graph
partitions are not orbit-certificate partitions: common certificate depth,
extremal inequalities, interval support and complete coverage still have
to be supplied. In particular, 96 is a lower bound on actual tail objects,
not a construction attaining it.

## A terminal-tail merge that fails

Take `p=(1 repeated 41 times, then 2)` and depth n=43. The two retained
starts

    x_low  = 11235002389877749710847,
    x_high = 11235002776905842687999

first fire BUDGET with terminal letters 2 and 3 respectively. For the
minimum letter e=2,

    Q_(p,2) = 3*2^42*(7Q-4),
    X_cut(p,2) = 11235002744793183888093.

The low start lies below this cutoff, the high start above it, and DIP
also fails at this minimum exponent. Both starts have the same earlier
word, yet its least-terminal-letter certificate does not cover both.
More strongly, their b_tail values are 45 and 46, while
`x_high-x_low=11*2^45`. They cannot share any single object in the defined
tail grammar, even at another depth. This obstructs the naive merge of
their earlier-word group; clipping leaves a nonempty remainder.

## Finite continuation can escape a formal worst case

Consider the complete clipped support

    x = 105553116266495 mod 2^47,
    11235001824896216512005 < x <= f+2^50.

It has seven members, all in P, starting at 11235001884102400933887
and then increasing by 2^47. All share `a_1=...=a_44=1`, `a_45>=3`.
Their first BUDGET depths in increasing order are
`45,45,48,45,46,45,47`; every actual continuation satisfies BUDGET at
depth 48. Nevertheless the formal word `(1^44,3,1,1,1)` is absent from
this finite support. Its BUDGET bound at the largest start fails, as does
the depth-45 minimum-letter bound there.

Thus the worst formal continuation does not furnish an attained finite
worst case without a realization premise. This rules out that proposed
argument for canonical optimality or for the uselessness of finite
lookahead. It is not a uniform prefix proof at depth 48: checking seven
different actual continuations is extra information, outside the tail
grammar used for the lower bound.

There is a second reason not to assert exact uselessness of deeper formal
BUDGET evaluation. Write its normalized bound as

    B_n = W_n/3^(n+1) + Z_n(1-Q^-1),
    Z_n = (2^(c_n-n)-1)2^(n+1)/3^(n+1).

After t formal letters equal to one, at legal depth n+t, the excess stays
constant and the recurrence gives exactly

    B_(n+t) = W_n/3^(n+1) + Z_n(1-(2/3)^t Q^-1),
    B_(n+t)-B_n = Z_n Q^-1 (1-(2/3)^t).

The minimum completion bound therefore increases when the prefix has
positive excess. Replacing the finite guard by one would erase this
difference, but that is a different numerical certificate. The evidence
checks a positive-excess example. This small increase is not asserted to
exclude an additional integer: that would require an exact cutoff test.
It supplies no optimality or scale result.

The primitive DIP endpoint control is `{1,9}`, residue 1 modulo 8 in
`(0,9]`, with common word `(2)`. Their terminal values are 1 and 7.
The larger member dips and the smaller does not, so checking only the
largest member is insufficient for DIP. This control is separate from
the corner candidate domain.

## Haar mass does not give finite emptiness

For an integer interval `(l,u]` of length N, the occupancy of one residue
class modulo M differs from N/M by less than one. For J disjoint residue
cylinders, summing gives absolute discrepancy less than J. A bound useful
for emptiness needs to control this endpoint contribution, not merely
the Haar mass.

For example, take phases 100 through 103 and the union of their four
distinct residue classes modulo 2^16. Its Haar mass is `1/16384`;
the mass prediction for four phases is `1/4096<1`. Nevertheless every
one of the four phases is in the union. Increasing the modulus makes the
mass arbitrarily small while preserving these four finite members.
The construction works for any finite interval. It refutes an inference
from Haar mass alone, not a property of the actual L620 alpha event.

Likewise Haar measure zero does not imply an empty exceptional set.
The universal Scope gloss once closing L620's proof, which read zero
survival mass as eventual killing of every phase, is not consumed here.
The whole-statement examination of 2026-09-12 reports it refuted as
stated, it is not in the repaired four-part statement, and the proof's
Scope was rewritten on 2026-09-17 to say that neither Haar statement is
about every phase. The finite-band roadmap needs
exact occupied tails and a certified complement. No complexity law or
larger corner exclusion follows from the model bounds in this note.

## Band geometry and the cost of imposed residue roots

For height `2^h` and band r, with L369's certified band edges
`b_r=floor(T'(1+(2/3)^r))`, define

    l_r = max(f,b_(r+1)),   u_r = min(f+2^h,b_r),
    N_(r,h) = floor((u_r+1)/2^(r+1))-floor((l_r+1)/2^(r+1))

when `l_r<u_r`, and zero otherwise. The shared certified edges give the
counts in the assessment without walking any new start. With
`x=2^(r+1)v-1`, the occupied v values form a consecutive integer interval
of length N. Thus a phase residue modulus at least N forces singleton
occupancy. It says nothing about the modulus needed for a firing bound.

At h = 60 the two dominant clipped phase intervals are

    r = 22: 1339435909216161 <= v <= 1339454008650496,
    r = 23:  669698064688225 <= v <=  669717954608080.

Their populations are 18099434336 and 19889919856. The first is clipped
by the slice top; the second is a full band. These intervals are domains
for a future cost question, not new exclusion claims.

Suppose a finite disjoint certificate family in one such phase interval
has supports C of the form `v=a mod 2^m` clipped to an interval, with
occupancies N_C. Imposing roots `v=b mod 2^s` splits each support into
exactly

    k_C = min(N_C, 2^max(0,s-m))

nonempty pieces. Indeed its consecutive members cycle through the
`2^(s-m)` possible roots when s>m, and otherwise occupy one root. Every
piece inherits the same uniform certificate, because restricting a
support preserves the appropriate endpoint inequality. The refined
family therefore has exactly `sum_C k_C` objects. Its rootwise sum
counts this imposed refinement, not necessarily an optimal unrestricted
certificate family. Any comparison of optimal costs also assumes both
families exist with the required depth and coverage; existence is a
separate obligation.

A concrete obstruction already appears in a retained h = 50 BUDGET
object with common word `(1^41,4)`:

    a = 4398046511103,   m = 46,
    11235002142678805241926 < x <= 11235002816992928099925.

Writing `x=a+2^46 j` gives the nine consecutive indices
`159658984<=j<=159658992`. One certificate covers this whole support.
Forcing `j=b mod 8` creates eight occupied roots, with counts
`2,1,1,1,1,1,1,1`. A family required to stay in these roots needs at least
eight objects, and restriction of the original certificate attains eight.
This is a counting consequence of an existing support, not a produced
replacement partition. It disproves cost preservation under forced
subtree roots even in this finite corner grammar.

Accordingly, a sampled subtree cannot by itself certify whole-band cost.
One needs control of all unexamined roots and of the refinement penalty,
or an explicit family with exact finite coverage and residual occupancy.
The graph bounds at h = 50 and the partial depth-two band-20 event give
neither obligation for bands 22 and 23.
