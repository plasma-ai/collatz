---
name: theory/g0_cycles/unit_support/L14457_prime_divisors_at_nearby_rises/_proof
desc: |
  Count adjacent rises and rises separated by one halving
  exponent of two. The outer common divisors in the latter
  comparison divide five on the source side and seven on
  the target side.
tags: []
sources: []
created: 2026-12-23T04:42:46Z
updated: 2026-12-23T04:42:46Z
---

# theory/g0_cycles/unit_support/L14457_prime_divisors_at_nearby_rises/_proof

***

Use the [card](_index.md) notation. All comparisons follow from
the odd return equation.

## Short blocks

The odd sites are at least thirteen. Indeed the paths
$7,11,17,13,5,1$ and $9,7$ together with $3,5$ account for all
smaller odd starts. Thus
$$
 2^E=\prod_i(3+1/y_i)\le(40/13)^K<2^{13K/8},
$$
where $40^8<8192\cdot13^8$. This gives $H>K/8$.

Call an index with $a_i=1$ a rise. There is at least one since
$E<2K$. Partition the cyclic exponent word into blocks starting
at a rise and ending just before the next rise. A block of length
$l$ has total at least $2l-1$. Its contribution to $H$ is at
most $5l-3(2l-1)=3-l$. Thus the only positive contributions
are two from the block $(1)$ and one from the block $(1,2)$.
Writing $u,v$ for their respective counts, we get
$$
                        2u+v\ge H.
$$
In particular there are at least $H/2$ occurrences of the words
$(1,1)$ and $(1,2,1)$ combined, counting each by its first rise.

## The local primes

Adjacent sites are coprime. Each rise starts at a site congruent
to three modulo four and lands at one congruent to two modulo
three. This follows by reducing $3y_i+1=2y_{i+1}$ modulo four
and three. Prime factorization supplies a divisor from $A$ at
the source and from $B$ at the target.

For $(1,1)$ the two sources are adjacent, as are the two targets.
For $(1,2,1)$ we have
$$
 8y_{i+2}=9y_i+5,\qquad 8y_{i+3}=9y_{i+1}+7.
$$
The two sources can have no common prime in $A$ since five is
one modulo four. The two targets can have no common prime in $B$
since seven is one modulo three.

In either word the three sites $y_i,y_{i+1},y_{i+2}$ together
use at least three distinct primes of $A\cup B$. For $(1,2,1)$
take an $A$ divisor at each outer site and a $B$ divisor at the
middle site. For $(1,1)$ take an $A$ divisor at the first site
and a $B$ divisor at each of the last two. The outer common
divisor divides five by $4y_{i+2}=9y_i+5$, so it cannot include
the chosen $A$ divisor. Adjacent coprimality settles the other
comparisons.

## Counting the sites

For each $p\in A$ at least one rise of each counted word has
source indivisible by $p$. A rise belongs to at most two such
pairs of successive rises, once first and once last. There are
therefore at least $(u+v)/2\ge H/4$ such rises. The identical
count for target sites applies to each $q\in B$.

For any two or fewer prescribed primes, each counted triple
has a site with an $A\cup B$ divisor outside that set. An index
can occur in at most three triples, one for each position.
This gives $(u+v)/3\ge H/6$ sites. Since at least one word
occurs, the local comparisons also give the three cardinality
bounds directly.
