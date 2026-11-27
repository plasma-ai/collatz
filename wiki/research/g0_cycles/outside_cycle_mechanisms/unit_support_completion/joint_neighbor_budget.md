---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/joint_neighbor_budget
desc: |
  Conditional joint-sign neighbor budgets, complete control cosets, and the remaining positive-cycle supplier.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:20:35Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/joint_neighbor_budget

***

The target remains the exclusion of nontrivial positive ordinary unit-3
cycles. The counting branch has an explicit conditional consumer in source
rank and prime-signature classes. Both signs of auxiliary unit gaps can be
counted under the same bound. The missing implication is still a lower
bound forced by the actual positive integer cycle. All results here are
author-recorded, tier 0; uses of L7856 and L7858 remain conditional.

## The argument and its exact open links

1. A least odd period has distinct positive integer states prime to three,
   $3n_i+1=2^{a_i}n_{i+1}$. The trivial period gives one; L7871 excludes
   source ratio rank at most two for a nontrivial source.
2. Fix the prime support before generation. Put $\rho_i=(3n_i+1)/(3n_i)$,
   $R_h=\prod\rho_i^{h_i}=P/Q$ in lowest terms, $\beta=\sum h_i$,
   and $E=\sum a_i h_i$. L7857 gives exact support-preserving acceptance
   at $|P-Q|=1$. With $\beta=1,E>0$, this is an actual ordinary signed
   row $3u\pm1=2^E v$. Negative-gap outputs are auxiliary neighbors,
   not positive Collatz successors.
3. Let $r$ be source ratio rank and $b$ the number of rational
   proportionality classes of nonzero prime-valuation rows. Conditional
   on L7856, [[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/_index|L7876]]
   bounds all eligible integer products, jointly for both signs, by
   $C(r,b)=\sum_{d=0}^{\min(r-1,b-2)}\binom{b-2}{d}2^{r-d-1}$.
   This counts ratios, not coefficient representations. L7870 gives
   $r\le k$, $b\le k+q+2$ and $q<(k^2/2)\log_5(24/5)$, where
   $q$ counts primes shared by distinct source states.
4. If the states are pairwise coprime, the sharper conditional consumer
   in [[theory/g0_cycles/unit_support/L7877_coprime_cyclic_neighbor_budget/_index|L7877]]
   is $F_k/2$, or $F_k/4$ when both $k$ and $A=\sum a_i$ are even,
   where $F_k=\sum_{d\mid k}\mu(d)d(3^{k/d}-1)$.
5. **[GAP 1-I: unknown.]** In the pairwise-coprime case, force more
   distinct accepted rows than that consumer allows, or two distinct
   neighbors with the same canonical label. No occupancy lower bound
   follows from counting possible labels.
6. **[GAP 1-II: unknown.]** In the shared-prime case, force excess over
   $C(r,b)$. Allowing both unit signs is a tested enlargement of the
   generated family; it is not a growth theorem.
7. Alternatively, **[GAP 2-II: unknown.]** select a proper accepted
   endpoint-gcd chord or simple loop on the source vertices. A proper
   chord closes with the original return arc. Pairwise-coprime states
   admit no proper chord, by
   [[theory/g0_cycles/unit_support/L7873_sign_definite_coprime_products/_index|L7873]].
8. **[GAP 3: unknown.]** Make the selected loop's positive compressed
   defects even integers. L7867 then gives a nonconstant positive
   integral normalization strictly below the source maximum. Choosing
   a nontrivial source of least maximum yields a contradiction without
   requiring the descendant to retain all original primes.
9. Either the counting contradiction or that descent excludes the
   nontrivial source. Neither supplier is established. Conditional on
   the consumer, the universal counting supplier is equivalent to the
   target, not a certified strictly weaker keystone.

The rank-based consumer uses scalar rank only for parity counts after
exact zero constraints. It does not assign scalar rank to the reduced
pair group. L7870's separate pair-rank statement remains valid, and
no general S-unit theorem at that pair rank is consumed.

## Narrow families and the repaired width question

[[theory/g0_cycles/unit_support/L7873_sign_definite_coprime_products/_index|L7873]]
classifies sign-definite products on pairwise-coprime sources: only rows
and a specified full-period exception can be accepted.
[[theory/g0_cycles/unit_support/L7874_equal_length_arc_pairs/_index|L7874]]
gives the exact equal-length arc-pair criterion. Those products have
weight zero and cannot themselves supply eligible rows. The path
hypotheses include the final successor in the coprimality condition.

A cyclic single-arc vector $h=b+d\mathbf1_{\rm arc}$ with
$bk+d\ell=1$ has only two jumps, irrespective of how many nonzero
coefficients it has. In fact

