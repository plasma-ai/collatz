---
name: theory/models_computation/L14516_finite_partitions_for_restricted_slopes
desc: |
  For class transpositions, a finite partition permuted as sets
  is decidable for slopes in powers of one integer supported
  on the full prime set, or for two primes with a one-sided
  valuation bound certified on a residue graph. The blocks
  may use arbitrary primes and need not be affine pieces.
tags: []
sources: []
id: L14516
statement: |
  Let g be a word in swaps of disjoint classes r+mZ and s+nZ
  matching equal integer quotients, 0<=r<m and 0<=s<n, fixing
  the rest. Let S be a nonempty finite set of primes supporting
  all letter moduli. In either case below it is decidable
  whether g permutes a finite partition of Z into at least two
  residue classes of arbitrary positive moduli, with or without
  the further requirement of affinity on each block. A witness
  can be produced whenever one exists.
  (i) For a given integer N>=2 with prime support exactly S,
  every branch slope of g belongs to N^Z.
  (ii) S={p,q} for distinct primes p,q and on a supplied
  S-smooth affine modulus M of g there are a sign e and
  an integer function phi on Z/MZ with
  e v_q(g'(x))+phi(g(x))-phi(x)>=0 for all x,
  where g' denotes the local rational slope. Existence of
  such a sign and function is decidable at the supplied M.
  For any S and p in S, let A be the p-exponent of a common
  S-smooth affine modulus of g and its inverse. In an exact class
  image between S-smooth classes with p-exponents a,b, if
  a is sufficiently large (effectively), lowering a to any
  integer w in [A,a] gives exactly the image class
  enlarged by lowering b to b-a+w, with all other prime
  factors unchanged.
  [map: class transpositions]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T02:22:50Z
updated: 2026-12-24T03:02:15Z
---

# theory/models_computation/L14516_finite_partitions_for_restricted_slopes

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14516_finite_partitions_for_restricted_slopes/_proof|_proof]]: Compare the forward and inverse branches on coordinate
lines. A maximum of the potential over a box controls
enlargement. Equal residues at two suffix minima force
contraction on each fiber. The remaining invariant set
admits an affine partition of bounded depth.

***

**A finite search decides the partition question in two families
with several primes. A block may meet several affine branches.**

## Statement

Write $r(m)=r+m\mathbb Z$, with $0\le r<m$. A class transposition
swaps disjoint classes $r(m),s(n)$ by matching $r+mt$ with $s+nt$
for all $t\in\mathbb Z$ and fixes the rest. Let $g$ be a finite
word in these swaps. All letter moduli have prime factors in
a given nonempty finite set $S$.

We decide whether $g$ permutes a finite partition of $\mathbb Z$
into at least two residue classes. We also decide the version
requiring $g$ to be affine on every block. In both versions we
allow arbitrary positive block moduli and can produce a partition
on a positive answer. Either of the following hypotheses suffices.

1. An integer $N\ge2$ has prime support exactly $S$ and all
   slopes belong to $\{N^j:j\in\mathbb Z\}$.
2. There are two primes $S=\{p,q\}$. On a given modulus $M$ with
   factors in $S$, the map is affine on each class. For some
   $\epsilon\in\{-1,1\}$ and integer function $\phi$ modulo $M$,
   every $x$ satisfies

