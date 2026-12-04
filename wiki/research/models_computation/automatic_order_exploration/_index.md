---
name: research/models_computation/automatic_order_exploration
title: "Automatic orders: product obstruction and finite well-foundedness tests"
desc: |
  Global finite-product relations cannot orient unbounded Collatz chains,
  but synchronous automatic orders escape that obstruction. A comb graph
  tests a presented strict order; L9486 excludes a synchronous regular
  strict transitive all-edge order.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T05:14:11Z
---

# Automatic orders: product obstruction and finite well-foundedness tests

[[research/models_computation/_index|..]]

[[research/models_computation/automatic_order_exploration/constructions/_index|constructions/]]: Exact checks of finite-centre, bounded-offset, affine and discordance
comparisons; local and endpoint-window obstructions. L9486 excludes a
single irreflexive transitive synchronous relation containing all edges.

[[research/models_computation/automatic_order_exploration/evidence/_index|evidence/]]: Exact DFA comparisons, comb graphs, unbounded-family samples, and four finite-cycle guard controls.

***

The finite-product obstruction does **not** cover the intended class of
synchronous automatic orders. Ordinary numerical order is already a
counterexample to that extension. The valid obstruction is
[[theory/models_computation/L5450_finite_rectangle_height/_index|L5450]]:
a well-founded union of \(m\) global Cartesian products has paths of
at most \(m\) edges. It cannot contain the required unbounded chains.
Neither this result nor the automatic-order construction below resolves
the Collatz conjecture.

The decisive further tool is a finite test for well-foundedness of a
*presented strict transitive automatic relation*. The directed-clique
construction of Bergsträßer, Ganardi, Lin, and Zetzsche gives such a test;
[[theory/models_computation/L5451_deterministic_comb_criterion/_index|L5451]]
re-derives an implemented deterministic specialization. Thus global
well-foundedness need not be guessed from a finite-state presentation.
The other obligation, a relation that passes this test and contains
every required Collatz edge, cannot be met in the intended class:
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486 (tier 0, author-recorded) proves that no synchronous binary regular relation in numeric alignment is irreflexive, transitive and contains the edge from n to T(n) for every n above 1]].

## Domain, reading direction, and padding

Use ordinary positive integers with their finite canonical binary
expansions, and the shortcut map

\[
T(n)=\begin{cases}n/2&n\equiv0\pmod2,\\
(3n+1)/2&n\equiv1\pmod2.\end{cases}
\]

Halt at \(1\). Write \(R(x,y)\) when \(x\) is above \(y\) in
the proposed decreasing order, so the edge obligation is
\(R(n,T(n))\) for every integer \(n>1\).

The intended class consists of all binary synchronous automatic
relations, read **most significant digit first**, with the shorter
expansion padded on the left with zeros to a common length. Common
additional leading zero columns do not affect acceptance. A strict
order here means irreflexive and transitive; totality is optional.
Well-foundedness means no infinite sequence of successive decreasing
edges. This is BHMV's tuple convention, not recognizability by a
finite monoid on the product of two free monoids.

For the comb implementation, reverse the entire paired word. A canonical
positive word is then least significant digit first and ends in \(1\).
Pad the shorter word on the **right** by a fresh symbol \(\perp\),
use only the minimal common length, and simulate the reversed automaton
by replacing \(\perp\) with \(0\). Restrict both tracks to canonical
positive words. Reversal, this letter replacement, and domain restriction
preserve regularity; determinization is available if needed. This proves
the required representation transfer. Merely replacing left padding by
right padding while keeping most-significant-first words would be a
different convention and is not justified by this argument.

## The conditional certificate

A finite automaton for \(R\) would prove convergence if all of the
following obligations held on that integer domain:

1. \(R(x,x)\) is always false.
2. \(R(x,y)\land R(y,z)\) implies \(R(x,z)\).
3. \(R(n,T(n))\) holds for every \(n>1\).
4. The reachable comb graph of L5451 has no directed cycle.

The first three obligations are effective finite-automaton emptiness
tests. In the third, the graph of \(T\) is Presburger definable:
\(n=2y\), or \(n\) odd and \(2y=3n+1\). Composition,
intersection, complement, and projection give the other tests, with
padding normalization and domain restrictions preserved. These are the
definability and closure tools of
[[../library/bruyere_hansel_michaux_villemaire_1994_logic_p_recognizable/_index|BHMV, Theorem 6.1 and Corollary 6.2]].
L5451 makes the fourth obligation a finite check. Under the first two,
every infinite decreasing path is an infinite directed clique, so its
absence gives well-foundedness. Any nonterminating positive-integer
Collatz trajectory would contradict it by the third obligation.

