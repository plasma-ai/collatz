---
name: theory/g2_divergence/L14069_two_paths_along_a_critical_rotation
desc: |
  Bound returns of two scaled paths on rotation words.
  Six states exhibit frequent returns with one rotation.
tags: []
sources: []
id: L14069
statement: |
  Compare two shortcut paths X,Y with j the difference
  of their odd counts plus an arbitrary integer and
  D=3^(-j) Y-X. Suppose there is no date with j=D=0.
  If both words are factors of rotation at slope log_3 2,
  any two dates with |D|<=C are O_C(1) steps apart.
  With just X a rotation word, frequent bounded returns
  with j bounded below force repeated sign switches and
  strictly positive mean j between distant returns.
  Six states realize both signs over the critical rotation,
  returning to j=0, D=-3 at frequency 2 log_3 2-1.
  This frequency is sharp for D=-3 and D=-2 at j=0.
  Every finite schedule has disjoint positive realizations.
  From each state a further word of at most 19 steps with
  strictly positive log gain on every nonempty X prefix
  gives an actual merger for suitable realizations.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T18:10:06Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14069_two_paths_along_a_critical_rotation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14069_two_paths_along_a_critical_rotation/_proof|_proof]]: Sum an exact difference identity for the two paths. Verify two loops and their exits by affine arithmetic.

***

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Fix
$\alpha=\log_3 2$. A rotation word here has departure bits
$$
 b_i=\lfloor u+(i+1)\alpha\rfloor-\lfloor u+i\alpha\rfloor,
 \qquad 0\le i<L,\quad 0\le u<1 .
$$
Let $X_i,Y_i$ be two paths with bits $b_i,c_i$ respectively.
Start with any integer $j_0$. Set
$$
 j_{i+1}=j_i+c_i-b_i,\qquad D_i=3^{-j_i}Y_i-X_i .
$$
Assume $(j_i,D_i)\ne(0,0)$ throughout the comparison. Fix $C\ge1$.

1. If both words are rotation words, possibly at different phases,
   any two dates in $[0,L]$ with $|D_i|\le C$ are at most
   $O(C\log(2+C))$ steps apart. The bound is uniform in $j_0$.
2. Suppose only the first word is a rotation word. Mark dates
   with $|D_i|\le C$ and $j_i\ge-C$. Each interval on which $j$
   does not take both strict signs contains $O_C(1)$ marks.
   Between two marks at distance $l$ tending to infinity,
   if $j$ is nonzero on at least $\delta l$ departures for
   fixed $\delta>0$, its mean on the interval has positive
   lower limit depending only on $\delta$. A positive lower
   density of marks forces linearly many sign changes ignoring
   zeros, so this mean bound applies between the first and
   last marks.
3. With only the first rotation constraint, a schedule on six
   states has returns to $(j,D)=(0,-3)$ at frequency $2\alpha-1$
   and mean $j$ equal to $7-11\alpha$. For each of $e=-3,-2$ the
   maximum count of dates with $j=0,D=e$ in $[0,L]$ over all
   such comparisons with only the first rotation constraint is
   $(2\alpha-1)L+O(1)$. Every finite prefix of the schedule is
   realized on arbitrarily large positive paths with no common
   site even at different dates during that prefix. The first
   path contains every finite rotation word across these prefixes.
   From each state there is also a choice of continuation giving
   a common site within 19 steps. Every nonempty prefix of this
   continuation on $X$ has gain $3^{\#\text{ones}}/2^{\text{length}}>1$.

In particular, disjoint escaping paths on which all but $o(N)$
positions begin rotation words of each fixed length on both paths
have only $o(N)$ dates with $|D_i|\le C$. This holds along common
horizons, allowing any fixed initial time shifts. In the outside
component comparison of [[theory/g2_divergence/L14068_first_contact_through_a_copied_prefix/_index|L14068]]
the projection uses just such a bounded difference, as seen by
substituting the gains into (2) of the
[[theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives/_proof|proof of L14067]].
The zero-density conclusion need not control a prescribed sparse
set of cuts. The finite examples supply no pair of fixed escaping
inputs or guarantee of a first contact with a smaller start.

## Roadmap

The finite examples do not give a pair of fixed escaping inputs.
