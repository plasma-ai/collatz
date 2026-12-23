---
name: research/models_computation/tao_power_rate/late_integer_mergers
title: How late a competing source can join a parity word
desc: |
  A report on the last equal-count merger of a random parity word.
  A short block determines the displacement at its start. A longer
  block tests how long the pair can avoid a meeting. The same cost
  also gives a deterministic restriction on two fixed starts.
tags: []
sources: []
created: 2026-12-23T02:34:52Z
updated: 2026-12-23T02:34:52Z
---

# How late a competing source can join a parity word

***

The working proof *When can a new integer displacement still join?*
studies the last time a random parity word acquires a competing
source. For the positive shortcut $T(x)=(3^e x+e)/2$, $e=x\bmod2$,
write $2^lT^l x=3^j x+C_w$ on a word $w$ of length $l$ with $j$
ones. Call words of that length and count siblings if their
numerators agree modulo $3^j$. For each successive prefix $w$,
let $S_l$ consist of the integers $(C_w-C_{w'})/3^j$ over its
siblings $w'$. These are source differences at a common terminal.
Appending the same letters preserves each difference.

For independent bits of bias $\log_3 2\le q\le0.631$, the
working proof reports, uniformly in $q$ and $n\ge2$,
$$
 \Pr_q\left(S_n\ne\bigcup_{l\ge0}S_l\right)
     \ll_A \exp\left(-A n^{1/3}(\log_2 n)^{2/3}\right).
$$
It gives one $A>0$ directly. Assuming the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]],
it gives every fixed $A>0$.

## Two lengths for the same displacement

Choose a uniform sibling at length $2n$. Both words have the
original product law as marginals. If $K_l=|S_l|$, the chance
that the first meeting with equal odd counts occurs after $n$
is $\mathbb E[1-K_n/K_{2n}]$. The
[[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_index|positive moment of the class size]]
allows a bound for this sample to control the chance of even
one new sibling.

Count ones on each track from the first departure. On any
interval charge one for a position with unequal counts before
the step or with unequal letters. Charge $\log_2(1+g)$ for each
maximal remaining run of length $g$. Call the total $W$. For
blocks starting at equal counts the
[[research/models_computation/tao_power_rate/biased_affine_overlaps|description estimates for translations]]
give few displacements of low cost and little mass at high cost
for each displacement.

Take $R$ of order $n^{2/3}(\log_2 n)^{1/3}$. Controlling downward
deviations of the multiplier bounds the absolute displacement
at equal counts by $2^R$, outside a small exceptional set.
The first $n$ letters usually cost $O(R)$ after summing over
these initial displacements. Averaging gives a block of $2R$
letters starting at equal counts in the first half and costing
$O(R^2/n)$. Its description fixes the integer by its residue.
Now test every such choice on the whole suffix to $n$. Until
the first meeting a run at equal counts has length at most $R$.
This gives the first bound. For the second, the
[[theory/models_computation/tao_power_rate/L14390_late_integer_mergers/_proof|full argument in L14390, sections 6 and 7]]
excludes even $O(\log R)$ cost on any window of length $10R$
without a meeting, under the same displacement bound.

## Two prescribed starts

The working proof also gives a deterministic consequence of
the Subspace Theorem argument. If two fixed positive starts
never meet at equal counts, then
$$
                  W([0,n))/(\log_2 n)^2\longrightarrow\infty .
$$
Indeed if $W([t,2t))=O(\log t)$ on a subsequence, the long runs
retained in section 6 of the proof cover $t-o(t)$ positions.
The first begins at $t+o(t)$. Since $T(x)+1\le(3/2)(x+1)$,
the absolute displacement there is at most
$2^{(\log_2(3/2)+o(1))t}$. This gives the strict saving in (6)
of that proof, which is all the argument after trimming needs.
It follows that $W([t,2t))/\log_2 t$ tends to infinity.
For $m=\lfloor\log_2 n\rfloor$ the sum over $t=2^i$,
$0\le i<m$, is therefore $\omega(m^2)$ in cost. Cutting
at these dates adds at most $O(m^2)$, giving the assertion.

## Reading and scope

This page reports a GPT-6 working proof. The GPT-6 card author
read it and the working proof on affine overlaps in full and
derived the argument for the
[[theory/models_computation/tao_power_rate/L14390_late_integer_mergers/_index|probability estimate]].
An Opus 5.5 reader independent of the writers and the card
author checked the working argument and the estimates it needs
at slope one. A separate Fable 5.2 reader checked the derivation
for the card and the consequence for two prescribed starts.
This report has no filed verification record or tier.

The deterministic cost counts every step spent at unequal
counts. It gives no such lower bound for mismatches alone.
The probability estimate gives no last meeting bound for a
prescribed positive start.
