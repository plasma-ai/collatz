---
name: theory/models_computation/source_elimination/L14112_first_contact_with_odd_counts_separated
desc: |
  Keeping both ends of each inverse group can lose all
  smaller visitors even at exponential width by odd count.
tags: []
sources: []
id: L14112
statement: |
  For shortcut T and each eta>0 some delta>0 works for all
  large X. At least X^(1-eta) odd n<=X have distinct first
  contact sites z=T^t n>n prime to three, t>=log_3 log_2 X
  - O_eta(1). Contact means reachable from some positive x<n
  in any duration. A common interval of at least delta log_2 X
  consecutive inverse depths works. At each such depth all
  smaller visitors to z take strictly longer. Expand legal
  parents from z. Group by exact odd count and residue modulo
  2^a 3^b and keep the s smallest and s largest per group.
  Simultaneously for integers 0<=a,b<=delta log_2 X and
  1<=s<=X^delta fixed throughout each search, no retained
  state there is reachable from any positive x<n. This holds
  for one trimming at that depth and for trimming at every
  step, with or without excluding multiples of three.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14111]
created: 2026-12-19T05:40:17Z
updated: 2026-12-19T05:41:25Z
---

# theory/models_computation/source_elimination/L14112_first_contact_with_odd_counts_separated

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L14112_first_contact_with_odd_counts_separated/_proof|_proof]]: The retained words see few terminal residues.
Force every smaller arrival to encode a missed offset.

***

**Separating odd counts and keeping both extremes can still
lose every smaller visitor at the first meeting site.**

Use $T(2v)=v$, $T(2v+1)=3v+2$. First contact for $n$ is the
least $t\ge0$ such that $z=T^t n=T^m x$ for some $0<x<n$
and $m\ge0$. Call $(x,m)$ a smaller visitor at $z$.

For each $\eta>0$ some $\delta>0$ works for all large $X$.
At least $X^{1-\eta}$ odd $n\le X$ have distinct first contact
sites $z>n$ prime to three, with
$t\ge\log_3\log_2 X-O_\eta(1)$. One common interval of at
least $\delta\log_2 X$ consecutive inverse depths works.
For each depth $c$ in it, every smaller visitor has $m>c$.

Start at $z$ and expand the retained states by doubling and,
at $v\equiv2\bmod3$, also taking $(2v-1)/3$. Group by the
exact number of odd inversions and residue modulo $2^a3^b$.
Trim each group to the union of its $s$ smallest and $s$
largest values, keeping all if its size is at most $2s$.
Fix the parameters throughout a search.

Simultaneously for all integers
$$
         0\le a,b\le\delta\log_2 X,\qquad 1\le s\le X^\delta,
$$
no retained state at $c$ is reachable from any positive
integer below $n$. This holds for trimming only at $c$ and
separately for trimming at every expansion, in either case
with or without removing multiples of three before selection.
Thus even unlimited continuation time cannot rescue the search
at $z$. On the complete row each useful state has at least
$s$ strictly larger and $s$ strictly smaller competitors in
its own group.

## Roadmap

[[theory/models_computation/source_elimination/L14111_largest_ancestor_at_first_contact/_index|L14111]]
forces a largest ancestor, which survives keeping both ends.
Here its two counting estimates apply with a different
projection. A search using the original $n$ to choose other
states, comparing across counts or changing the meeting site
remains possible. The starts vary. The result does not force
contact or descent on a given orbit.
