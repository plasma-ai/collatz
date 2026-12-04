---
name: research/models_computation/automatic_order_exploration/constructions
title: "Automatic Collatz orders: construction tests and structural limits"
desc: |
  Exact checks of finite-centre, bounded-offset, affine and discordance
  comparisons; local and endpoint-window obstructions. L9486 excludes a
  single irreflexive transitive synchronous relation containing all edges.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T04:00:22Z
---

# Automatic Collatz orders: construction tests and structural limits

[[research/models_computation/automatic_order_exploration/_index|..]]

[[research/models_computation/automatic_order_exploration/constructions/evidence/_index|evidence/]]: Canonical-domain automaton emptiness checks, guarded comb graphs, cousin reconstructions and structural witnesses.

***

No comparison here satisfies every obligation for a Collatz certificate.
Two structural obstructions and exact counterexamples delimit the tested
constructions. These two obstructions do not exclude all synchronous
automatic relations.
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486 (tier 0, author-recorded) does exclude every synchronous binary regular relation in numeric alignment that is irreflexive, transitive and contains every edge]],
so no comparison of this class is a certificate. All new arguments and
computations are author-recorded.

## Complete conditional sketch and the construction it needs

The target is that every positive integer reaches one under the shortcut
map \(T(n)=n/2\) for even \(n\), \(T(n)=(3n+1)/2\) for odd \(n\),
halted at one. The
[[research/models_computation/automatic_order_exploration/_index|encoding and certificate reduction]]
uses canonical finite numerals, most significant digit first with common
left-zero padding, invariant under additional common zeros. Reversal and
domain restriction transfer this to canonical least-significant-first
words ending in one, with fresh right padding \(\_\) and minimal
common length. The fresh symbol is interpreted as zero only when evaluating
the represented number; it stays distinct in endpoint-window data.

The reverse transfer also preserves regularity. On most-significant-first
zero-padded input, a finite-state normalizer marks each track's zeros before
its first one as fresh padding and discards common initial padding columns.
This produces the reversal of its unique minimal canonical convolution.
Taking the inverse image of the reversed regular language gives the original
left-zero convention, invariant under extra common zero columns. Thus the
explicit canonical DFAs below define relations in that convention as well.

For a proposed synchronous relation \(R\), directed from source to target,
the obligations are:

1. O1: \(R(x,x)\) is false for every positive \(x\).
2. O2: \(R(x,y)\land R(y,z)\Rightarrow R(x,z)\).
3. O3: \(R(n,T(n))\) for every \(n>1\), including \(2\to1\).
4. O4: the reachable comb graph of
   [[theory/models_computation/L5451_deterministic_comb_criterion/_index|L5451]]
   is acyclic, counted only after O1 and O2 pass.

If all four hold, an integer trajectory avoiding one supplies an infinite
\(R\)-path. Repetition contradicts O1 and O2. Otherwise transitivity makes
the distinct values an infinite directed clique, contradicting L5451.
This proves the target conditionally on the certificate and on L5451 at its
retained author standing. Every value is one ordinary positive integer;
no sequence of changing finite realizers is substituted for a single orbit.

**The construction is excluded.** No single relation passes O1, O2 and
O3: that is the statement of L9486, for a synchronous binary regular
relation in numeric alignment with zero or end-marker padding, with no
well-foundedness assumed. So the conditional proof above has no
instance in this class. If the conjecture holds, strict reachability for
the halted map is well founded, transitive and contains its edges, so by
L9486 it is not a synchronous regular relation in numeric alignment.
[[theory/models_computation/L13430_orbit_pair_relation_cycles/_index|L13430 (tier 0, author-recorded) proves that every relation recognized by a finite synchronous automaton in numeric alignment that contains every halted orbit pair has a cycle through a positive integer not divisible by 3]],
whether or not it is transitive. What stays open, in the words of
L9486's card: an escape must change an explicit hypothesis, such as
synchrony or the requirement that the presented regular relation itself
be transitive, and by L13430 a synchronous escape that drops
transitivity must also omit some halted orbit pair. No terminating
certificate in either larger class is supplied.

**Checking link.** The evidence implements O1--O3 as exact finite
reachability problems, including canonical-domain and unequal-length guards.
The [evidence description](evidence/_index.md) gives their invariants and
the deterministic transition rules. L5451 supplies O4. Checking a presented
relation supplies no existence theorem and no synthesis state bound.

An ordinal rank decreasing along a well-founded relation always exists.
Also, if an ordinal-valued key \(\kappa\) never increases along an edge
and strictly decreases when the numerical value increases, lexicographic
descent in \((\kappa(n),n)\) orients every edge. Neither observation
makes that key or the resulting comparison automatic.

