---
name: research/models_computation/firing_dependencies
desc: Firing-event dependencies and native-complement descent give exact constructions but leave the coefficient-three unit-residual exclusion open.
tags: []
sources: []
created: 2026-10-27T09:29:21Z
updated: 2026-10-27T09:29:21Z
---

# research/models_computation/firing_dependencies

[[research/models_computation/_index|..]]

[[research/models_computation/firing_dependencies/binary_packets|binary_packets]]: FIFO color projections carry an exact extra-unit phase credit; full binary packet expansion conjugates the native-complement descent.

[[research/models_computation/firing_dependencies/evidence/_index|evidence/]]: Exact finite witnesses and independently enumerated constructions for firing prefixes, native complements, failed transfers, and binary packet refinement.

[[research/models_computation/firing_dependencies/transfers|transfers]]: Exact cut, parity, common-order, reverse, recurrent-source, and native-successor transfers, with their scopes and counterexamples.

***

The target is exclusion of every nonterminal positive integer Collatz cycle
(L526). The frame is a cyclic firing network with every external input chip
retained. No cycle exclusion is obtained. The exact open step is an operation
on complete legal executions that forces a nonzero residual for production
three, dyadic thresholds, and unit input.

## Network and integrality

Let \(m\ge3\) be odd, \(a_i\ge1\), \(Q_i=2^{a_{i-1}}\), with cyclic
indices, and

\[
 (Lv)_i=Q_i v_i-mv_{i-1},\quad
 D=\prod_iQ_i-m^r>0,\quad b=Q-\mathbf1,\quad x=L^{-1}\mathbf1.
\]

A firing consumes \(Q_i\) chips at \(i\) and emits \(m\) at \(i+1\).
From the literal source \(s=b+k\mathbf1\), let \(u(k)\) be its legal
odometer, \(f(k)\) its stable state, and \(e(k)=b-f(k)\ge0\). Balance is

\[
 Lu(k)=k\mathbf1+e(k),\qquad
 e(k)=0\ \Longleftrightarrow\ kx\in\mathbb Z^r.
\]

The [[research/models_computation/outside_lookout/abelian_stabilization|cyclic
stabilization construction proves this return equivalence and the exact
rational return denominator]]. Its specialized halting and least-action
arguments are also included in
[[theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_index|L5770]].
No unexamined general abelian-network theorem is a premise.

One fixed positive integer orbit enters at \(x\in\mathbb Z^r\), equivalently
a return after one input chip per site. Its entries are odd and its
prescribed valuations are exact. A coordinate equal to 1 forces the
terminal cycle; otherwise every entry is at least 3. Rational cycles also
define these networks, but return only after \(d\) inputs, where \(d\)
is the common denominator. Such denominator clearing is not a unit return.

## Whole argument and exact standing

| Link | Standing | Statement |
| --- | --- | --- |
| S0 | Author-recorded | A hypothetical integer cycle supplies its primitive exponent profile, positive conductor \(D\), and integral \(x=L^{-1}\mathbf1\). |
| S1 | Author-recorded | Stabilizing \(b+\mathbf1\) returns to \(b\) exactly when \(x\) is integral. |
| S2 | Author-recorded | FIFO firing-event dependencies, with initial chips and new inputs separately labeled, are independent of legal firing interleaving. |
| S3 | Author-recorded | L5770 constructs all legal prefixes and the omitted part of the raw balance region; last-firing additive cuts give exactly weighted balance. |
| S4 | Author-recorded | L5772 constructs native-input coordinates for transient states and a canonical successor through each stable lattice class. In a unit return its first half is a sequence of legal chunks of the original avalanche. |
| S5 | **Open, target-equivalent** | For \(m=3\), force \(e(1)\ne0\) for every primitive dyadic profile except \((2)\), by an additional operation or invariant. No such separating transfer is proved. |
| S6 | Conditional | S5 contradicts S0–S1 and excludes a nonterminal cycle. |

The held constructions change what can be computed and compared, but do not
weaken S5. No strictly weaker keystone classification is asserted.
The [[research/models_computation/firing_dependencies/transfers|transfer
analysis gives the exact failed steps, repairs, and counterexamples]].
The [[research/models_computation/firing_dependencies/binary_packets|binary
packet analysis preserves all original source costs]].

## What the constructions establish

[[theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_index|L5770]]
identifies legal prefixes as an order-ideal region, rather than assuming
every nonnegative-state script is legal.
[[theory/models_computation/cyclic_firings/L5771_primitive_firing_odometer/_index|L5771]]
proves that nonzero odometers from initial states at most \(Q\) have
coordinate gcd one.
[[theory/models_computation/cyclic_firings/L5772_native_cube_successor/_index|L5772]]
parametrizes transient states by a native cube and gives an exact nonlinear
successor on stable lattice fibers. These are author-recorded, tier 0.

Order independence is not a linearity theorem. In particular the two
multiplier-five controls have the same abstract cokernel of order 3 and the
same unit-input class zero, but 256 and 144 legal prefixes respectively.
Thus a dependency statistic need not factor through only that abstract
group and input class. The particular additive cut does reduce to
\(Lu=k\mathbf1+e\); no barrier to every dependency statistic follows.

## Controls and unresolved transfer

| Profile or cycle | Return input \(d\) | Deciding scope |
| --- | ---: | --- |
| Production three, \((2)\) | 1 | Terminal exception; every construction must admit it. |
| Production three through \(19/5\), \(a=(1,1,3)\) | 5 | Literal unit input leaves residual \((0,0,1)\). |
| Production three through \(5/7\), \(a=(1,3)\) | 7 | Literal unit input leaves residual \((1,0)\). |
| Production five through 13, \(a=(1,1,5)\) | 1 | Subcritical integer return; defeats multiplier-independent exclusions. |
| Production five through 17, \(a=(1,3,3)\) | 1 | Same determinant as the preceding control, different dependency region. |
| Production three, \(Q=(10,2,2,2,2,4,4,2,4)\) | 1 | Positive integer return with one nondyadic threshold; defeats arguments using only evenness. |
| \(3x-1\) through 5 and 17 | not used | Positive-conductor/subcritical hypothesis fails. |

All these inputs, the schedule-gluing witnesses, and the retained descent
constructions are checked by
[[research/models_computation/firing_dependencies/evidence/_index|the local
exact evidence]]. The tests distinguish literal unit returns from
denominator-cleared returns; no density argument is substituted.

The native successor does not yet give a useful bound on its legal chunks.
Simple coordinate and chip-count ranks fail, the common-order transfer has
a central circuit, opposite FIFO ancestry is an exact dual, and retaining
all binary packets leaves the same native-complement chain under decoding.
A new operation using additional ancestry could still be meaningful.
None is constructed here, and enlarging the finite fixture searches does
not supply the missing theorem.
