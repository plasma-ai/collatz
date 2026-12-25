---
name: theory/models_computation/tao_power_rate/L15030_selecting_one_landing_date/_proof
desc: |
  The first crossing of the required excess fixes the date.
  For all dates, the terms at the final boundary fill the
  missing Gaussian tail.
tags: []
sources: []
created: 2026-12-24T18:00:44Z
updated: 2026-12-24T18:00:44Z
---

# theory/models_computation/tao_power_rate/L15030_selecting_one_landing_date/_proof

***

For [[theory/models_computation/tao_power_rate/L15030_selecting_one_landing_date/_index|L15030]]
put $\lambda=\beta-1/2$. For a fixed head $z$,
$d=J_j(z)-\beta j$ tends to $+\infty$ on $E$ and $-\infty$
off $E$. For misses use the slope proof in L15029.
At critical slope every periodic path has strictly smaller
odd frequency by the positive correction in a lap. An escaping
path has distinct sites, hence bounded total correction by
`lemma_reciprocal_bound_distinct_sites`. Its size tends to
infinity, giving the opposite sign.

On $E$ unit steps give the crossing with $l=n-j\to\infty$.
Off $E$ there is eventually no crossing since the negative
deviation exceeds every fixed rounding error and bounded
dates cannot reach the threshold. The crossing ensures even
$l$ and gives the total odd count by addition. For fixed $z$
on $E$ all central prefixes fit under $2^n$ eventually and
the continued path avoids $1,2$. By the strict local law
`arrival_head_rows`, the normalized weight tends to $a_z$
of L15027 and is always $O(1/z)$. Sum by L14130.
The adjacent dates $l+i$ for $0\le i<\sqrt l$ yield weight
$\gg a_z$ without normalization, as in L15029. Exhaust finite
sets of such heads. For the short cutoff the crossing has
$j\ge m^2/4$. With $\gamma=1-(\log_2 3)/2$ this gives
$\log_2 x\le3\gamma m^2/4+O_z(m)$, within the cutoff by
$3^{12}>2^{19}$. If there are no misses the dyadic averages
at square dates tend to zero by the block estimate of L15029.

For the balance cut at the tilted minimum through $n$ as in
L15029. The bound on sites not fixed by the label applies
uniformly for counts at least $\beta n-O(1)$. At any fixed
point $z$ the cutoff can be removed at rapidly small total
cost: an excluded start forces $z>2^{j+g\log_2 3}\ge2^k$ by
the size formula, with prefix count $g$ and suffix length $j$.
Use the reciprocal tail on labels. Include $k_0=0$ at a cost
of $O(1/N)$ after averaging. For fixed $j,z$ the total
through $N$ before averaging is therefore
$$
 \lambda\sum_{l=0}^{L} A_z(l,k_{j+l}-J_j(z))
      +\sum_{g\ge L/2+\lambda L-d} A_z(L,g),\qquad L=N-j.
$$
The first kernel is bounded by a constant times
$(1+l)^{-1/2}(1+|\lambda l-d|/\sqrt{1+l})^{-4}/z$.
For $d>1$ sum within a factor two of $d/\lambda$ and outside
separately. For $d\le1$ the large $l$ bound is summable
directly. The cost is $O(1/z)$, as for the second row.
As $j,L$ tend to infinity the expression tends to zero when
$d\to-\infty$. For $d\to+\infty$ take any subsequential limit
$u$ of $(L-d/\lambda)/\sqrt{d/\lambda}$, allowing infinities.
The strict local law and this majorant give limits
$a_z\Phi(2\lambda u)$ and $a_z(1-\Phi(2\lambda u))$ by
Riemann sums with Gaussian density. Extend $a_z$ by zero
on nonunits. Average over $j$ and sum over the labels.
This proves the balance. Positivity gives the upper bound
for the lower limit. A nonempty invariant set contains a head
by taking an odd step after removing twos and then landing.
