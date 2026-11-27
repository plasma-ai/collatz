---
name: theory/g0_cycles/unit_support/L7872_coefficient_line_bound/_proof
desc: |
  Author proof with exact hypotheses, controls and limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7872_coefficient_line_bound/_proof

***

Use the exact reduced-pair decomposition of
[[theory/g0_cycles/unit_support/L7870_signature_pair_rank/_index|L7870]].
Each class has scalar value $z_j(t)=\ell_j\cdot(h_0+tz)$, an affine
function of $t$. A nonconstant such function has one zero; a constant
zero has no effect on either coordinate. Removing these at most $b$
breakpoints partitions the real parameter line into at most $b+1$
orientation intervals.

Extend the formula for the prime powers to real $t$ on one such
interval. It defines positive real functions $P(t),Q(t)$, with
$\log P(t)$ and $\log Q(t)$ both affine in $t$. At integer $t$
they are exactly the reduced pair. For offset $+1$, acceptance is

\[
 \log P(t)=\log(1+\exp(\log Q(t))). \tag{1}
\]

If $\log Q$ is nonconstant, write $\log P$ as an affine function
of $s=\log Q$. The right side $\log(1+e^s)$ is strictly convex,
with second derivative $e^s/(1+e^s)^2>0$. A strictly convex graph
meets an affine line at most twice. If $Q$ is constant, then $P$
is nonconstant and monotone, since a constant ratio was excluded;
there is at most one solution. For offset $-1$, interchange $P,Q$.

Each interval's same formulas hold continuously at its finite
endpoints. Counting endpoints in both adjacent intervals can only
increase the upper bound. Hence at most $2(b+1)$ integer parameters
are accepted. Distinct parameters have distinct ratios, so they give
distinct pairs.

Prescribing a nonzero orientation on $f$ classes restricts the real
line to an interval, possibly empty, by intersecting open half-lines
and constant-sign conditions. Those classes have no interior
breakpoints there. Only $b-f$ classes can subdivide it, proving the
refined bound $2(b-f+1)$.

## Scope of the consumer

On the ordinary eligible family, coefficient sum one and positive
dyadic weight may be imposed as additional restrictions. The evidence
checks $h=e_i+t(e_j-e_\ell)$, $j<\ell$, $-40\le t\le40$, on the
specified sources: $1152$ nonconstant lines and $93312$ parameter
positions before eligibility filtering. The maximum observed accepted
count on one line is two. This finite check does not replace the
larger proved bound.

The tested lines recover the extra path-$143$ row and all eleven
bounded outputs of the negative-offset cycle through $17$. They do
not recover the higher-arity path-$55$ row $40733\to15275$ or the
path-$2375$ row $3214483\to4821725$, which the signed-product box
checks separately. Those are exact failures of that restricted
line catalogue to exhaust the available products.

In dimension at least two there are infinitely many coefficient
lines, even inside one orientation chamber. The bound supplies
neither a global lattice-point bound on the acceptance surface nor
any lower bound. It holds for both offsets and therefore does not
itself separate the positive-unit target from the negative control.