## Exact results for explicit comparisons

The following are minimized canonical partial DFAs. A pass in O1 or O2
means the exact counterexample language is empty; the usual lexicographic
order arguments also apply where stated below. Counts describe these
presentations, not an exhaustive automaton census.

| Relation | States | O1 | O2 | O3 counterexample | O4 |
| --- | ---: | --- | --- | --- | --- |
| Numerical \(>\) | 6 | Pass | Pass | \(3\to5\) | Acyclic |
| Numerical \(<\) | 6 | Pass | Pass | \(2\to1\) | Cyclic |
| \(R_v=(v_2(n+1),n)>_{\rm lex}\) | 14 | Pass | Pass | \(2\to1\); all odd edges pass | Acyclic |
| Bounded offset \(R_1\) | 20 | Pass | Pass | \(4\to2\), \(9\to14\) | Acyclic |
| Bounded offset \(R_2\) | 36 | Pass | Pass | \(8\to4\), \(9\to14\) | Acyclic |
| Two-centre \(R_C\) | 26 | Pass | Pass | \(4\to2\), \(5\to8\) | Acyclic |
| Discordance gluing \(R_M\) | 17 | Pass | Fails at \((6,4,3)\) | \(2\to1\), \(5\to8\) | Not counted |
| Affine block \(Q:8y=9x+10\), \(x>1\) | 19 | Pass | Fails at \((54,62,71)\) | \(2\to1\), \(3\to5\) | Not counted |
| \((|n|\bmod2,n)>_{\rm lex}\) | 18 | Pass | Pass | \(2\to1\), \(3\to5\) | Acyclic |

The orders \(R_1,R_2,R_C\) accept both \(2\to1\) and \(6\to3\).
They replace the failed valuation order rather than adjoining an edge while
retaining its reverse. Their reachable comb graphs have respectively
18 vertices and 17 edges, 33 and 36, and 24 and 23.

## Bounded offsets and the uncapped repair

For \(d\ge0\), define

\[
s=\min(v_2(n),d),\qquad
b_d(n)=\begin{cases}v_2(n/2^s+1)&n/2^s\text{ odd},\\
0&n/2^s\text{ even},\end{cases}
\qquad R_d(x,y)\iff(b_d(x),x)>_{\rm lex}(b_d(y),y).
\]

These are strict well-founded orders. Their initial one-runs start after
at most \(d\) low zeros. A finite comparator stores both bounded start
states, a count difference capped at \(\pm(d+1)\), and numerical order.
Before both runs start their count difference is at most \(d\); while
both runs continue it is constant; after one ends it moves monotonically.
Thus saturation cannot change the final comparison. This gives automaticity
for every fixed \(d\), not just the two tested presentations.

Every \(d\) fails O3. For \(j\ge1\), the even edge with source
\(n=2^{d+1}(2^j-1)\) changes the key from zero to \(j\).
For every \(d\ge1\), the odd edge \(9\to14\) independently
changes it from one to three. Increasing the offset cap repairs neither
family uniformly.

Removing the cap gives \(b_\infty(n)=v_2(\operatorname{oddpart}(n)+1)\).
Halving preserves this key, so even edges descend. But \(5\to8\)
has equal keys one and increases numerically, and \(9\to14\) raises
the key from one to three. Moreover its lexicographic comparison is not
synchronous automatic. On the regular convolution slice

\[
(0,1)^b(1,\_)^a,\qquad a,b\ge1,
\]

the integers are \(x=2^b(2^a-1)\), \(y=2^b-1\), with keys
\(a,b\). Since \(x>y\), the comparison accepts exactly when
\(a\ge b\). The language \(\{A^bB^a:a\ge b\ge1\}\) is
not regular: pumping the initial block of \(A^pB^p\) upward contradicts
the inequality. Intersection with this slice would be regular if the
whole comparison were automatic. The uncapped repair therefore fails both
the edge requirement and automaticity.

## Local obstruction and endpoint-window scope

[[theory/models_computation/L7600_expanding_periodic_local_order/_index|L7600]]
proves that a transitive all-edge relation must accept numerically increasing
pairs arbitrarily close to every expanding periodic 2-adic point. Those
points are dense. A key from finitely many agreement depths, a fixed residue,
and numerical tie-breaking is locally constant away from its finitely many
centres, so it cannot orient all edges. This excludes \(R_d\) and finite
sets of rational valuation centres without any state bound.

