---
name: research/g0_cycles/global_large_reversal_returns/winding_order
desc: "Two simultaneous winding divisors, the unequal-order integer control, and the remaining unit-source return gap."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/global_large_reversal_returns/winding_order

[[research/g0_cycles/global_large_reversal_returns/_index|..]]

[[research/g0_cycles/global_large_reversal_returns/winding_order/evidence/_index|evidence/]]: Exact replay for two winding families, the unequal-order integer cycle, common residue lifts, and seed-shadow failures.

[[research/g0_cycles/global_large_reversal_returns/winding_order/seed_shadow|seed_shadow]]: The seed-exit alternative, the exact end of a minus shadow, and failed size and width replacements.

***

The target is exclusion of every positive ordinary integer constant-height
source through its complete large-reversal return. It remains open. The
reduction toward the cycle pillar still concerns the even-even primitive
class; no missing bridge for odd-gcd or coprime phase and exponent totals
is supplied here.

## Current argument

1. [[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084 requires a large positive reversal output]]
   from a full ordinary integer source. This uses an actual positive odd
   phase $Y\ge1$, not a positive rational minimum.
2. Keep $B=2^H$, $U=X-BY$, and $Z=(B-1)Y+U=X-Y$.
   [[theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction/_index|L2063 gives the exact signed-sum law and a finite actual-value graph]]
   when a finite integer difference component has strictly contracting
   gain on every cycle. All allowed normal and reversal edges must remain.
3. A mixed-gain component need not satisfy that premise.
   At a fixed vertex, write a normal loop as $C(Z)=pZ/q$, $p>q$,
   and a contracting return as $Q_0(Z)=(rZ+J)/s$, $r<s$, $J>0$.
   [[theory/g0_cycles/L2068_constant_height_grouped_winding_divisor/_index|L2068 bounds both grouped counts]]
   using $D\mid J(p^m-q^m)$, rather than treating one count as fixed.
4. [[theory/g0_cycles/L2069_constant_height_two_run_divisor/_index|L2069 retains cyclic order for two equal normal runs]]
   and obtains $D\mid J(s-r)(p^m-q^m)$. The complete grouped and
   symmetric two-run families are excluded on the forcing-31 control,
   using L328 as qualified on those cards.
5. **Gap:** independent normal and return counts permit extra numerator
   cancellations. [[theory/g0_cycles/L2070_constant_height_order_free_divisor/_index|L2070 refutes the tested product-of-defects extension]]
   on one exact positive integer orbit for non-unit forcing.
   A bound that retains the actual order, or an exclusion of the exceptional
   cancellations using unit-forcing arithmetic, is needed. Fixing one
   alternation count alone would still leave unrestricted counts and order.
6. **Gap:** a uniform treatment must cover every actual unit-forcing
   large-output return component. Neither the forcing-31 control nor its
   scaled integer orbit satisfies the corresponding height divisibility.
   No new unit-forcing component or height coverage is supplied.
7. An alternative is the [seed-exit route](seed_shadow.md). Its uniform
   large-output valuation bound is open, and the independent-shadow and
   size-only substitutes tested here do not prove it.

These are family results and exact route failures, not a complete supplier
or an independently confirmed keystone. The mathematical work on the remaining
complement is still necessary.

## Why the arithmetic distinction matters

For every actual closed integer difference word, the ordinary return is

$$Y\longmapsto\frac{3^tY+K}{2^a},\qquad K\in\mathbb Z.$$

The exact condition is $(2^a-3^t)\mid K$. In the unequal-run control,
counts $(4,2,1,19)$ give a common factor 19 of the true conductor and
numerator which is absent from the proposed product of normal defects.
Clearing the remaining odd denominator produces a literal 942-step
ordinary return for forcing $31L$. It preserves the cancellation at 19.
Consequently positivity, integrality and one-orbit membership alone do not
prove that proposed divisor rule for arbitrary forcing.

The tested repair for the complement is to eliminate the actual ordered
numerator together with the conductor before bounding their common
divisor, and to retain the unit-forcing height condition in that
elimination. The two equal-run identities provide one working case; the
prime-19 example is a mandatory first test for any extension.
No uniform estimate in the number of alternations is proved.

## Finite congruences cannot supply exact closure

[[theory/g0_cycles/L2071_constant_height_finite_congruence_closure/_index|L2071]]
shows that whenever an odd-reversal integer-difference word has a positive
rational closed pair, every fixed modulus admits a common positive integer
paired segment of an odd repetition closing modulo that modulus.
This keeps exact $U$ and all literal valuations.

The repeated segments in the forcing-31 test strictly descend; they do
not lie on one closed ordinary orbit. The quantifiers are
$\forall L\,\exists j$, not $\exists j\,\forall L$.
This obstructs a finite-residue projection with unrestricted period,
while leaving actual bounded-$Y$ graphs, global minimum conditions
and unbounded divisibility arguments available.

## Controls and retained evidence

The complete forcing-31 difference graph has 45 vertices and includes
expanding and contracting cycles. Its test returns keep negative reversal
outputs, large positive outputs, and the subsequent positive normal edges.
The integer counterexample to L2070 checks one-orbit membership directly.
No selected-outgoing-edge graph is substituted for that component.

[[research/g0_cycles/global_large_reversal_returns/winding_order/evidence/_index|The exact evidence]]
also re-derives the cycles through 5 and 17 for $3x-1$, through 13 and 17
for $5x+1$, the negative $3x+1$ cycles, and the forcing-59 cycle through
133. The height-3 pair $(213,35)$ has literal output $(5,53)$ and
reversal $-67\to13$; it is an open segment.

For the retained height-31 unit word,
[[theory/g0_cycles/L2002_height_31_walk_classification/_index|L2002 supplies its integer-difference classification]].
With $t=11545611$, $a=23091106$, $B=2^{31}$ and $c=B-1$,

$$K=\frac{2^{a-H}+3^t}{c},\qquad Y_*=\frac K{2^a-3^t}.$$

Since $3^{3}<2^5$ and $a-5t/3=3848421>2$, the inequality
$2^a>4\cdot3^t$ gives

$$1<X_*=\frac{B2^a+3^t}{c(2^a-3^t)}<2,\qquad
0<Y_*<1/B.$$

Its integer difference closure therefore fails ordinary sum integrality.
The short exact certificates already retained with the signed-sum work
and the modular coefficient checks here do not assert a new exhaustive
height classification.