\[
 R_h=\frac{2^E}{m}\left(\frac{n_{\rm end}}{n_{\rm start}}\right)^d.
\]

On the literal negative unit-3 cycle through seventeen,
$h=(1,-1,-1,-1,1,1,1)$ has seven nonzero coefficients but only two
jumps, at states 25 and 41. It gives $5000/5043$, gap $-43$.
Thus wide coefficient support does not imply many endpoint factors.
Nor can the number of states silently replace the number of primes:
one state can have many prime divisors. The coprime cyclic consumer
bounds accepted single-arc products at a fixed admissible endpoint
pair by two, or one when both $k,A$ are even, even at arbitrary winding.

For comparison, if $S$ consists of $2,3$ and $W$ further primes,
L7856 conditionally bounds the neighbors with at most $w$ of those
further primes by

\[
 \sum_{i=0}^w\binom Wi\bigl(2\cdot3^{i+1}-2^{i+1}\bigr).
\]

This is just a union bound over prime subsets. The least $w$ where
it reaches the full-support consumer, at
$W=2,5,10,20,50,100,200,500,1000$, is
$2,3,5,9,21,41,80,198,394$. No asymptotic estimate or lower bound
on actually occupied labels is asserted. A contradiction can target
a smaller family-specific consumer; the full-support bound does not
by itself require every possible strategy to generate exponentially
many neighbors.

## Disconnected square selectors: width repaired, acceptance open

For odd $k$, put $h_i=1$ on $(k+1)/2$ rows and $h_i=-1$ elsewhere.
Disconnected choices can have almost $k$ jumps. All cyclic differences
are even, so after reduction

\[
 R_h=2^E V^2/(3U^2),\qquad \gcd(U,V)=1,
\]

with positive odd integers $U,V$. Positive acceptance requires
$3U^2+1=2^E V^2$, hence $E=2$ modulo the exact mod-eight test;
negative acceptance requires $E=1$. Here these are exact values of
$E$, since an odd square is one modulo eight and $E\ge3$ would
make the right side zero. Positive multiplier five admits no
positive-unit square form. No endpoint equation is forced by the
weight condition alone.

Every all-odd coefficient vector has $E\equiv A\pmod2$. Even $k$
admits no all-odd weight-one vector. For odd $k$ and odd $A$, positive
acceptance is impossible, although negative acceptance is not ruled
out by that parity test. The complete M17 integer coset has no
all-odd representation, so occupancy is not a sign-blind fact about
ordinary cycles.

The disconnected first tests cover 39 primitive positive rational
unit words of lengths 5 through 15 with even total exponent. Every
one of their 35212 eligible $E=2$ selectors has nonunit reduced gap;
jump sets reach size fourteen. These are rational words or nonunit
integer clearings, not positive ordinary integer cycles. Their offset
congruence already bars unit outputs, so the null result tests width
and arithmetic implementation, not target-domain occupancy.

The separate actual path from 19529 has 24 pairwise-coprime states.
All $\binom{23}{12}=1352078$ weight-one $\{-1,1\}$ products were
checked, retaining both path boundary factors; none has a unit gap of
either sign. Mixed generation on coprime positive paths nevertheless
exists: on $7\to11\to17\to13$, coefficients $(-1,1,1)$ give
$364/363$, the positive row $121\to91$.

Even blanket acceptance of all the binary selectors would not beat
the global coprime consumer. Their count is $\binom{k}{(k+1)/2}$.
All jump sets of that size have gap gcd one: a residue class modulo
a proper divisor of odd $k$ has at most $k/3$ members. Their own
contribution to the consumer already exceeds that selector count.
A productive repair therefore needs a smaller applicable consumer,
more coefficient classes, or an additional consequence of acceptance.

## Other tested repairs and their exact failures

For a fixed word the unique rational states are
$n_i(c)=c C_i/(2^A-3^k)$. The opposite unit signs cannot both have
positive states on that word. Allowing negative states just negates
the states and preserves every ratio. The word $(1,1,1,4)$ gives
$\pm(65,121,205,331)/47$ and identical ratios for the corresponding
signs. This rules out the proposed matched-positive-word comparison,
not all comparisons of different positive words.

Joint prime avoidance does not separate exponent drift. Modulo
$385=5\cdot7\cdot11$, keep residues with
$\gcd(r(3r+1),385)=1$ and exponents one through eight. There are
135 vertices; residue 384 has an exponent-one self-loop and residue
one an exponent-two self-loop in the same strongly connected component:

    384 --6--> 12 --4--> 267 --5--> 1
    1 --6--> 361 --1--> 157 --7--> 124 --2--> 382 --3--> 384.

