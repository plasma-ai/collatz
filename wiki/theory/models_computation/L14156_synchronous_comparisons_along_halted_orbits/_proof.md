---
name: theory/models_computation/L14156_synchronous_comparisons_along_halted_orbits/_proof
desc: |
  Sampling on automatic sets makes each rejected column thin.
  Choose a high part outside the finitely many rejection sets,
  then prescribe the first odd run and retain visits to the target.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/L14156_synchronous_comparisons_along_halted_orbits/_proof

***

For [[theory/models_computation/L14156_synchronous_comparisons_along_halted_orbits/_index|L14156]]
use the sampling and regular language lemmas in
`paper/parts/p06_certificates/automatic_relations.tex`.
An automatic set has a regular language of canonical base-$b$
numerals. Call it thin if its count through $X$ is $O(X^{1-\delta})$
for some $\delta>0$.

## Sampling visits

Fix $z\in U_3$ and let $f(x)$ indicate a visit to $z$ at any
time $i\ge0$. By
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
its natural mean is $d(z)>0$. See `landing_law_uses` and
`predecessor_density_bound` (b) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.

Put $t=\lfloor(\log_2 X)/2\rfloor$. For large $X$, on any
$2^t$ consecutive positive starts the upper bound in
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with $m=t$, $d=0$, $I=1$ gives failure probability $O(1/\sqrt t)$
for coalescence with the next start by time $t$. Cover $[1,X]$
by such blocks, extending the last one to full length. This gives
$O(X/\sqrt t)$ failures, as in `neighbours_coalesce` (i) of
`paper/parts/p02_two_starts/pair_law.tex`. For $x>2^t z$ both
orbits stay above $z$ through $t$ since $Tx\ge x/2$. Equal
endpoints then give equal indicators. Consequently
$$
 \sum_{1\le x<X}|f(x+1)-f(x)|\ll 2^t z+X/\sqrt t=o(X).
$$
The bounded function $f$ therefore meets the hypotheses of
`automatic_relations_sampling`. For any nonthin automatic set $A$,
`automatic_relations_regular_sets` gives $\#(A\cap[1,X])\gg X$.
Dividing the sampling error $o(X)$ by this count shows that the
proportion visiting $z$ tends to $d(z)$.

For $x>\max(z,2)$ a first visit has positive length and all its
departures exceed one. After reaching one the only possible sites
are one and two, and a start above two must pass through two before
first reaching one. Thus the same proportion holds for halted pairs
with target $z$.

## Choosing the high digits

For each $u\in U_3$ the column of rejections
$E_u=\{v\ge1:\neg R(v,u)\}$ is automatic by fixing the second word
and complementing on canonical inputs. It contains no halted
predecessor of $u$, so it is thin by the sampling result at $z=u$.
Write $m=\ell_b(u)$ for the numeral length. For $0\le r<b^m$ put
$$
 B_{u,r}=\{w\ge1:b^m w+r\in E_u\}.
$$
Each set is thin by the fixed change of scale. In a deterministic
automaton, reading the $m$ low digits of $r$ with zeros up to width
$m$ against the numeral of $u$ leaves a single state. Only this
state affects the remaining test on $w$ paired with padding. Thus
there are finitely many distinct $B_{u,r}$ even as $u,r$ vary.
Their union is thin.

Choose a large positive integer $w$ outside this union. Take $k$
least with $\beta=(3/2)^k>w$. Then $k\ge1$ and
$\beta\le3w/2<bw$. Thus $1/b<w/\beta<1$. Choose an open interval
$I$ of positive length with terminating base-$b$ endpoints and
closure inside
$$
 (1/b,1)\cap(w/\beta,(w+1)/\beta).
$$

## The first parity change

Take all sufficiently long numerals of length $m$ whose values
$u$ satisfy
$$
 u/b^m\in I,\qquad u\equiv 2^k-1\pmod{2^{k+1}},\qquad 3\nmid u .
$$
This set is automatic. The interval test uses a fixed number of
high digits and a zero test on the rest for endpoint equality.
The residue tests use fixed moduli. By coprimality of $2^{k+1}$
and three, each large length contributes
$|I|b^m/(3\cdot2^k)+O(1)$ starts. The last complete length below
$X$ alone gives positive lower density.

Write $u+1=2^k h$ with $h$ odd. The odd branch gives
$T^i u=3^i2^{k-i}h-1$ for $0\le i\le k$. The first $k$ sites
are odd and increase to the even site
$$
 v=\widehat T(u)=\beta(u+1)-1 .
$$
The fixed margin around $\beta I$ inside $(w,w+1)$ absorbs
$(\beta-1)/b^m$ for large $m$, so $\lfloor v/b^m\rfloor=w$.
With $r=v-b^m w$ we have $w\notin B_{u,r}$ and hence $R(v,u)$.
The increasing run from $u>1$ gives the halted pair $(u,v)$,
so $R(u,v)$.

For any fixed $y\in U_3$ the sampling result with $z=y$ retains
a proportion tending to $d(y)>0$ of this set with $(u,y)$ halted.
Removing $u\le y$ costs only finitely many starts. Since the run
through $v$ stays above $y$, the remaining path from $v$ has
positive length and all departures above one. This gives $(v,y)$
halted and proves the required positive lower density. Alternating
$u,v$ gives an infinite chain without transitivity.