[[theory/models_computation/L7601_endpoint_window_order_obstruction/_index|L7601]]
excludes the structural class \(W_c^D\): comparisons determined by radius-
\(c\) windows at the first and last differing symbols and the state of
a fixed one-track DFA on the common prefix below the first window. Neither
the endpoint positions nor a middle-run state is part of the data. Its proof
constructs an infinite chain having the same data as one forced orbit pair.

The class does **not** contain \(R_d\) for any \(d\ge1\). For every
fixed \(c,D\), the proof gives two pairs with identical window data and
opposite \(R_d\) verdicts; at \(c=0\) they are \((6,65543)\) and
\((30,65543)\). The length-parity order in the table also escapes every
\(W_c^D\), using only one extra parity bit. Thus escaping this class does
not by itself require an arithmetic tail comparison. L7600, rather than
membership in \(W_c^D\), excludes the bounded-offset candidates.

## Two centres and affine tightening

The periodic points for parity words \(1\) and \(011\) are \(-1\)
and \(-10\). The latter follows \(-10\to-5\to-7\to-10\);
\(-5\) belongs to a rotation of the word. Define

\[
\kappa(n)=\max\{v_2(n+1),v_2(n+10)\},\qquad
R_C(x,y)\iff(\kappa(x),x)>_{\rm lex}(\kappa(y),y).
\]

The DFA compares agreement with the two infinite digit patterns
\(111\cdots\) and \(0110111\cdots\), then numerical order on a tie.
After a canonical word ends, the numerical digits continue as zero; agreement
can extend beyond its length, as \(v_2(6+10)=4\) illustrates.
The evidence also gives a finite-state constructor for any finite collection
of rational 2-adic centres with odd denominators.

This order passes O1, O2 and O4, and handles the two prescribed small even
edges, but it fails O3 at \(4\to2\) and \(5\to8\). In the exact
finite window \(2\le n\le65536\), it rejects 26623 edges; this count
is diagnostic, while the displayed counterexamples already refute inclusion.

A uniform forced-pair family is more instructive. For \(M\ge6\),

\[
x=2^M-5,\qquad y=T^3(x)=9\,2^{M-3}-5>x,
\qquad\kappa(x)=\kappa(y)=2.
\]

The first path is \(59\to89\to134\to67\). Transitivity and all-edge
inclusion force \(R(59,67)\), but \(R_C\) rejects it. L7600 explains
why adding any finite list of centres cannot remove the structural problem.

Intersecting \(R_C\) with an affine guard retains its missing comparisons.
Adding a missing orientation while preserving every comparison of this total
order gives a two-cycle with its reverse. A repair must change the ordering.
Tracking a regular family of infinitely many patterns would require a new
finite comparison rule and a transitivity argument; neither is supplied by
the instruction to track all expanding periodic words.

## An exact affine middle constraint

A letter-to-letter bounded-delay condition does not restrict synchronous
automata: synchronous reading already has zero delay. An arbitrary additional
middle-run DFA cannot simply be removed from the endpoint-window proof by
steering independently through its states. The arithmetic relation

\[
Q(x,y)\iff x,y>0,\ x>1,\ 8y=9x+10
\]

is a first test of that step. Its sources are exactly \(x\equiv6\pmod8\),
and \(y=T^3(x)\) along \(011\), with no intermediate source equal
to one. It has a synchronous finite carry automaton. But

\[
y+10=\frac98(x+10),\qquad v_2(y+10)=v_2(x+10)-3.
\]

For \(t\) compatible blocks, \(8^t\mid x+10\) is necessary. Every
finite \(t\) has positive realizers: for \(k\ge\max(t,2)\), take

\[
x_j=9^j8^{k-j}-10,\qquad0\le j\le k.
\]

There is no positive integer realizing all block lengths. Divisibility by
every \(8^t\) forces \(x=-10\), outside the domain. Finite branches
and their 2-adic endpoint do not give an infinite positive-integer chain.
The valuation identity directly proves well-foundedness of \(Q\).

Nevertheless \(Q\) omits most one-step edges and fails transitivity:
\(54\,Q\,62\,Q\,71\), but not \(54\,Q\,71\). Its comb result
is not used as an order certificate. This example defeats unconstrained
arithmetic steering, not an impossibility theorem that additionally assumes
transitivity and every Collatz edge. No general extension of L7601 to
arbitrary middle-run DFAs is proved.

**Missing input.** A relation assembled from tight affine blocks would need
to contain compositions across different parity words and admit one global
ordinal descent rule, while remaining automatic and transitive. A fixed
negative periodic centre gives a budget only for repetition of its own word.
No compatible finite comparison rule is constructed here.

