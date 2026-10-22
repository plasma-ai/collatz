---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/greedy_radix_budget
desc: An explicit variable-base ordinal budget pays for climb records and survives the retained exit families; its reachable finite-tail barrier is open.
tags: []
sources: []
created: 2026-10-21T11:17:55Z
updated: 2026-10-21T11:17:55Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/greedy_radix_budget

## Target, construction and standing

The target remains the entire bounded-climb assertion in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/_index|route map]]:
every original odd floor $n_0\geq3$ and cap $M$ eventually encounters a
value below $n_0$ or a climb longer than $M$. A certificate may retain
history. Here the additional state is an integer radix base and the
largest climb encountered. The original floor never changes.

The construction below is explicit and its local order properties are
proved. Its decisive assertion, that the budget cannot exhaust on an
actual surviving trajectory, is **open**. In particular, an ordinal that
decreases while an algorithm is defined does not prove that the algorithm
remains defined. All arguments and checks here are author-recorded work
of Plasma AI. No whole-target result, independent tier, or novelty over
the literature is asserted.

This tests a different payment from the monotone digit ranks rejected by
L868: the full digit vector is interpreted in a changing base, and the
base can decrease. The construction does not strip the power of three
from a repeated-word exit. Its primary transitions are the exact maximal
height-selected exits. All intervening literal values are inspected for
descent and the climb cap. The auxiliary construction that charges every
shortcut step is stronger; a comparison below justifies charging once
per selected block instead.

## A canonical maximal ordinal budget

For an integer $X\geq1$ and base $b\geq2$, write its ordinary expansion
$X=\sum_{j=0}^d a_j b^j$, and put

$$
\Phi_b(X)=\omega^d a_d+\cdots+\omega a_1+a_0<\omega^\omega.
\tag{1}
$$

These are ordinary polynomial ordinals, not hereditary expansions.
They compare lexicographically by degree and then by coefficients.
For fixed $b$, numerical order of nonnegative integers agrees with (1).

For fixed $X$, $\Phi_b(X)$ strictly decreases as $b$ increases through
$2\leq b\leq X+1$, and is the constant ordinal $X$ thereafter. To prove
this, let $b<c$ and suppose $X\geq b$. Evaluating the base-$b$ digit
polynomial at $c$ gives a value strictly larger than $X$. Its digits are
also legal base-$c$ digits. If its ordinal were no larger than the
base-$c$ ordinal of $X$, evaluating both at $c$ would give the opposite
inequality. If $X<b$, both expansions are the constant $X$.

Given a preceding ordinal $\alpha$, an admissible next base exists exactly
when $X<\alpha$, with $X$ interpreted as a finite ordinal. When it exists,
choose the **least** $b\geq2$ for which $\Phi_b(X)<\alpha$. This gives
the greatest available next ordinal. Binary search over $2\leq b\leq X+1$
constructs it exactly.

This greedy choice is optimal for any fixed integer sequence between
resets. Start with $\Phi_2(X_0)$, the largest available initial ordinal.
Inductively, any other strictly descending sequence of base-polynomial
ordinals has its current ordinal at most the greedy one: its next choice
is admissible below the greedy preceding ordinal and hence at most the
greedy next choice. Thus a greedy failure rules out **every** such base
sequence on that prefix with the same reset schedule. It is not merely
failure of a particular increasing-base convention.

## Paying only for new climb records

Use $X=n+1$. The actual shortcut steps become

$$
X\longmapsto\frac{3X}{2}\quad(n\text{ odd}),\qquad
X\longmapsto\frac{X+1}{2}\quad(n\text{ even}).
\tag{2}
$$

At the original odd start, inspect $k=\nu_2(n_0+1)$. Stop immediately if
$k>M$; otherwise initialize $m=k$, $b=2$, and
$\alpha=\Phi_2(n_0+1)$. Here $m$ includes the complete climb whose entrance
has been reached, not just the odd steps already traversed.

At the current odd anchor, use
[[theory/g0_cycles/L867_height_selected_word_exits/_index|L867's
height-selected word and its maximal one or two copies]], author tier 0,
to obtain the next odd endpoint $z$. The theorem closes the selected
zero-coordinate exception; it consumes L328's qualified tier-1 derivation
from Rhin, without an independent warrant here for Rhin's source proof.
These local dependencies are part of this construction's standing.

Inspect every literal value in the block, including its endpoint. Stop
at a value below $n_0$, or an odd value whose next climb exceeds $M$.
Otherwise let $m'$ be the largest climb so encountered, including the
previous $m$. If $m'>m$, replenish the budget at $z$ to
$\Phi_2(z+1)$ and set $m=m'$. Otherwise choose the greedy next base from
(1) at $z+1$. Inspecting the next climb at the endpoint is deliberate:
that climb's entrance has been reached. Interior points have smaller
remaining climb length, so they grant no additional record.