Repeating the two loops gives closed-walk means dense between one
and two, on both sides of $\log_2 3$. The positive rational word
$(6,4,5,2,6,1,7,2,3)$ realizes the residues from
$15429345377/68719457053$ and avoids all three primes. It is not
an ordinary integer source. A global integral obstruction remains
unproved.

Sharing an endpoint prime is insufficient for an accepted chord.
The positive path $35\to53\to5$ has endpoint gcd five, but
$(3\cdot35+5)/5=22$ is not a power of two. In the finite forward
census through odd starts at most 100000 prime to three and distances
two through twelve, 33928 pairs share a prime. Only three are accepted:
$25\to5$ and $65\to13$ at distance six, both giving quotient row
$5\to1$ with exponent four, and $1445\to17$ at distance eleven,
giving $85\to1$ with exponent eight. M17 has shared primes and no
proper chord. None proves a selection law on the target domain.

Acceptance does not imply integral normalization. The raw loop
$(143,215,323,485,91)$, exponents $(1,1,1,4,1)$ and gcd offsets
$(1,1,1,1,13)$ normalizes to $(323,491,743,1121,211)/13$.
[[theory/g0_cycles/unit_support/L7881_proper_loop_height_counterexample/_index|L7881 gives a primitive simple all-proper loop]]
which passes every run-height test and still has denominator 13.
Changing the balanced row family can cancel that factor while leaving
denominator 499. GAP 3 requires exact conductor cancellation, not just
the necessary positive-height inequalities.

## Larger signed closures and the next possible move

[[theory/g0_cycles/unit_support/L7878_signed_product_control_classification/_index|L7878]]
retains complete conditional cosets for eleven sources and unconditional
sign and height witnesses. M17 generates two positive rows from its
negative source; positive P7 generates negative rows. The joint
consumer charges both signs together. For M17 the joint count is
thirteen against $C(7,9)=1093$; P7's full six-row count is nine
against $C(6,7)=243$. The other controls likewise survive.
Joint-sign triple closure matches the complete coset on those
enumerated fixtures, but the P2375 five-factor witness refutes its
universality. Adaptive coefficient complexity remains a real obligation.

An accepted positive input can be smaller than every source input:
the twelve-row path from 12317 gives $527\to791$ below its minimum
695. Its next row introduces prime 1187. A smaller input alone is
therefore not supported continuation or a descending cycle.

[[theory/g0_cycles/unit_support/L7879_period_inverse_integrality/_index|L7879]]
gives the tested backward-period repair its exact limitation. At a
fixed phase $n$, the $j$th inverse period sends an integer seed $t$ to
$n+2^{Aj}(t-n)/3^{kj}$. For $t\ne n$, at most
$\lfloor v_3(t-n)/k\rfloor$ such repetitions can be integral.
[[theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/_index|L7880 gives every intermediate inverse state]]
under the full-period congruence, proving positivity and odd integrality
for unit offsets. Support remains a separate requirement. The positive
seed 121 at the trivial period first lifts to $161=7\cdot23$, leaking
23, then to $643/3$. Fixed repetition cannot provide an unbounded supplier.

The tested adaptive repair remains open: select an accepted nonfixed
seed $t$ and phase $n$ with $t\equiv n\pmod{3^k}$, make every
intermediate inverse row supported, and force sufficiently many distinct
supported predecessors. True inverse moves preserve the seed's eventual
forward orbit and cannot create a different cycle from the original
basin. The conditional complete unit-row graphs have no nonfixed accepted
seed congruent to a source phase on the cyclic controls. The residue,
support and repeatability obligations are unknown on the target domain.

The main live counting attempt is higher-arity generation using full
cyclic incidence, with both gap signs allowed and the explicit joint
consumer. It needs actual unit gaps, not more parity patterns or
coefficient candidates. The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/support_graph_repairs|support-graph and normalization analysis]]
retains the larger finite tests, all-length minimum-anchor exclusion on
the fixed positive row lists, and the source-incidence mean law.
Full-support selection can leave the source ratio group; same-mean word
changes can remain inside it. Neither scope presently has a uniform
positive-source supplier, and the target remains open.

## Evidence and standing

The shared [entry point](../../../../theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/evidence/_index.md)
recomputes every finite domain retained above, all literal source rows,
and every displayed counterexample. Universal statements are the written
arguments. No conditional premise has gained independent standing from
these computations. The older [signature and accepted-loop analysis](signature_budget.md)
and [failure analysis](generation_limits.md) retain the other exact
obstructions and the descent alternative.
