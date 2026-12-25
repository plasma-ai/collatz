---
name: theory/models_computation/tao_power_rate/L15029_positive_series_at_square_times/_proof
desc: |
  Count nearby landing dates for a late head. For the upper
  bound sum the local estimates on a block of squares.
tags: []
sources: []
created: 2026-12-24T18:00:44Z
updated: 2026-12-24T18:00:44Z
---

# theory/models_computation/tao_power_rate/L15029_positive_series_at_square_times/_proof

***

For [[theory/models_computation/tao_power_rate/L15029_positive_series_at_square_times/_index|L15029]]
put $\lambda=\beta-1/2$ and $e_j(z)=J_j(z)-j/2$ with $J_j$
the odd count. For $j\le t=t(z)$ one has
$e_j(z)\ge wj-O(\ln(2z))$ for some $w>\lambda$.
On visitors the correction along a simple segment is bounded
by `lemma_reciprocal_bound_distinct_sites` and one takes
$w=\log_3 2-1/2$. For the full sum use $\beta\le5/8$.
A miss avoids the first 32 integers, which
reach one in at most 70 steps. Multiplying the odd factors
at most $100/33$ gives $w=\log_{100/33}2-1/2>1/8$.

For a visiting head with $t>C\ln(2z)$, choose the least $m$
with $\lambda Am^2\ge e_t(z)$. For large $C$, $m\asymp\sqrt t$,
$n\ge(1+c)t$ and $\lambda n-e_t(z)=O(m)$. For all landing dates
$l$ in a short interval $[\delta n,2\delta n]$ below $n-t$,
alternation on the pair makes the required prefix count
$k-J_{n-l}(z)=l/2+O(\sqrt l)$. The strict local estimate of
`arrival_head_rows` gives weight $\gg1/(mz)$ per date.
The starts fit below $2^n$ by $x\le 2^l z$, and labels and
dates prevent overlap. Thus the corresponding square costs
$\gg m/z$ for the head, also in the visitor sum.
Smaller times contribute a finite head moment by the power
saving on the label count. At the individual level, remove
twos, take one odd step and land. Every sufficiently delayed
visitor $x$ gives such a head $z\le2x$ with $t(z)\asymp t(x)$.
Bounded sums therefore imply $t(x)\ll x^2$ on visitors.

For the unrestricted sum use also $C'\ln(2z)\le n<t$.
The walk $2e_j(z)$ first hits $2k-n$ at $j$ between positive
constant multiples of $n$ and $\xi n$ with $\lambda/w<\xi<1$.
Shortening $j$ by the integers from zero through
$\lfloor\sqrt{n-j}\rfloor$ allows central strict arrivals of
the complementary lengths. Their total weight is $\gg1/z$,
again disjoint by label and date. This handles infinite times
and gives the logarithmic lower bound by summing $1/m$
through the indicated range. The initial loss per head is
$O((1+\ln(1+\ln(2z)))/z)$, summable by label sparsity.

For $M\le m<2M$ cut at the first minimum of $2^{l/16}T^lx$
through $n$, with site $z$ and remaining length $j=n-l$.
The contribution is at most $A_z(l,k-J_j(z))$ of L15027.
For $j<\delta n$ with small $\delta$ the grade is far above
the center and all such rows sum to $O_K(M^{-K})$ for every
$K$. For larger $j$, if $z$ is not fixed by the label,
$z>2^{\delta n/16}$ and $T^b z\ge 2^{-b/16}z$ with
$b=\lfloor\delta n/32\rfloor$. The affine bound forces
$J_b(z)\ge15b/(16\log_2 3)-O(1)$, exponentially rare by the
parity bijection on each relevant octave. This loss also
sums to every inverse power. For the remaining labels discard
$\ln z>\epsilon M^2$ by sparsity.

If $j<t-1$ then $j\ge\xi n$ costs every inverse power by the
lower excess bound with $\epsilon$ small. Otherwise for $j<\xi n$
use the majorant
$$
 (Mz)^{-1}(1+|\lambda Am^2-e_j(z)|/M)^{-K}.
$$
Sum first over the spaced centers in $m$, then over $O(M^2)$
dates. For $j\ge t-1$ replace $e_j$ by $e_t+O(1)$ and first
sum $(1+l)^{-1/2}$ over dates, at cost $O(M)$.
Both ranges thus cost $O(M/z)$ and are rapidly small for
$t<2cM^2$ with $c$ small. Assign nonunits as in L15027.
This bounds the sum of $R_m/m$ over the block by
$O(B_P(cM^2))+O_K(M^{-K})$, with the matching population.
Sum over dyadic blocks with multiplier $M^{2p}$ for the upper
bounds. For visitors only the range $j\ge t-1$ remains. The
kernel with $M=m$ after division by $m$ costs $O(1/z)$ over
all $m$ since $|\lambda Am^2-e_t|/m$ bounds a constant times
$|m-\sqrt{\max(0,e_t)/(\lambda A)}|$.

For the mean, the upper bound on the partial sum through $M$
uses the first head moment truncated at $M^2$. Apply L15028.
Conversely the asserted little-oh and the lower contribution
give $t(z)/z\ll\ln(2+t(z))$, hence $t(z)\ll z^2$.
All required squares for $z\le X$ lie below $m\ll X$.
Summing their contributions yields $U(X)=o(\ln X)$ in L15028.
