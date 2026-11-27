---
name: theory/models_computation/L9487_odd_normalized_cost_census/_proof
title: "Finite reduction and exact binary-cost census"
desc: |
  Explicit resolved invariant languages, canonical table enumeration,
  and nonnegative rational Farkas contradictions for actual odd edges.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:39:03Z
---

# Finite reduction and exact binary-cost census

The statement is [[theory/models_computation/L9487_odd_normalized_cost_census/_index|L9487]].
Every computation below is reproduced by [the evidence](evidence/main.py).
The argument and the computational reduction are author-recorded, not
independently examined.

## The fixed invariant

Write $A(m)=\operatorname{oddpart}(3m+1)$ for odd positive $m$.
Let $H$ consist of the odd values on the halted orbit of 31. Its
forty members, in increasing order, are

\[
\begin{split}
1,5,23,31,35,47,53,61,71,91,103,107,121,137,155,161,167,175,233,251,\\
263,283,319,325,377,395,425,433,445,479,577,593,719,911,1079,1367,\\
1619,2051,2429,3077.
\end{split}
\]

Literal iteration of $A$ from 31 visits exactly this set and ends
at 1. Thus its doubling saturation $V=\{2^a h:a\ge0,h\in H\}$
is forward invariant and resolved, with at most 39 odd steps before 1.

Let $U$ be the doubling saturation of

\[
\left\{\frac{c4^t-1}{3}:c\in\{4,10,34,52\},\ t\ge0\right\}.
\]

These are positive odd integers. Their accelerated successors are the
odd parts of $c$, namely $1,5,17,13$, respectively. The chain

\[
17\longmapsto13\longmapsto5\longmapsto1
\]

stays in the displayed family. Hence $U$ is forward invariant and
resolved with at most four odd steps. On canonical LSB-first words its
language is

\[
0^*1(01)^*(\epsilon\mid1\mid101\mid0001).
\]

Indeed the four suffixes represent $1,3,11,17$; each extra $01$
block replaces $n$ by $4n+1$, multiplying $3n+1$ by four.
The invariant in the statement is $W=U\cup V$.

The retained seven- and 58-state tables are checked against these
definitions by complete canonical-language equality, using an independently
built NFA for the displayed expression and a trie for $H$. Their
complete shortcut closure products have 35 and 291 reachable states.
The minimized union has 68 states and its closure product has 332 states.
These checks involve every canonical positive word, not only sampled
membership. The initial zero transition fixes the start in both tables,
which proves doubling saturation directly.

## Actual finite obligations

For each odd integer $3\le m\le512$, retain the edge

\[
m\longmapsto A(m)
\]

when both endpoints lie outside $W$. Also retain the first eight odd
edges of the literal shortcut path beginning at 51978239. This gives
195 edges. Restricting the sources to $3\nmid m$ gives 129 edges.
All endpoints and membership tests are recomputed. In particular, no
independent choice of source and target suffix is permitted.

For a fixed table, let $z(m)\in\mathbb N^{3k}$ count uses of each
of its $2k$ transitions and its final state while reading the
normalized word of $m$. If $w\in\mathbb Q_{\ge0}^{3k}$
is the cost vector, then $h(m)=z(m)\cdot w$.

There is a common denominator for the finitely many rational costs.
Scaling makes all costs integral, so every required positive difference
is at least one. Therefore existence of the proposed readout implies
feasibility of the finite system

\[
-w_i\le0,\qquad
\bigl(z(A(m))-z(m)\bigr)\cdot w
 \le-\mathbf1_{m\equiv3\pmod4}
\tag{1}
\]

on the retained edges. Failure of (1) is sufficient to exclude the table;
feasibility on this finite set would not certify the all-input obligation.

## Exhausting the bounded table class

Remove unreachable states from a complete binary transition table. Label
the initial state 0, then scan transitions in state order and digit order
0, 1. A target is either a previously discovered state or the next fresh
label. This defines a canonical discovery labeling for every reachable
table. Conversely, recursively choosing every such target, scanning only
discovered source states, and requiring exactly $k$ discovered states
at completion enumerates every reachable $k$-state table.

The complete counts and checked outcomes are:

| Reachable normalized states | Tables | All-source instance | Unit-source instance |
| --- | ---: | --- | --- |
| 1 | 1 | infeasible | infeasible |
| 2 | 12 | infeasible | infeasible |
| 3 | 216 | infeasible | infeasible |
| 4 | 5248 | infeasible | infeasible |
| 5 | 160675 | infeasible | not checked |

For each table, the checker proves infeasibility in one of two ways.
If a strict edge has $z(A(m))-z(m)\ge0$ coordinatewise, its
inequality already contradicts $w\ge0$; the checker explicitly
cancels its coefficients with the nonnegativity rows. Otherwise HiGHS
is used only to propose a rational Farkas vector. For the integer matrix

\[
Bw\le b
\]

of (1), exact `Fraction` arithmetic checks

\[
\lambda\ge0,\qquad \lambda^TB=0,\qquad \lambda^Tb<0.
\]

Such a vector proves infeasibility by summing the inequalities. A float
solver status without a recovered exact vector fails the evidence run;
it is not an exclusion. All tables in the stated ranges receive an exact
contradiction, with no unresolved case. Separate runs for each smaller
state count cover machines whose initially declared states were unused.
This proves both bounded assertions.

## Scope

The five-state unit-only instance and all larger unrestricted tables are
outside this result. Vector outputs, nonlinear readouts, and independently
shifted paired comparisons are not classified by this census. Only the
stated nonnegative-cost presentations are enumerated; no assertion about
equivalences or reweightings of other presentations is made. Nor is an
arbitrary regular invariant substituted for the specific $W$ above.
The separate synchronous-comparison obstruction
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486]]
has its own proof and is not a premise here.
