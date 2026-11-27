---
name: research/g0_cycles/outside_cycle_mechanisms
title: Prime support and nonlinear set operations on a cycle
desc: |
  Two tested interfaces from finite integer cycles to S-unit finiteness and
  sum-product expansion. Prime inventories telescope; the attempted new
  operations lack support closure or bounds on pair sums and products.
tags: []
sources: []
created: 2026-10-26T04:47:49Z
updated: 2026-10-27T12:24:17Z
---

# Prime support and nonlinear set operations on a cycle

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/outside_cycle_mechanisms/evidence/_index|evidence/]]: Exact finite checks of primitive control cycles, prime support and rank,
escaping primes under unit-equation inflation, pair-set statistics,
and denominator-clearing invariance.

[[research/g0_cycles/outside_cycle_mechanisms/nonlinear_sets|nonlinear_sets]]: A finite-set sum-product instrument and its conditional cycle-exclusion
interface. Exact cycles in the diagnostic domains have minimal
multiplicative energy; denominator clearing preserves the set statistics.

[[research/g0_cycles/outside_cycle_mechanisms/prime_transport|prime_transport]]: Prime-valuation conservation is exactly the cycle product identity.
A source-supported attempt to escape that tautology through S-unit
solution growth fails at preservation of the prime support.

[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|unit_support_completion/]]: An integer counting bound and accepted signed products reduce the support route to cycle-forced growth; fixed local templates and natural transport do not supply it.

***

The proposed **prime-support inflation** and **sum-product contradiction** do
not supply a cycle exclusion. Their deciding tests identify separate broken
links: the former introduces primes outside its fixed support; the latter has
no orbit-derived upper bound to oppose a general expansion inequality. These
are obstructions to the specified interfaces, not to all arithmetic operations
on finite sets, and not a refutation of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's positive-integer cycle target]].

The arguments and finite checks here are author-recorded. No independent
review, theorem tier, or exclusion of a new integer-cycle family is asserted.
The external statements were inspected in primary PDF text; their complete
proofs were not checked. The elementary variant of the sum-product estimate
actually used is derived in the nonlinear-set analysis.

The separate
[[research/g0_cycles/ordered_gap_transport/_index|ordered-gap comparison]]
retains the ordinary integer lattice in rounded rank rows and in exact local
matching edges. Its bounded-weight rounding obstruction and shared-value
matching gap are distinct from the support-growth and pair-set failures here.

## The exact object

Write the shortcut map as $T_{m,c}(n)=n/2$ for even $n$, and

\[
 T_{m,c}(n)=(mn+c)/2
\]

for odd $n$. Here $m$ and $c$ are odd. For the target, $m=3,c=1$,
and every state is a positive integer. A primitive shortcut cycle gives a
cyclically ordered set of distinct odd states $A=\{n_0,\ldots,n_{k-1}\}$
and exact exponents $a_i\ge1$, with

\[
 mn_i+c=2^{a_i}n_{i+1},\qquad E=\sum_i a_i.
 \tag{1}
\]

The index is cyclic. The shortcut period is $E$, not $k$. A positive
cycle has an odd state because repeated halving cannot return a positive
number to itself. An integer cycle with just one odd state satisfies

\[
 (2^a-3)n=1,
\]

so $n=1,a=2$. Thus excluding the $k\ge2$ integer sets in (1) would
prove exactly the target. This reduction uses no cycle-length lower bound.

For diagnostics, a rational state has odd denominator and its parity is the
parity of its numerator in lowest terms. The
[[../library/lagarias_1990_rational_cycles/_index|Lagarias card distinguishes primitive rational cycles from their repeated presentations]],
and the
[[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Halbeisen–Hungerbühler card records the rational parity conventions]].
Only these conventions are consumed; no cycle bound from those papers is used.

## Candidate arguments and their deciding tests

The [[research/g0_cycles/outside_cycle_mechanisms/prime_transport|prime-support argument]]
retains the offset in the unit equation $(-mn_i/c)+(mn_i+c)/c=1$.
Multiplying row prime inventories adds no information to the product identity.
The attempted replacement grows unit-equation solutions inside one fixed
prime support, where Beukers–Schlickewei finiteness could apply. Exact
differences and the growth operation both introduce new primes on the retained
controls. No fixed-support growth construction on the actual target remains.

