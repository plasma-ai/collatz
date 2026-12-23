---
name: theory/models_computation/L14474_two_prime_residue_partitions
desc: |
  For any fixed two distinct primes, deciding whether a word of
  class transpositions using just these primes in its moduli permutes
  a nontrivial residue partition is Pi^0_1-hard when infinitely
  many blocks are allowed. The reduction never admits a finite
  witness.
tags: []
sources: []
id: L14474
statement: |
  Fix any distinct primes p,q. A letter swaps r+mk with s+nk for
  all integer k and fixes the complement, with 0<=r<m, 0<=s<n,
  the classes disjoint and all prime factors of m,n in {p,q}.
  For finite words in these letters it is Pi^0_1-hard under
  computable many-one reductions to decide if the permutation
  permutes a partition of Z into at least two residue classes
  of arbitrary positive moduli, allowing infinitely many blocks.
  This holds even on a computable family with no nontrivial
  finite witness, on which every yes instance has a witness
  with block moduli supported on {p,q}. [map: class transpositions]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:44:45Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14474_two_prime_residue_partitions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14474_two_prime_residue_partitions/_proof|_proof]]: Simulate an injective computation on two counters. A return expands
an entire class. Without a return, splitting one
orbit of classes gives a partition of all signed integers.

***

**Any prescribed pair of distinct primes suffices for
undecidability when infinitely many blocks are allowed.**

## Statement

Fix distinct primes $p,q$. Write $r(m)=r+m\mathbb Z$ with
$0\le r<m$. Each letter swaps two disjoint classes $r(m),s(n)$
by matching $r+mk$ to $s+nk$ for each integer $k$, fixing the
complement. Only $p,q$ may divide $m,n$. Given a finite word,
ask whether it permutes a partition of $\mathbb Z$ into at
least two residue classes. There is no restriction on their
positive moduli or their number.

This yes set is $\Pi^0_1$-hard under computable many-one
reductions. On the family produced by the reduction there
is never a nontrivial finite witness. Every yes instance in
that family admits a partition using just the two allowed
primes in its moduli.

## What it says

A single computation determines whether a permuted partition
exists. Halting forces an expanding return at zero. Without
halting, the two ends of the computation lie in different
orbits of classes and one orbit can be split to accommodate
the expansion.

## What it does not give

This is a lower bound on decision complexity. It gives no
matching upper bound and leaves the decision problem for
finitely many blocks open. The word may have arbitrarily
many letters.

## What was on file and what is new

The [[../library/kourovka_2026_notebook_unsolved_problems_group_theory/problem_21_74|wording of Kohl's question]]
allows the unrestricted reading of
[[problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|Kourovka 21.74(a)]].
[[theory/models_computation/L977_ct_cycle_finiteness_undecidable/_index|L977]]
uses two copies of a counter computation for the cycle questions.
The [[research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|corresponding research discussion]]
records the finite reading at G3. A separate Plasma AI argument
for unrestricted partitions uses a divisibility test at unbounded
counter values and several primes. Here the two primes can be
prescribed, even both odd, and the reduction uses nonhalting
from a single input.

**The search behind "new".** On 2026-12-23 a search of the
ledger, theory and research paths and the class transposition
problem pages covered class transpositions, residue partitions,
cycle finiteness and 21.74. The comparison included the separate
argument for countable partitions. This is a corpus comparison
without a claim of priority.

## Standing

Proved at tier 0. The construction for primes two and three
comes from Gemini 4 Neon working notes. An Astra reader
examined that version, identifying two reverse guards needing
repair. This was a separate reading of the source, with no
assumption of independence from the writer or card author.
The card author derived the simulation and partition argument,
including the general pair of primes, the use of spare classes
to force the state modulus and the exclusion of finite witnesses.

**Dependency roles.** The two-copy method of L977 is derived
here in the form needed. No result about mortality or periodicity
of reversible machines is assumed.

## How to verify

In the [proof](_proof.md), check disjoint incoming rules at
the history and division loops. Verify the coordinate classes
for negative indices and the two missing sides of the added
swap. Then follow the block of zero and its exact modulus.
There is no finite search premise.

## Roadmap

Determine an upper bound for the unrestricted decision problem
and resolve the finite reading of 21.74(a).