**No such automaton exists.** By L9486 the first three obligations
cannot hold together for a synchronous binary regular relation in
numeric alignment, whether or not the fourth holds. So the implication
above has no instance in the class of this page, and it gives nothing
for the conjecture. Decidability of checking a
presented relation supplies neither its existence nor a bound on the
number of states. The calibration implementation tests the fourth
obligation. The
[[research/models_computation/automatic_order_exploration/constructions/_index|construction tests]]
implement the first three as exact automaton emptiness searches, with
canonical-domain and unequal-length guards. They also give local and
endpoint-window obstructions, but no relation passing all four tests.
Neither implementation is a full certificate synthesizer.

## First tests and exact failures

### Numerical order

The usual relation \(x>y\) is a well-founded strict total order on
positive integers. A most-significant-first comparator needs only
equality, greater, and less states, and common leading zeros are harmless.
It has finite decreasing paths of unbounded length, so L5450 proves that
it is not a finite union of global Cartesian products. It fails the
Collatz inclusion already at \(3\to5\).

The implementation checks both \(>\) and its converse \(<\).
The comb graph is acyclic for \(>\) and cyclic for \(<\), consistent
with \(1<2<3<\cdots\). Thus it distinguishes well-foundedness from
finite-state presentation on infinite integer domains.

### Every odd step can be oriented automatically

Let \(a(n)=v_2(n+1)\) and define

\[
R_v(x,y)\quad\Longleftrightarrow\quad
(a(x),x)>_{\rm lex}(a(y),y).
\]

This is a well-founded strict total order. Along a decreasing sequence
its first natural-number coordinate eventually stabilizes; after that,
its second coordinate would have to decrease forever. It is automatic:
one can compare the powers \(V_2(x+1)\) and \(V_2(y+1)\) in BHMV's
structure, then use numerical order on equality. Alternatively the
explicit least-significant-first DFA in the evidence compares the
initial runs of \(1\) digits and, on equality, the numerical values.
The power-valued function \(V_2\) is used in the definability formula;
no definability of the exponent function \(v_2\) is asserted.

For odd \(n>1\),
\(T(n)+1=3(n+1)/2\), so \(a(T(n))=a(n)-1\). Hence every such
odd edge decreases in \(R_v\). For

\[
x_j=3^j2^{k-j}-1\quad(0\le j\le k),\qquad k\ge2,
\]

the first \(k\) steps are odd edges, the numerical values strictly
increase, and \(a(x_j)=k-j\). They all decrease in \(R_v\).
The finite test replays this formula for every \(2\le k\le128\);
the identities above prove the unbounded family.

The candidate fails on even sources congruent to \(2\) modulo \(4\).
Its smallest failure is \(2\to1\); \(6\to3\) is a failure with
both endpoints nonterminal, so exempting edges into \(1\) does not
repair it. When \(4\mid n\), both valuations are zero and numerical
descent does orient the even edge. Thus the exact remaining parity
class for this candidate is identified, without treating orientation
of all odd edges as progress to a complete certificate.

Adding the missing even edges while retaining every comparison of
\(R_v\) cannot repair it: \(R_v(3,6)\) already holds, so adjoining
the required \(6\to3\) produces a two-cycle. A replacement must
retract or change comparisons, not extend this total order. No specific
replacement satisfying all four obligations is supplied.

The same order gives a more specific orbit-pair calibration. For arbitrary
\(h,m\ge1\) and \(t\ge0\), set

\[
\begin{aligned}
s&=2^h-1,&r&=2^m-1,&z&=3^m-1,\\
u_t&=s+2^h(r+2^m t)=2^{h+m}(t+1)-1,\\
v_t&=s+2^h(z+3^m t)=2^h3^m(t+1)-1.
\end{aligned}
\]

The first \(m\) steps from \(u_t\) are odd and end at \(v_t\),
by the same identity used above. Both endpoints are congruent to \(s\)
modulo \(2^h\), and their affine coefficients have ratio
\(3^m/2^m\), which is unbounded as \(m\) varies. Nevertheless
\(a(u_t)=h+m+v_2(t+1)\) and \(a(v_t)=h+v_2(t+1)\), so
the well-founded automatic order \(R_v\) contains every one of these
pairs. The evidence checks \(1\le m\le16\), \(1\le h\le8\),
and \(0\le t\le15\), including every intermediate step. This
calibrates expansion, same-residue endpoints, and acceptance of actual
orbit pairs. It asserts no joint-distribution property of their digits.

The candidate and its converse pass the same comb-graph calibrations as
numerical order. Both candidate relations are strictly outside the
finite-product class because of their unbounded finite chains.

### Four control cycles

For \(T_{a,b}(n)=n/2\) on even integers and \((an+b)/2\) on odd
integers, all of these are exact cycles of integers greater than \(1\):

| Map | Cycle, with the last entry returning to the first |
| --- | --- |
| \(3n-1\) | \(5,7,10\) |
| \(3n-1\) | \(17,25,37,55,82,41,61,91,136,68,34\) |
| \(5n+1\) | \(13,33,83,208,104,52,26\) |
| \(5n+1\) | \(17,43,108,54,27,68,34\) |

