---
name: theory/models_computation/tao_power_rate/L15080_optimal_lists_at_a_count_crossing/_proof
desc: |
  Restart shortly before the crossing. At a fixed
  total reverse the word, retaining the tests on all
  earlier heights. Sum the largest masses in a row.
tags: []
sources: []
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# theory/models_computation/tao_power_rate/L15080_optimal_lists_at_a_count_crossing/_proof

***

For [[theory/models_computation/tao_power_rate/L15080_optimal_lists_at_a_count_crossing/_index|L15080]]
## Restart near the threshold

Take $D=\lfloor\sqrt r\rfloor$. If $m>r+D$ use L13790
at fair cutoff $r+D$. Given the stopped fair prefix
the restart is uniform among positive integers through
$2^{r+A}$ with $D-1<A\le D$. No restriction to successful
coupling is imposed on that law. The error at fair height
$w$ is $O((1+w)^{1/4})$ off mass $o(1)$, so the true
path remains above $r$ through the restart, and the delay
$O(r^{1/8})$ cannot consume the remaining margin. After
agreement read the new date and count with the prefix
added. If $m\le r+D$ take the empty prefix and $A=m-r$.
In both cases $A\to\infty$ and $A\le\sqrt r$.

At the new crossing with count $k$ we have
$$
     n=\lceil A+\theta k\rceil,\qquad v=n-A-\theta k .
$$
The final log width is $r-v$. At each date there is
at most one count since $0\le v<1$ and $\theta>1$.
Take $n\le CA$ with $C>2/\gamma$ at cost $o(1)$.
That many parities are fair up to total error
$O(2^{CA-r})$ by the binary bijection, and a binomial
tail bounds failure to cross.

For fair binomial masses $\pi_n(k)$ and any bounded
Riemann integrable $\phi$,
$$
 \sum_{k:\,n\le CA}\pi_n(k)\phi(v)\to
                   \gamma^{-1}\int_0^1\phi(v)\,dv. \tag{3}
$$
At $z=(k-A/(2\gamma))/\sqrt A$, Stirling gives
$\sqrt A\pi_n(k)=\sqrt{2\gamma/\pi}\exp(-2\gamma^3z^2)+o(1)$
on compact sets. A Gaussian upper bound with a smaller
exponent follows from the binomial point estimate in
the center and the exponential tail outside.
The displayed Gaussian integrates to $1/\gamma$.
In each fixed positive length interval of $z$ the phases
$\{-A-\theta k\}$ are equidistributed uniformly in $A$
by irrationality. Approximate the Gaussian by step
functions and then remove its tails.

## Site masses

Read the $n$ bits backwards. The log width $l$ steps
before crossing is $r-v+l-\theta B_l$. Thus the earlier
heights impose the displayed survival tests through $n$.
For a uniform inverse word of length $n$ and count $k$,
let $g_{n,k,v}$ be the mean of $3^k$ times the indicator
of the legal root class modulo $3^k$, setting the term
to zero on a failed test. Given the fair prefix, the
joint masses at $k$ and positive $y$ are
$$
 \pi_n(k)2^{v-r}g_{n,k,v}(y)1_{y\le2^{r-v}}
$$
up to $o(1)$ in summed absolute error. Each binary class
maps onto one class modulo $3^k$. Removing the offset of
size at most $3^k$ costs $O(1)$ sites per word, for
$O(2^{CA-r})$ in total including rounding. Each word site
has coefficient $2^{-n}3^k 2^{v-r}=2^{-r-A}$.

When $n\to\infty$ and $k/n\to1/2$, the first norm of
$g_{n,k,v}-g_v$ tends to zero uniformly in $v$. Keep
only the first $L$ tests with exponentially small error
in $L$ by hypergeometric and binomial tails, since
$1/\theta>1/2$. Every fixed initial word has probability
tending to $2^{-L}$. For the remaining word use L15052
at its remaining count. Its full density converges in
first norm to the fair one by L14506. Reattaching the
initial word applies the same affine injection to both
laws, preserving the first norm. The argument also proves
uniform approximation of $g_v$ by its cylinder means at
depth $d$ by first keeping $L$ fixed. Take jointly
measurable decreasing versions in $v$ by a lower limit
of the cylinder means.

Use only those means on ordinary integers. On bounded
$z$ ranges above the error over a full period is controlled
by the first norm, and a partial period costs
$O(3^{\max(k,d)}2^{-r})$ since both densities have
mass at most one. The Gaussian tail handles all other
counts. Send $r,m-r$ to infinity first, then $d$.

## The list

By parity lifting the observation gives $y\bmod 2^b$.
Sum the top $s$ joint masses per observed row. The sum
changes by at most the summed absolute error.
The hidden restart prefix does not affect the maximizing
list in the approximating law. The global date determines
$v$ and hence all site weights up to a row multiplier.

In the class of $1\le a\le2^b$ the sites are $a+i2^b$
with $i+a/2^b\le N2^{-v}$. For fixed $c,d$ the pairs
$(a\bmod3^d,a/2^b)$ tend to the product of the uniform
laws by counting progressions, uniformly for interval
cuts. Formula (3) integrates the cylinder version of (1),
since its cell heights and its cutoffs decrease in $v$,
and there are only finitely many unit shifts at depth $d$.
The first norm estimate removes $d$ uniformly in the shift,
so (1) is continuous.

For growing $c$, each row contains $N2^{-v}3^{-d}+O(1)$
candidates of each ternary class. Thus the best sum times
$2^v/N$ differs from the cylinder analogue of $G_v(2^v\alpha)$
by $O_d(N^{-1}+|s/N-\alpha|)$. The heights are at most
$3^d$ and one can split the last class at any fraction.
The sorted heights are monotone, so (3) applies again.
Remove $d$ by first norm contraction. This includes $b=0$.

## Positivity

Taking all sites gives $\int_0^1\int g_v\,d\lambda\,dv=\gamma$.
For each $v<1$ the density vanishes off the units and is
positive almost everywhere on them. For any positive
measure subset of the units, prescribe $l$ initial zeros.
Scaling by $2^{-l}$ preserves Haar measure. The unrestricted
fair offset then assigns the set mass bounded below uniformly
in $l$ by equivalence with Haar on the units in L14506.
The conditional failure probability is at most $2^{v-l}$
by the martingale $2^{\theta B_j-j}$ on the fresh tail.
This proves positivity.

At most $\lceil2N/3\rceil$ of the $N$ indices give units,
since each step is by a unit. Equality holds on positive
measure when all $N$ are available, which occurs on
positive area near $v=t=0$. Smaller lists therefore lose
mass for every unit shift. Continuity and compactness give
a uniform gap. The strict increase of (2) follows by
positivity on the units for $v$ near zero.
