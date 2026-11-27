---
name: research/models_computation/finite_binary_carry_surgery/source_coefficient_dynamics
title: "Source coefficient dynamics and exact row rewrites"
desc: "Commuting integer source coefficients have a precise bounded exception; full row congruences and changed winding repair constructions without supplying descent."
tags: []
sources: []
created: "2026-10-27T18:07:22Z"
updated: 2026-10-27T18:11:46Z
---

# Source coefficient dynamics and exact row rewrites

***

Let $n_i$ be an actual integer source cycle at odd offset $s$, with
cyclic parity $q_i$, period $p$, odd count $k$ and maximum $M$.
Set $r=p-k$, $(Pv)_i=v_{i-1}$, $Q=\operatorname{diag}(q_i)$ and $B=P-Q$.
The target uses $s=1$ and requires a smaller nonterminal integer cycle.
All statements below are author-recorded tier 0; that selection remains
open.

## Multirow transport repairs the sparse gap restriction

Represent an actual integer label as $y=n^tv+s c$, with integer $v,c$,
and read its actual parity $e$. Then

$$v'=(B+eI)v,\qquad c'=((1+2e)c+e-q^tv)/2$$

is integral and represents the literal successor. The proof and exact
scope are [[theory/models_computation/L5219_source_multirow_transport/_index|L5219]].
Unlike a two-reference gap, this representation can absorb corrections
into additional source rows.

The coefficient matrices commute and satisfy

$$\det(zI-B)=z^r(z+1)^k-1,\qquad B^r(B+I)^k=I.$$

The scalar still records order: the formal words $01$ and $10$ differ
by $1/4$ in scalar correction. A coefficient return therefore still
requires the full fixed-point equation $D_u y=sN_u$ for label closure.
The actual capped path $198\longmapsto211$ in $24$ steps at offset
$13$ has the source type $(24,15)$ and returns its coefficient vector,
but its scalar increases by one. Its largest label is $1688<2786$.
Coefficient closure plus actual integrality and all height caps is
therefore insufficient.

There is also a successful bounded construction at the same offset.
Start at $227=358-131$, using two labels of the source through $131$,
with zero scalar. The literal output is three copies of

    (227,347,527,797,1202,601,908,454).

After $24$ steps both vector and scalar return; the vector's sum of
absolute coordinates and the scalar's absolute value never exceed
$10$. Every output label is positive and at most $1202<2786$.
This is a conditional native construction, not a unit supplier.

## The bounded raw exception

For an output word with $Z$ zeros and $O$ ones, one traversal applies
$F=B^Z(B+I)^O$ to the coefficient vector. If $rO-kZ\ne0$, then
[[theory/models_computation/L5220_bounded_source_coefficients/_index|L5220 proves]]
that raw integer coefficients stay bounded through all repetitions
exactly when the initial vector belongs to

$$\ker(B^2+B+I).$$

This kernel has dimension two if $6\mid2p-k$, and zero otherwise.
On it the coefficient group has at most six elements. The theorem
excludes rebasing and gives no scalar, positivity or height assertion.

For the offset-$119$ source through $125$, the exceptional integer
kernel has source heights $17,85$. All represented labels are multiples
of $17$, so it cannot represent the smaller heavy output through $161$.
Its full bounded graph has only $(85,187,340,170)$ and $(119,238)$,
both zero-excess cycles. For the offset-$283$ source through $821$,
$2p-k=101$, so there is no nonzero exceptional sector. Its smaller
output through $53$ has changed type. The raw vector norms after eight
traversals of that output are

    36,1000,44185,374868,31158661,1024599989,14291110367,600331418679,

while the actual starting label at each checkpoint remains exactly $53$.
The theorem, rather than that finite list, gives the boundedness exclusion.
The zero vector permits $y=s c$; at $s=1$ it alone represents every
integer if the scalar is unrestricted.

A common strictly contractive norm for all raw branch updates is also
impossible: the characteristic polynomial has a positive root $\beta$,
so $B+I$ has an eigenvalue $\beta+1>1$. This does not prohibit
state-dependent exact row rewrites.

## Whole row-lattice congruence and arbitrary winding

Put $R=2B-I$ and $D=2^p-3^k>0$. The source equations give
$n^tR=s q^t$, so for any integer $\eta$,

$$(v,c)\longmapsto(v+R\eta,c-q^t\eta)$$

preserves the actual label exactly. For $D>1$, take
$w_0=1$, $w_{i+1}=(1+2q_i)2^{-1}w_i\pmod D$ and
$\tau(v)=\sum_iw_iv_i\pmod D$.
[[theory/models_computation/L5221_row_rebasing_congruence/_index|L5221 proves the complete criterion]]

$$\delta v\in R\mathbb Z^p\iff\tau(\delta v)=0,\qquad
  \tau'=(1+2e)2^{-1}\tau.$$

For an already supplied closed output word $u$, the necessary winding
is the order of $3^{\#1(u)}2^{-|u|}$ modulo
$D/\gcd(D,\tau)$. This can escape a one-traversal obstruction without
requiring proportional types.

The complete sparse test keeps every representation
$y=x-3^az+c s$ with $|c|\le64$, at every phase of each selected known
output, and tracks its whole class $\tau$. The graph tests all possible
windings within that class:

| Offset, source, selected output | Phase/class states | Closed class orbit |
| --- | ---: | --- |
| 5, 19, 23 | 5 | cost 7, winding 1 |
| 13, 131, 227 | 243 | none |
| 119, 125, 161 | 566 | none |
| 283, 821, 53 | 2509 | none |

These exclusions concern the selected outputs and sparse bound only.
The bounded multirow example above repairs the offset-$13$ failure.
Exact row normalization and additional winding repair the offset-$119$
failure: its cycle through $161$ lifts for $3685$ traversals, or
$114235$ literal steps. Every row rewrite is solved integrally, every
scalar change is checked, every label remains at most $1960<2392$,
and the entire certificate returns. Its largest scalar magnitude is
$30221405$. L5221 records this and the smaller offset-$13$ lift.

## Why canonical normalization still needs a supplier

For a unit source and any label $y$, choose any class $0\le\tau<D$
and put $v=\tau e_0$, $c=y-n_0\tau$. Advancing the literal label and
its class, then normalizing again, is always a valid integer row rewrite.
For $1\le y<M$, these are bounded coefficients. The resulting graph
is exactly the finite extension of the entire bounded unit map by
the residue class. It lifts every existing cycle and supplies none.
Even retaining only nonzero classes when $D>1$ does not shrink the
set of represented labels.

This identifies the remaining link precisely: construct from the
complete finite unit source a restricted set of integer certificates
whose literal outputs stay below $M$, exclude $\{1,2\}$, and force
a closed orbit. A general such supplier would settle cycle exclusion
by least-maximum minimality. No weaker-keystone claim is made.
Neither optimal scalar cost, raw coefficient boundedness, arbitrary
row normalization nor changing the winding provides that restriction.

The native formulas also work for $3x-1$. For multiplier $5$, the
coefficient matrix becomes $P-2Q$, so the unit-circle equations meet
at $-1$ rather than at the primitive cube roots. These changes are
checked on all four specified control cycles. A rational unit cycle
does not supply an integer source vector: clearing its denominator
changes the injection. For example the exceptional native cycle
through $85$ at offset $119$ normalizes to the rational cycle through
$5/7$, not a unit integer output.

The [common evidence](evidence/main.py) checks all $1004$ mixed binary
patterns of lengths two through nine, $7514$ local transfer cases,
the exceptional integer kernel, all $3323$ sparse phase/class states,
and both complete canonical lifts. It uses exact arithmetic throughout.
