---
name: theory/models_computation/L14475_tower_moduli_for_finite_order_words
desc: |
  Finite-order words with letter moduli dividing 24 times a power
  of three require residue partitions with a non-elementary number
  of blocks and a non-elementary maximum modulus for finite witnesses.
  The lower bounds also hold when infinitely many blocks are allowed.
tags: []
sources: []
id: L14475
statement: |
  For d>=0 let M_d be the least power of three >=36*2^d. Put
  P_0=8, P_(d+1)=3^(P_d/4) for even d and P_(d+1)=2^(2P_d/3)
  for odd d. There are explicit finite-order permutations g_d of Z
  given by O(2^d) canonical class transpositions with all letter
  moduli dividing 24M_d. Each letter swaps r+mu with s+nu for
  all integer u, fixing the complement, with disjoint classes
  and 0<=r<m, 0<=s<n. Each g_d permutes a finite partition of Z
  into at least two residue classes. Every such permuted partition,
  even allowing infinitely many blocks, has a block of modulus
  >=M_d P_d. For d>=1 both the number of blocks and the order
  of g_d are at least 3+P_(d-1)/4. [map: class transpositions]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:46:34Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14475_tower_moduli_for_finite_order_words

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14475_tower_moduli_for_finite_order_words/_proof|_proof]]: A reversible test for one residue becomes a test for a power of
the other prime by dividing until the residue returns. Reversing
the accepting path expands every proposed block at zero.

***

**A finite-order word can require more blocks than any
fixed height tower of exponentials in its input length.**

## Statement

For $d\ge0$ take $M_d$ to be the smallest power of three at
least $36\cdot2^d$. Put $P_0=8$ and
$$
 P_{d+1}=
 \begin{cases}
  3^{P_d/4}&d\text{ even},\\
  2^{2P_d/3}&d\text{ odd}.
 \end{cases}
$$
A canonical class transposition swaps $r+mu$ with $s+nu$
for every integer $u$, fixing the complement. The classes
are disjoint and $0\le r<m$, $0\le s<n$.

There are explicit words $g_d$ of $O(2^d)$ such letters with
all moduli dividing $24M_d$. Each permutation has finite order
and permutes some finite partition of $\mathbb Z$ into at
least two residue classes. Every permuted partition into at
least two residue classes has a block of modulus at least
$M_dP_d$, even allowing infinitely many blocks and arbitrary
primes in the moduli. For $d\ge1$ the order and the number
of blocks are both at least $3+P_{d-1}/4$.

## What it says

The input takes $O((d+1)2^d)$ bits with binary integers.
The required modulus and the number of blocks both grow
faster than any elementary function of this size. We require
only that the permutation map each block onto a block. No
affinity on the proposed blocks is assumed.

## What it does not give

The size of an explicit list of blocks does not bound the
size of a compressed description from below. This leaves
open decidability for the finite reading of
[[problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|Kourovka 21.74(a)]].

## What was on file and what is new

The [[../library/kourovka_2026_notebook_unsolved_problems_group_theory/problem_21_74|note on Kohl's question]]
explains the search over finite partitions.
The [[research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|discussion at G3]]
asks for effective bounds on moduli. The construction here
rules out elementary bounds even on finite-order inputs.
[[theory/models_computation/L977_ct_cycle_finiteness_undecidable/_index|L977]]
uses two copies to encode cycle problems. Here every graph
component has bounded length at a fixed level, and the
coordinate expansion occurs along one finite path.

**The search behind "new".** On 2026-12-23 the ledger,
theory and research paths and problem pages were searched
for class transpositions, cycle finiteness, residue partitions
and 21.74. A separate Plasma AI reduction for countable
partitions excludes finite witnesses throughout its family.
The comparison is internal and makes no priority claim.

## Standing

Proved at tier 0. The alternating prime construction and
modulus bound come from Gemini 4 Neon working notes. An Astra
reader examined the argument there and supplied the stronger
induction on all input classes, including rejection. This was
a separate reading of the source, with no assumption of
independence from the writer or card author. The card author
derived the construction and induction, used a power of
three for the state labels and derived the block count and
order bounds from distances along the accepting paths.

**Dependency roles.** The two-copy permutation and the
multiplicative orders are proved directly. No computational
or external result is needed.

## How to verify

In the [proof](_proof.md), trace a failed division, a full
return and an internal coordinate outside the active coset.
Check the active no pieces before reversing any edge. Then
check the forced modulus of the block at zero and compare
forward distances on its successive images.

## Roadmap

The remaining question at G3 is whether there is any
computable bound on finite witness size.