## Discordance gluing and transitive closure

Let \(x>_2y\) mean that at the lowest differing numerical bit, the source
has one and the target zero. Numerical bits are extended by zeros. For odd
\(n=2^a u-1\), \(a=v_2(n+1)\), \(u\) odd,

\[
T(n)=3\,2^{a-1}u-1.
\]

The first differing bit is \(a-1\), oriented from one to zero. For even
\(n\), it is \(v_2(n)-1\), oriented from zero to one. Thus odd edges
descend in \(>_2\), while even edges have the opposite orientation;
numerical order reverses these roles. This identity gives no transitive
gluing rule.

For a concrete first test let \(h(x,y)\) be the number of differing
numerical bits, and define

\[
R_M(x,y)\iff
[h(x,y)\le2\text{ and }x>_2y]
\ \lor\ [h(x,y)\ge3\text{ and }x>y].
\]

The open interval between the first and last differences is diagonal exactly
when \(h\le2\). This automatic relation has the cycle

\[
6\ R_M\ 4\ R_M\ 3\ R_M\ 6.
\]

The first two edges witness failure of transitivity, since \(6\,R_M\,3\)
is false. Transitive closure forces reflexive pairs, already within the
three-element set; a large finite closure calculation cannot repair it.
It also misses \(2\to1\) and \(5\to8\). Any repair retaining this
cycle fails, and the discordance identity supplies no replacement rule.

## Cousin controls and reconstructed comparisons

Every candidate is checked on all four exact cycles:

- \(3n-1\): \((5,7,10)\) and
  \((17,25,37,55,82,41,61,91,136,68,34)\).
- \(5n+1\): \((13,33,83,208,104,52,26)\) and
  \((17,43,108,54,27,68,34)\).

Each edge is recalculated. O3 is also searched on all inputs for both cousin
maps. Every strict-order candidate rejects an edge of each cycle. The cycle
relations themselves fail transitivity, while a singleton loop fails
irreflexivity; their comb verdicts are withheld by the guarded checker.

For odd map \((an+b)/2\), reconstructing the two-centre comparison gives
centres \(-b/(a-2)\) and \(-2b(a+2)/(a^2-8)\).
The same construction and exact checks, not merely the input cycles, give:

| Map | Centres | States | O1, O2, O4 | O3 witnesses | Rejected control edges |
| --- | --- | ---: | --- | --- | --- |
| \(3n-1\) | \(1,10\) | 31 | Pass, pass, acyclic | \(2\to1\), \(3\to4\) | \(7\to10\), \(55\to82\) |
| \(5n+1\) | \(-1/3,-14/17\) | 42 | Pass, pass, acyclic | \(4\to2\), \(3\to8\) | \(83\to208\), \(43\to108\) |

At a positive integer centre, agreement is infinite. Interpret it as
\(\omega\), above every finite depth, and use numerical descent on a tie.
This remains a strict well-founded order. The DFA recognizes infinite
agreement by a repeated state under the all-zero continuation; it imposes
no arbitrary depth cutoff.

Reconstructing the affine block gives \(8y=a^2x+2b(a+2)\). For \(3n-1\)
it accepts \((10,10)\), the actual cycle \(10\to5\to7\to10\), so O1
fails. For \(5n+1\), the budget \(v_2(17x+14)\) decreases by three,
but transitivity fails at \((18,58,183)\) and the one-step edges are not
all included. The affine pair \((2,8)\) for this cousin would traverse one
under three raw steps, so no halted-reachability claim is made for it.
Restricting to \(x>8\) avoids that boundary without fixing edge inclusion.

The local and endpoint-window obstructions also hold for these cousins,
with a sufficiently large positive representative when a periodic centre
is positive. They obstruct certificate classes; they prove no termination
statement about the controls.

## Exact failure point

The finite-centre mechanism fails by L7600. Endpoint-window comparisons
fail by L7601, but bounded-offset and length-parity examples show that
this class is narrower than general automatic comparisons. The uncapped
odd-part repair is nonautomatic and still misses odd edges. Affine tightening
does not repair a total order's rejected pairs. Arbitrary middle-state
steering has an unhandled integer-compatibility constraint. Discordance
gluing and its closure fail on a three-cycle.

By L9486 no synchronous regular comparison rule in numeric alignment
handles compositions across different parity blocks with irreflexivity
and transitivity on every edge. None of these first tests supplies such a
rule, and none can. The conditional whole-proof sketch is closed at
construction for this class, not at the decidability of its checks.