If no base is available, declare **budget exhaustion**, not descent.
With $\Omega=\omega^\omega$, every successful transition strictly lowers

$$
\mathcal R=\Omega(M-m)+\alpha.
\tag{3}
$$

At an ordinary transition $\alpha$ drops. At a record the first coefficient
drops, paying for any new $\alpha<\Omega$. These are well-founded ordinals
below $\Omega(M+1)$.

Consequently the following **unproved** condition suffices for the full
target:

> For every $n_0\geq3$ and $M$, the canonical algorithm above never exhausts
> before its descent or cap stop.

Indeed L867 makes every block finite, so an infinite surviving actual
trajectory would give an infinite strict descent in (3). A nontrivial
positive cycle has an odd global
minimum and a finite maximum climb by
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2's minimum clause]],
tier 1, so the complete condition would imply L526. No converse from the
bounded-climb theorem to this particular budget condition is proved.

The record allowance is essential to the formulation. An unreset rank
independent of $M$ that worked on every finite surviving prefix would
also forbid a trajectory with unbounded climbs. The finite record
allowance keeps that stronger assertion out of the proposed certificate.

## Comparison with the finer budget and an exact local supply

One may instead make a greedy update at every shortcut step, replenishing
at each new climb record on arrival. This uses the same initial state and
the same convention about inspecting the next climb. Between consecutive
selected endpoints the coarser budget dominates the finer one, whenever
the latter is defined. If no new record occurs, its last ordinal is an
available value below the preceding coarse ordinal, so the coarse greedy
choice is at least as large. If a record occurs, the coarse reset is
$\Phi_2(z+1)$, the largest representation of the endpoint. Induction gives
the comparison over every block. Thus non-exhaustion of the finer rule
implies non-exhaustion of the selected-exit rule. The converse is not
assumed. This is a proved weakening of the proposed sufficient condition.

For the finer rule, suppose the current ordinal is nonconstant, so
$X\geq b$. At an odd step,
substitute $2b$ into the current base-$b$ digit polynomial. If its constant
digit is $a_0$, the result is at least $2X-a_0$. Since
$X\geq b+a_0>2a_0$, this is strictly larger than $3X/2$. Thus doubling
the base supplies a strictly smaller ordinal for the new value in (2).
At an even step, keeping the same base suffices. The greedy base is no
larger than these choices.

Starting with base two, after $K$ odd steps without a record reset,

$$
b\leq2^{K+1}
\tag{4}
$$

for as long as the construction has not exhausted. Therefore a prefix
whose values all satisfy $n+1\geq2^{K+1}$ at their corresponding odd counts
has no exhaustion; induction also proves the availability needed for (4).
A record reset only improves this bound when the count is restarted.

This pays for the entire first selected exit in
[[theory/g0_cycles/L868_selected_exit_digit_regeneration/_index|L868's
all-length cap-four regeneration family]], at that claim's author tier 0.
Here $r=74+858t$ for $t\geq0$. Its start has binary height $14r$, the
complete word $W^r$ has $10r$ odd
steps, and every literal value is at least the start. For $r\geq74$,

$$
2^{10r+1}\leq2^{14r-1}\leq x_r+1.
\tag{5}
$$

The starting climb is already four and no larger climb occurs in the
word or at its endpoint. Hence the finer greedy budget remains
nonconstant throughout that entire word, without a record reset; the
selected-exit budget dominates it. The finer rule also pays for any surviving
continuation while the corresponding bound (4) remains below $x_r+1$.
This is an all-parameter necessary test passed by the construction,
not a bound on all later renewals. The remaining distance to the global
switch theorem is still substantial.

A further [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/carry_ancestry|coarsening
by carry ancestry]] pays intermediate selected exits from a persistent
integer prefix, and charges this radix budget only after that prefix
vanishes. Its budget dominates the per-selected-exit rule proved here,
so it inherits the first-word payment (5). The extra natural prefix rank
makes the held-budget transitions well-founded. Its remaining condition
is non-exhaustion at the charged packet endpoints; no converse between
the two sufficient conditions is asserted.

## Where the full proof now stops

If the current ordinal is infinite, the next positive integer always has
some admissible base. A finite current ordinal is exactly $X=n+1$.
A contracting selected exit reduces it; an endpoint at least as large
cannot be paid without a new record reset. Thus exhaustion is confined
to a noncontracting exit with finite budget, after the descent, cap and
record tests have failed. For the finer rule, the corresponding
unpayable transition is an odd shortcut step.

The last infinite layer has an exact recursion. For $X\geq4$, if the
preceding ordinal is $\omega+r$ with $r\geq1$, the greedy next ordinal is

$$
\omega+\min\!\left(r-1,\left\lfloor\frac{X-1}{2}\right\rfloor\right).
\tag{6}
$$

