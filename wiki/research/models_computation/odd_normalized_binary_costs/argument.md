---
name: research/models_computation/odd_normalized_binary_costs/argument
title: "Conditional all-edge descent and its weighted product"
desc: |
  An exact odd-part cost obligation implies natural-tuple descent; a
  correlated carry product reduces each fixed readout table to a finite
  rational potential problem. The additive binary premise is excluded by L9488.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:31:56Z
---

# Conditional all-edge descent and its weighted product

Let $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n>1$;
halt at 1. Write $n=2^a m$ with $m$ odd and
$A(m)=\operatorname{oddpart}(3m+1)$. Let $W$ be the resolved saturated
invariant defined in the
[[theory/models_computation/L9487_odd_normalized_cost_census/_proof|proof of L9487]].
It is the union of the doubling hull of the finite orbit of 31 and four
explicit regular families. Its resolution follows from their literal
odd transitions, not from a convergence assumption for general inputs.

## The missing cost

Take a deterministic finite binary transition table, nonnegative rational
transition costs, and nonnegative rational terminal-state costs. Read the
canonical LSB-first expansion of the odd integer $m$ with its first 1
removed. Let $h(m)$ be the sum. A fixed common denominator rescales $h$
to a natural-valued function.

The required obligation is

\[
 h(m)\ge h(A(m)),\qquad
 h(m)>h(A(m))\quad\text{if }m\equiv3\pmod4,
 \tag{C}
\]

for every odd $m>1$ with $m,A(m)\notin W$. Existence of any finite
table and costs satisfying (C) is **false at author standing** by
[[theory/models_computation/L9488_additive_binary_cost_obstruction/_index|L9488]],
even after restricting sources to units. The following implication remains
a valid conditional statement; it does not construct such a cost.

If (C) holds, use the tuple $(h(m),m,a)$ outside $W$. On an even
shortcut edge, $h(m)$ and $m$ are unchanged while $a$ falls by one.
On an odd source $m\equiv3\pmod4$, $v_2(3m+1)=1$, so its odd
target grows; (C) pays the first coordinate. If $m\equiv1\pmod4$
and $m>1$, then

\[
A(m)\le(3m+1)/4<m.
\]

Here (C) is weak, and equality in $h$ is paid by the second coordinate.
Saturation of $W$ means the conditions using $T(m)$ and $A(m)$
are identical.

For $n\in W$, let $j(n)$ be the actual number of remaining odd
steps before reaching 1. It is well-defined and at most 39. A single
global tuple is

\[
F(n)=
\begin{cases}
(0,j(n),n,0),&n\in W,\\
(1,h(m),m,a),&n\notin W.
\end{cases}
\]

Forward invariance prevents exit from $W$; entry drops the first
coordinate. Inside $W$, an odd edge reduces $j$, and an even edge
preserves $j$ and reduces $n$. Thus every nonterminal shortcut edge
strictly decreases $F$ under lexicographic order on $\mathbb N^4$.
That strict order is irreflexive, transitive, and well-founded: its first
coordinate can fall only finitely often, then its second, and so on.
An infinite orbit of a single positive integer is therefore impossible,
conditional on (C).

## A separate leading unit coordinate

The positive integers coprime to 3 form a saturated forward invariant.
For an odd multiple of 3, $T(n)$ is a unit. For an even multiple of
3, halving retains divisibility by 3 and decreases the integer.

Consequently it suffices to find $h$ satisfying (C) only on sources
$3\nmid m$. The global natural tuple can be chosen as

\[
G(n)=
\begin{cases}
(1,0,0,n,0),&3\mid n,\\
(0,0,j(n),n,0),&3\nmid n,\ n\in W,\\
(0,1,h(m),m,a),&3\nmid n,\ n\notin W.
\end{cases}
\]

Every edge decreases this tuple by the preceding cases. This relaxed
unit-source cost obligation is **excluded by L9488 at author standing**.
The earlier bounded census is only a finite subcase of that obstruction.

The guard used to select these cost obligations is
$W\cup\{n:3\mid n\}$. That union is **not** asserted forward
invariant. It merely recognizes the excluded endpoints; its complement
is the unit part of the invariant complement. The leading coordinate
uses the distinct, genuine unit invariant.

## All-input weighted product for a fixed table

For checking a concrete readout it is convenient to restore the discarded
first 1 using a fresh initial state of cost zero. The implementation then
reads both complete odd words. It takes a product of:

1. The source and target readout states.
2. The literal carry of the odd shortcut transducer.
3. A flag saying whether the first target 1 has been emitted.
4. The source and target guard states.
5. The source's second bit, which determines its residue modulo four.

