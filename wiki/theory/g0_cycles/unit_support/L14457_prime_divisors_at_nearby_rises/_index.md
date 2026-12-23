---
name: theory/g0_cycles/unit_support/L14457_prime_divisors_at_nearby_rises
desc: |
  A nontrivial positive cycle has two odd prime divisors
  congruent to three modulo four and two congruent to two
  modulo three. More than one site in 48 needs a prime
  outside any chosen pair in the union of those classes.
tags: []
sources: []
id: L14457
statement: |
  Let y_i be the K odd sites in a least period of a positive
  integer cycle other than the cycle through one, indexed cyclically
  with 2^a_i y_(i+1)=3y_i+1, a_i>=1. Set E=sum a_i and H=5K-3E.
  Write A and B for the odd primes dividing some y_i that are
  3 modulo 4 and 2 modulo 3 respectively. Then H>K/8. For any
  p in A at least H/4 indices i with a_i=1 have p not dividing y_i.
  For any q in B at least H/4 indices i with a_i=1 have q not
  dividing y_(i+1). For any set of at most two primes, at least
  H/6 indices i have y_i divisible by a prime of A union B outside
  that set. In particular A and B each contain at least two primes
  and their union at least three. [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:42:46Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/unit_support/L14457_prime_divisors_at_nearby_rises

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L14457_prime_divisors_at_nearby_rises/_proof|_proof]]: Count adjacent rises and rises separated by one halving
exponent of two. The outer common divisors in the latter
comparison divide five on the source side and seven on
the target side.

***

**A nontrivial positive cycle needs at least two primes in each
of the classes $3\bmod4$ and $2\bmod3$, with at least three
distinct primes between them.**

## Statement

Let $y_i$ be the $K$ odd sites of a positive integer cycle other
than the cycle through one, read in a least period. Take cyclic
indices and write
$$
 2^{a_i}y_{i+1}=3y_i+1,\qquad a_i\ge1,\qquad
 E=\sum_i a_i,\qquad H=5K-3E.
$$
Among odd primes dividing some $y_i$, let $A$ consist of those
congruent to three modulo four and $B$ of those congruent to two
modulo three. Then $H>K/8$ and
$$
 \begin{aligned}
 \#\{i:a_i=1,\ p\nmid y_i\}&\ge H/4 &&(p\in A),\\
 \#\{i:a_i=1,\ q\nmid y_{i+1}\}&\ge H/4 &&(q\in B).
 \end{aligned}
$$
For any set $F$ of at most two primes,
$$
 \#\{i:\text{some }p\in(A\cup B)\setminus F
                  \text{ divides }y_i\}\ge H/6.
$$
In particular $|A|\ge2$, $|B|\ge2$ and $|A\cup B|\ge3$.

## What it says

Each rise uses a prime of $A$ at its source and one of $B$ at
its target. More than $K/32$ rises avoid any one eligible prime
in its respective role. More than $K/48$ sites require a prime
from the union outside any chosen pair.

## What it does not give

Primes congruent to eleven modulo twelve can belong to both sets.
This gives no general exclusion of extra cycles and no increase
in the known lower bound for the total number of distinct primes.

## What was on file and what is new

[[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|L13703(a)]]
uses adjacent coprimality to restrict small total support.
[[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_index|L14036]]
bounds the period in terms of total support by counting Pell
indices. The present count concerns the residue classes of the
primes at specified rises. It uses only the odd return equation.

**The search behind "new".** A search on 2026-12-23 of the
ledger and cycle theory and research pages covered odd prime
support, singleton primes, primes three modulo four and primes
two modulo three. This is a corpus comparison only.

## Standing

Proved at tier 0 with no imported estimates. Plasma AI working
notes on prime support give the residue test for a single rise
and prohibit adjacent rises under a singleton hypothesis. A
GPT-6.2-Astra reader checked that argument. Independence from the writer
and the card author is unconfirmed. The card author derived the
residue test, added the comparison across a gap of two and
derived the frequency and support bounds below. The reading of
the notes does not cover these bounds.

## How to verify

Check the two short words in the [proof](_proof.md), particularly
which primes can divide both outer sites. Count blocks from one
rise up to the next and check the multiplicities of a site in
the resulting triples. No search is needed.

## Roadmap

The counts allow the same few primes to recur at well separated
rises. A further restriction would have to control these returns
or use sites outside the counted triples.