$$
 \epsilon v_q(g'(x))+\phi(g(x))-\phi(x)\ge0.
$$

Here $g'(x)$ is the slope on the class of $x$. The test for
the second hypothesis is finite for given $M$. The potential
can depend on both prime coordinates.

For any $S$ there is also an effective depth threshold
for each $p\in S$. In an exact image between classes of
$S$-smooth moduli, let $a,b$ be the respective $p$ depths
(exponents in the moduli). Let $A$ be the $p$ depth of
a common $S$-smooth affine modulus for both directions.
Once $a$ reaches the threshold, enlarging the input class
by lowering its depth to an integer $w\in[A,a]$ enlarges the output
class exactly to depth $b-a+w$. All other factors stay
unchanged on each side.

## What it says

The extra affinity requirement is equivalent to finite order.
For an example distinguishing the tests, first swap $0(4)$
with $2(4)$, then $2(4)$ with $4(24)$. The slopes are powers
of six. Both parity classes are fixed as sets, yet on $0(4)$
the rule $x\mapsto6x+4$ iterates forever with strictly
increasing values from zero.

In the two-prime test the full modulus matters. Section 3
of the [proof](_proof.md) gives an infinite-order example
with a potential modulo twelve. Neither prime admits the
corresponding potential reading just that prime's digits,
even at arbitrarily large fixed depth.

## What it does not give

The decision bounds need the slope or potential hypothesis.
They do not decide the finite version for every word, the existence
of a potential at some unspecified refinement, or the version
allowing infinitely many blocks.

## What was on file and what is new

The equivalence of finite order and the affine partition
condition follows from
[[../library/kohl_2010_residue_class_simple_group/_index|Kohl (2010), §6]],
Definition 6.2 and the observations that follow. The partition
makes the cyclic subgroup tame. Every finite subgroup is tame,
and every tame subgroup of the class-transposition group is
finite. The [proof](_proof.md) also gives a direct argument.

The [[../library/kourovka_2026_notebook_unsolved_problems_group_theory/problem_21_74|wording of the question]]
does not require finiteness. For
[[problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|Kourovka 21.74(a)]],
[[theory/models_computation/L14474_two_prime_residue_partitions/_index|L14474]]
gives hardness allowing infinitely many blocks and
[[theory/models_computation/L14475_tower_moduli_for_finite_order_words/_index|L14475]]
gives large necessary moduli for finite witnesses.
[[theory/models_computation/L14476_one_prime_class_transposition_orbits/_index|L14476]]
decides both readings for one prime. Its proof in Section 6
projects the blocks and compares two classes at an outside
prime. Here intersections of projected boxes replace nested
one-prime classes. The suffix minima in
[[theory/models_computation/L14481_slope_bounds_for_periodic_groups_of_residue_class_permutations/_index|L14481]]
control affine words. That result already decides finite order
in (i). The slopes of all powers of $g$ have smaller reduced
term one, and $g$ preserves the nonnegative integers. Thus we
can search over nonzero integer powers of $g$ in both directions
for the identity or for an affine restriction that sends a class
properly into itself. Exactly one search succeeds.
Here we also decide the setwise question at infinite
order, bound the witness depths and treat returns that contract
in one coordinate on each separate fiber.

**The search behind "new".** A search on 2026-12-24 covered
the ledger, theory, research, problem pages and library cards
for class transpositions, 21.74, residue partitions, respected
partitions, zero coalescing and homothetic shells. The comparison
is internal. No literature search was made.

## Standing

Proved at tier 0. Working notes on finite partitions propose
case (i) and case (ii) with a potential depending only on the
$q$ coordinate. A mathematical reader examined the projection,
deep block and decision arguments in the notes and derived the
proof here. A separate GPT-family reader compared the one-prime results
and pointed out the inverse branch argument. That reader
also checked the use of maxima over blocks and the grid
construction, separately from the card author. Independence
from the writers of the notes is unverified. The present proof
uses a common modulus for both directions, maximizes the
potential over each block and constructs a bounded partition
on the remaining invariant set.

**Dependency roles.** Section 1 of the [proof](_proof.md)
derives the projection and outside-prime test directly, using
the method of L14476. No result on one-prime decision,
periodic groups or computed examples is needed.

## How to verify

Check the outside-prime reduction, then the two depth
inequalities using the map and its inverse. In Section 4
check nestedness when two enlarged boxes meet, including
one unchanged box. In Section 5 follow a fixed fiber on
successive returns. In Section 6 count the balls along
each coordinate line before taking the common refinement.

## Roadmap

The [[research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|modulus question at G3]]
still needs a decision argument or a hardness construction
for arbitrary finite words without the two hypotheses.