Consume the source's initial 1. The remaining carry is 2. For each later
source bit $b$, the next target bit and carry are

\[
o=(3b+c)\bmod2,\qquad c'=\lfloor(3b+c)/2\rfloor.
\]

The target cost reader skips initial zeros, which removes exactly its
power of two; the target guard still sees every actual output bit. A
source terminates only at a subsequent 1, excluding $m=1$. On that
specific terminal edge, consume the final source bit, flush the remaining
carry, and add both terminal-state costs. Accept an obligation only if
both guard runs exclude their endpoints.

Every canonical odd source greater than one has exactly this run and
its literal target. Every permitted complete run is such a source. In
particular the final-one test is attached to an **edge**, not a merged
destination state that might also be reached by a prefix ending in zero.
No independent suffix lift or abstract product path substitutes for the
actual pair of integers.

Discard states without a path to a permitted terminal edge. Assign a
rational potential $p$ to every remaining state, with initial potential
equal to the consumed initial source cost. If $d_e$ is the source minus
target transition cost, impose

\[
p(v)\le p(u)+d_e\qquad(e:u\to v).
\]

For every terminal edge from $u$, let $d_f$ include its last source
bit, output flush, and terminal costs. Impose

\[
p(u)+d_f\ge\begin{cases}1&\text{on the expanding branch},\\0&\text{otherwise}.
\end{cases}
\]

Telescoping proves (C) on every permitted word. Conversely, if a fixed
rational cost assignment satisfies all complete-word inequalities, no
reachable productive cycle has negative cost: repeating it before a
fixed accepting suffix would violate a terminal bound on actual canonical
words. Shortest-path costs from the initial state therefore give finite
rational potentials satisfying all these inequalities. This establishes
the exact finite feasibility reduction for a fixed transition table.

The
[[theory/models_computation/L9487_odd_normalized_cost_census/evidence/_index|retained checker and discovery tool]]
construct that product and preserve UNKNOWN when no exact witness is
available. The census uses finite-word inequalities only to refute tables;
its few fixed-table controls additionally replay complete products.

## Scope of the comparison and controls

No synchronous automaton for $F(x)>_{\rm lex}F(y)$ or
$G(x)>_{\rm lex}G(y)$ is assumed. Comparing unbounded accumulated
word costs can require more than a finite synchronous machine, even though
each word is read by a finite table. Thus this construction does not invoke
an automatic binary output graph or the comparison class excluded by
[[theory/models_computation/L9485_automatic_scalar_output_obstruction/_index|L9485]]
and [[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486]].
Leaving an excluded class does not prove existence of a certificate.

The native accelerated $3n-1$ cycles through 5 and 17 and the $5n+1$
cycles through 13 and 17 each contain a numerically growing edge. Weak
cost payment around all their edges, with strict payment on the growing
ones, contradicts the sum around the cycle. Moreover, the optional unit
coordinate fails forward invariance for $5n+1$ at $13\mapsto33$.
These controls cannot satisfy the complete all-edge obligations. A proper
partial invariant, or payment on expanding edges alone, may still exist.

The conditional descent implication, the fixed-table potential criterion,
and the natural-tuple well-foundedness argument are held at author standing.
L9488 makes the universal unit-source additive cost premise false at
author standing. Its necessity for convergence is unknown. A changed
[[research/models_computation/base_six_costs/_index|base-six readout]]
has received exact first tests and remains open.


## A further conditional consequence: logarithmic total time

The excluded cost hypothesis would imply a uniform O(log n) bound on the
total shortcut stopping time as well as convergence. After clearing
denominators, finite additive costs satisfy h(m)<=C*bitlen(m)+F. Every
expanding odd edge before entry to W consumes at least one unit of cost,
so there are E=O(log m) such edges. For odd m>=3 an expanding step has
A(m)<=5m/3. For contracting odd m>=5 one has A(m)<=4m/5. Positivity of the
last integer in any prefix with D contracting steps gives

    D*log(5/4) <= log(m)+E*log(5/3).

Thus the odd-step count is O(log m), allowing one more entry edge into W;
W adds at most 39 odd steps. In shortcut time every halving divides by
two and each odd step multiplies by at most 5/3, so the halving count is
at most log2(n) plus the odd count times log2(5/3). Initial nonunits use
at most log2(n) halvings and one odd step to enter the unit invariant.
This proves the asserted conditional bound. It does not prove any strict
logical separation between that bound and convergence, and it supplies
neither bound for actual general inputs because the premise is excluded.
