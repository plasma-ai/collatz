---
name: theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum/_proof
desc: |
  Exact argument, literal controls and limits of the conclusion.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum/_proof

***

## Product comparison

Let the balanced multiset have length $k$ and exponent sum $A$.
Its actual equations give

\[
 2^A=\prod_i(m+c/u_i).
\]

Let $x_i$ be a positive rational unit normalization of any permutation
of the exponent word. Multiplying its literal equations gives the same
identity with $x_i$ in place of $u_i$. Put $M=\max u_i$.
For $c=1$, if every $x_i>M$, every normalized factor is strictly below
$m+1/M$, while every original factor is at least $m+1/M$.
This contradicts equality of the products. For $c=-1$ the factors are
positive by the equations and the inequalities reverse, giving the same
contradiction. Thus $\min x_i\le M$.

This is a minimum bound. It neither bounds the normalized maximum nor
preserves its numerator prime support. Its proof uses balance, not
successor matching among the original row inputs.

## The finite convergence corollary

Assume $m=3,c=1$ and every positive odd integer through $M$ reaches 1.
If the normalization is integral, all its states are odd. To see this
without assuming it, its fixed point is $C/(2^A-3^k)$, with odd $C$
and odd denominator, since every exponent is positive. Rotation gives
the same assertion for each state. Thus an integral normalization is an
actual periodic orbit of the accelerated positive unit-3 map.

Its minimum is at most $M$, so the convergence premise forces the whole
cycle to be 1. Then every exponent is two and $2^A=4^k$. But if any
original input exceeds 1, each factor $3+1/u_i$ is at most 4 and at
least one is strictly smaller. Their product is strictly below $4^k$.
This contradiction excludes integral normalization. The all-trivial
row multiset remains the allowed exception.

## Exact finite premise

The shared evidence checks every odd $n$ from 3 through 2083333 in
increasing order. Starting at $n$, it computes exact accelerated odd
iterates until the first value below $n$. Strong induction then proves
convergence, with the base $1\to1$. A safety cap raises an error if
first descent is not found; it is never treated as successful descent.

Including the base case there are 1041667 odd starts. The check uses
3627358 accelerated steps, with longest first descent 141 and largest
encountered odd value 52304792741. The finite premise is author-computed,
not independently reviewed or kernel certified. Its replay is part of the
default evidence entry point.

The four retained positive unit-3 row lists have largest inputs
833,2083333,533,104533, respectively. Therefore arbitrary balanced
multiplicities and exponent orders from each list are excluded, even
when their rational normalizations acquire new primes. The conclusion is
unconditional for the literal finite lists. Their identification with
entire support graphs is a separate conditional assertion, as specified in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/support_graph_repairs|the graph census]].

The [prime-balance example](prime_balance_example.md) proves the all-length
exclusion for the first list using only first descent through 15 and a
sharp exact linear certificate. It also exhibits a balanced family missed
by a short length census.

## Controls and the open source-specific step

The convergence premise fails for the negative-unit cycles through 5
and 17 and for the multiplier-five cycles through 13 and 17. The minimum
bound preserves these cycles. The unit rational word $(1,1,1,4)$ has
states $(65,121,205,331)/47$, whereas its offset-47 clearing is an ordinary
cycle for a different map. Neither supplies the integer unit premise.

For a hypothetical nontrivial positive cycle, a convergence certificate
through its largest state is already false. Consequently this corollary
does not supply the missing source-conditioned descent theorem.