Indeed the possible ordinals with leading coefficient one are
$\omega+s$, where $X=b+s$ and $0\leq s<b$, so their possible remainders
are exactly $0\leq s\leq\lfloor(X-1)/2\rfloor$. Take the largest one
below the preceding ordinal. From $\omega$ the next ordinal is the finite
integer $X$.

At the first canonical entry since the last reset, the remainder is
exactly $\lfloor(X-1)/2\rfloor$: the preceding ordinal is at least
$\omega\cdot2$, so greedy maximality takes the largest available
last-layer value. Indexing subsequent endpoint values by $X_j$, the
remaining credit is $\min_{i\leq j}(i+\lfloor(X_i-1)/2\rfloor)-j$
until it reaches zero or a stop or reset intervenes. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/canonical_tail|canonical-tail
argument]] proves these statements and gives the exact failure predicate.

The deciding **finite-tail barrier** must connect that canonical entry
to the future actual trajectory, reaching the original floor or a new
climb record before an unpayable selected exit. The exact initial
remainder does not by itself bound this future lifetime. Merely knowing
the current integer, the floor and the largest climb does not supply it.

For an exact counterexample to that local relaxation, use the retained
selected-exit path above floor 827503:

$$
827503\to9554395\to6128635\to3931193\to1120735\to1278031.
$$

The largest climb is already five at 9554395, and remains five through
the displayed path, including the next endpoint climb. Assign that
state the depleted representation
$\Phi_{9554395}(9554396)=\omega+1$. The following budgets would be
$\omega$, then 3931194, then 1120736; the rise to 1278031 exhausts
them. Every literal value remains above the original floor. This is
**not** a counterexample to the canonical algorithm: the prescribed
initialization and record rule supply a larger budget at 9554395.
The example rejects an assertion quantified over arbitrary otherwise
legal local radix states and leaves the canonical-history barrier open.

For the finer rule the shorter relaxation witness is
$47\to71\to107\to161$, at floor 27 and observed climb five. Assigning
$\Phi_{47}(48)=\omega+1$ gives $\omega$, then 108, followed by
exhaustion. Again this is a depleted state, not the actual canonical
budget. The selected-exit construction does not require paying these
three intermediate updates separately.

**Post-mortem.** The literal $+1$, complete integer digits, and canonical
history must constrain the residual credit in (6). Replacing that history
by an arbitrary base recreates a false local inequality. The explicit
greedy construction is worth testing at this barrier, rather than fitting
a larger renewal count. The first-entry remainder is fixed exactly;
its relation to future exits remains unproved. No claim is made that
expressing this hard link as a deadline makes it easier.

## Earlier radix choices and boundary controls

A simpler epoch starts at base two, keeps the base at even steps and
doubles it at odd steps, stopping before an odd step with $X<b$. It
strictly lowers (1) within the epoch, but its base-two restart need not
lower the original ordinal. The actual path from 27 ends such an epoch
at 121 with base 256; every value stays at least 27, the maximum climb is
five, and $\Phi_2(122)>\Phi_2(28)$. Taking the least possible *increased*
base at each odd step, while keeping it fixed at even steps, still fails:
the epoch ends at 175 with base 309, above the same floor and at the same
climb cap. Thus merely spending less at an increasing-base reset does
not repair it.

**Post-mortem.** These failures motivated permitting base decreases at
contractions while still requiring ordinal decrease. The greedy rule
proves which choices are best, so future failures cannot be dismissed
as a poor choice of base. A new climb record is the only permitted
increase of the ordinal budget, explicitly paid by (3).

The finer rule exhausts on the trivial cycle starting at 1 and on the
positive $3n-1$ cycle through 5, using $X=n-1$ and cap two in the latter
case. The maximal-word selector has a zero-coordinate exception at
those cycles, whereas L867 excludes it for the stated positive $3n+1$
domain. Thus neither a sign-blind zero exclusion nor a proof of the
finer barrier using only $X'\leq3X/2$ and a bounded climb is valid.
Negative $3n+1$ cycles are outside the positive-digit domain. The positive rational control
through $319/13$ has no ordinary integer radix expansion and is outside
it as well. These are domain tests, not exclusions obtained from a
sign-blind theorem. There is also a stronger, fully initialized coarse
control: the positive $3n-1$ cycle through 17 has no selected zero, yet
the exact budget exhausts at its twenty-first selected exit. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/canonical_tail|complete
control]] retains floor 17, cap four and every record and greedy choice.
Thus selected zero exclusion does not repair a barrier argument based
only on the common local size inequalities.

The [local evidence](evidence/main.py) checks the exact witnesses, greedy
optimality against finite exhaustive base choices, (6), selected-exit
controls and the first literal L868 family member. Finite successes do
not establish the finite-tail barrier. No mathematical verification tier
is conferred by those author checks.