The [[research/g0_cycles/outside_cycle_mechanisms/nonlinear_sets|nonlinear-set argument]]
uses pair sums, pair products and multiplicative energy, following Solymosi's
geometric instrument. The cycle relation gives a matching with individually
chosen powers of two. It has not supplied an upper bound on the other pairs
in $A\times A$ strong enough for this argument.
A primitive positive rational cycle has all unordered pair sums and products
distinct. Clearing its denominator preserves the cardinalities and energy.
An integer-specific estimate using literal offset \(1\) is still missing.

Both conditional arguments run from (1) to a theorem and then to contradiction,
with the missing implication explicitly identified. In their universal forms
the proposed suppliers are equivalent to L526, conditionally on the quoted
S-unit bound for the prime version: each excludes every nontrivial cycle,
while L526 makes its domain empty. Their possible value was the operation the
new formulation brought into reach; the tests do not supply that operation.
No complete construction suitable for a further attack is supplied here.

## Exact controls

The evidence checks the following odd-state lists and their full shortcut
expansions. Every listed cycle has least odd-state period $k$; no repeated
presentation is being used to inflate the count.

| Map | Odd states | Exponents |
| --- | --- | --- |
| $3x+1$ | $1$ | $2$ |
| $3x-1$ | $1$ | $1$ |
| $3x-1$ | $5,7$ | $1,2$ |
| $3x-1$ | $17,25,37,55,41,61,91$ | $1,1,1,2,1,1,4$ |
| $5x+1$ | $13,33,83$ | $1,1,5$ |
| $5x+1$ | $17,43,27$ | $1,3,3$ |
| $3x+1$ | $-1$ | $1$ |
| $3x+1$ | $-5,-7$ | $1,2$ |
| $3x+1$ | $-17,-25,-37,-55,-41,-61,-91$ | $1,1,1,2,1,1,4$ |
| $3x+1$ | $5/7,11/7$ | $1,3$ |
| $3x+1$ | $19/5,31/5,49/5$ | $1,1,3$ |
| $3x+1$ | $65/47,121/47,205/47,331/47$ | $1,1,1,4$ |
| $3x+47$ | $65,121,205,331$ | $1,1,1,4$ |

The last rational cycle has minimum greater than \(1\). Its cleared integer
set has gcd \(1\), pairwise consecutive coprimality, and no multiple of \(3\).
It is a diagnostic for discarded offset information, not an integer $3x+1$
counterexample.

The target rejects positive $3x-1$ controls at $c=1$, positive $5x+1$
controls at $m=3$, negative $3x+1$ controls at positivity, rational controls
at integrality, and the cleared control at the literal unit offset. None of
those failures invalidates the generic product identity or S-unit counting
theorem. The positive controls satisfy the sum-product hypotheses as well;
for a negative control, taking absolute values gives the same set counts and
energy. A proposed exclusion using just those common inputs therefore has no
control-specific premise on which to reject them.

An infinite 2-adic trajectory has no such finite orbit set, ordinary positive
order, or finite list of prime supports. It is outside the finite-set
arguments. The rational cycles above are the closer diagnostics because they
retain finiteness and exact rows.

## Relation to the existing failures

The [[research/frontiers#G0: no nontrivial cycles|G0 failure log]] scopes its
obstructions to specific operators, certificate families and relaxed inputs.
Nothing here extends a Fredholm, modular-auxiliary, norm, digit, or selector
obstruction to finite-set operations. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch#Integer prime balances and exact endpoint matching|existing prime-balance discussion]]
already warns that aggregate prime and size balances lose endpoint matching.
The new S-unit test keeps the actual endpoint equations and still lacks
support closure. It is not a new proof of that earlier projection failure.
The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|existing S-unit ascent route]]
instead organizes word carries and a moving gcd estimate; the support here is
the prime support of actual orbit entries and unit-equation pairs.

Reopening prime-support inflation requires an explicit operation that preserves
one fixed finite support, retains the integer $3x+1$ equations, and produces
more distinct solutions than the applicable rank bound allows. Reopening the
set inequality requires an upper bound on sums, products or energy derived
from the simultaneous facts $A\subset\mathbb Z_{>0}$, $m=3$, $c=1$
and exact permutation closure. Neither requirement has a usable construction
here. Merely retaining all four facts states the original problem again.

## Reproduction

From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/outside_cycle_mechanisms/evidence/main.py
```

The [[research/g0_cycles/outside_cycle_mechanisms/evidence/_index|evidence description]]
states the exact coverage. This is a finite diagnostic suite, not a search
that certifies the absence of unknown cycles.
