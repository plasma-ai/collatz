---
name: theory/g0_cycles/L14557_sharp_excess_above_twice_the_least_odd_site
desc: |
  For a positive rational cycle let g be the gcd of its
  least period and odd count. When g exceeds one, the largest
  odd site exceeds twice the least. At critical weight the
  sharp limiting excess as g grows is one third.
tags: []
sources: []
id: L14557
statement: |
  Use T(x)=x/2 at even numerators and (3x+1)/2 at odd
  numerators on positive reduced rationals of odd denominator.
  Let n be the least shortcut period of a cycle, k its count
  of odd sites, m and M the least and greatest odd sites.
  Put g=gcd(n,k)>1, R=3^k/2^n and theta=log_2 3. Then
  M-2m > (g-1)R^2/(3(1+(g-1)R^2)). At critical weight
  k=floor(n/theta) this exceeds (g-1)/(3(g+8)).
  As n-k theta tends to zero from above, M-2m is at least
  (g-1)/(3g)-o(1), uniformly in g.
  For each fixed g>=2 there are such cycles with n tending to
  infinity, n-k theta tending to zero and M-2m tending to
  (g-1)/(3g). For some c>0 there are also lengths tending
  to infinity and critical weights with g tending to infinity
  and n-k theta tending to zero, with at least
  2^(c sqrt(n)/(ln n)^(3/2)) distinct rotation classes
  per length satisfying M-2m=1/3+o(1) uniformly. One divisor
  C of 2^n-3^k per such length satisfies log_2 C>=n-O(n/ln n)
  and divides the word numerator for every rotation in these
  classes. The numerator sums 2^i 3^(number of later ones) over
  one positions i counted from zero. Both constructions have
  only gaps of one and two steps between odd sites.
status: proved
tier: 0
depends_on: []
created: 2026-12-24T08:54:40Z
updated: 2026-12-24T08:54:40Z
---

# theory/g0_cycles/L14557_sharp_excess_above_twice_the_least_odd_site

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14557_sharp_excess_above_twice_the_least_odd_site/_proof|_proof]]: Compare odd sites at shifts of one reduced period. Pack
all their normalized values in an interval. Move one odd
departure in each repeated block to attain the bound in
the limit, preserving a common divisor across many words.

***

For a positive rational cycle with odd denominators let $m,M$
be the least and greatest odd sites. Use the least shortcut
period $n$, odd count $k$ in a period and $g=\gcd(n,k)$.
Parity refers to the numerator in lowest terms.

## The gap above twice the minimum

For $g>1$ we have

$$
       M-2m>\frac{(g-1)R^2}{3(1+(g-1)R^2)},\qquad
       R=3^k/2^n .
$$

The product of the odd return equations gives $R<1$. At
the largest possible weight $k=\lfloor n/\log_2 3\rfloor$
this bound exceeds $(g-1)/(3(g+8))$. At critical weight the
lower limit as $g\to\infty$ is at least $1/3$. Equality holds
in the limit along a sequence of cycles.

When $R\to1$, the sharp limiting lower bound at each fixed
$g>1$ is $(g-1)/(3g)$. For example, it is $1/6$ for $g=2$.
These are limits. At length 16 the ten odd sites in the example
in the paper's cycle section give $M-2m=1053/6487<1/6$.

## Shared divisibility

[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542]]
compares shifted sites and moves one departure in each block
to construct many words with $M-2m<1$. We normalize all the
shifted sites at once. Their ratios give the lower bound.
L14542 also gives one common divisor of nearly full binary length
for many rotation classes. Pairing complementary moves with unequal
periods gives $M-2m\to1/3$ and a larger family of classes with
this property. The construction concerns rational
cycles. It gives no new integer cycle.