Any well-founded relation containing all the edges of any one of these
cycles has an immediate contradiction by repetition. A strict transitive
relation already fails its algebraic obligations, since the cycle would
force a reflexive pair. The checker recalculates every edge, tests the
candidate orders, and verifies this closure failure.

The relation consisting of just the edges of a finite control cycle has
no infinite clique of distinct words. The comb test correctly answers
no clique, although the relation has an infinite repeated path. Each
such edge relation is irreflexive but fails transitivity. This negative
calibration exposes why the strict-order guards must be checked before
using no-clique as well-foundedness.

## Source scope and reopening condition

BHMV's Section 5 fixes synchronous tuple encoding; Theorem 6.1 and
Corollary 6.2 supply definability and decidability. Section 9, printed
page 230, explicitly distinguishes recognizability in
\((\Sigma^m)^*\) from recognizability in \((\Sigma^*)^m\), the
latter having the finite-product restriction. The specific pages 205,
207, and 230 were visually checked against the EMIS edition.
Its general proof is a published external premise, not a
proof independently audited here. L5450 re-derives the needed product
argument without that premise.

The outside mechanism is
[Bergsträßer, Ganardi, Lin, and Zetzsche, LICS 2022](https://doi.org/10.1145/3531130.3533346),
read in [arXiv:2205.09015v3](https://arxiv.org/abs/2205.09015v3).
Its directed-clique theorem concerns arbitrary regular word relations;
it does not construct a well-founded Collatz order. L5451 records the
exact pages inspected, the deterministic part re-derived, and the
finite algorithm actually tested. No claimed automatic-order
obstruction from an unrefereed source is a premise of this exploration.

The recorded
[[theory/models_computation/L347_automatic_certificate_kills/_index|L347 obstruction]]
concerns complete DFAs of at most three or four states for its specified
padding-stable descent/inductivity certificate class. It is background
context, not a premise used here or a prohibition on arbitrary state
counts. Reversing or determinizing an automaton does not preserve such
a small-state bound. Its census was not rerun for this exploration.

The finite-product route is closed by L5450. Reopening it requires
leaving global finite unions of rectangles or changing the certificate
notion; a claim that all synchronous relations have that decomposition
is false. The broader automatic-order route is closed for synchronous
relations in numeric alignment.
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486 proves that no synchronous binary regular relation in numeric alignment, with zero or end-marker padding, is irreflexive, transitive and contains every edge (n,T(n)), with no well-foundedness assumed]],
and
[[theory/models_computation/L13430_orbit_pair_relation_cycles/_index|L13430 proves that every relation recognized by a finite synchronous automaton in numeric alignment that contains every halted orbit pair has a cycle through a positive integer not divisible by 3, so that it is not well founded, transitive or not]].
Both are author-recorded at tier 0. Neither covers relations aligned
at the leading digits of words of unequal length, asynchronous
relations or general rational relations. In the words of L9486's
card, an escape must change an explicit hypothesis, such as synchrony
or the requirement that the presented regular relation itself be
transitive; by L13430, a synchronous escape that drops transitivity
must also omit some halted orbit pair. No terminating certificate in
either larger class is supplied. The comb test gives
well-foundedness only after irreflexivity and transitivity, so it
does not certify a relation that is not transitive, and a larger
automaton census does not supply a construction.

Numerals in base 3 or base 6 are a class that neither L9486 nor
L13430 covers: there doubling is not a shift of the numeral, and the
proof of L9486 does not apply as written. *Computed in an earlier work and not rerun
here; its program is not in the repository.* An irreflexive
transitive relation that contains every edge contains the pair
\((n,T^k(n))\) up to the first visit to 1 and excludes the reversed
pair, so an automaton that recognizes it agrees with that finite
sample. A satisfiability solver found no complete deterministic
synchronous automaton of at most six states that agrees with the
sample of the starts up to 300, in base 3 and in base 6, with the
lowest or the highest digit first, and with a pad letter or zeros for
the shorter numeral. In base 3 with the lowest digit first it found
none of eight states with zeros, on the starts up to 300 and up to
1000, and none of nine states with a pad letter, already on the
starts up to 24. The verdicts rest on the solver and on one encoding,
with no proof log. They say nothing of automata that are not
deterministic, or of more states.

A stronger orbit-specific obstruction needs a separate argument. Repeating
an automaton state after an initial padding phase fixes a residual
synchronous language; it does not by itself make the two suffixes
independent. Even an extracted product subset would need compatible
successive endpoints to produce an infinite chain. A proposed use of
digit near-uniformity must therefore specify its exact hypothesis and
prove both the extraction and the chain construction. The expanding
same-residue family above shows that expansion and orbit-pair acceptance
alone are insufficient. The finite-product theorem and these
calibrations do not refute every stronger orbit-specific pumping claim;
that additional implication remains unproved here.

Every word used here is a finite expansion of its own integer. The
unbounded family \(2^k-1\) has different starts, and its 2-adic limit
is not a positive integer. Neither the comb argument nor the odd-run
calibration transfers that family to an infinite orbit of one integer.
