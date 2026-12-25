---
name: theory/models_computation/tao_power_rate/L15027_delay_moments_at_four/_proof
desc: |
  Split at the first tilted minimum. The error stays near the
  date of the remaining visit. Average on a short final window.
tags: []
sources: []
created: 2026-12-24T18:00:44Z
updated: 2026-12-24T18:00:44Z
---

# theory/models_computation/tao_power_rate/L15027_delay_moments_at_four/_proof

***

For [[theory/models_computation/tao_power_rate/L15027_delay_moments_at_four/_index|L15027]]
a path first reaches $1$ at $n+2$ exactly when it is at $4$
at $n$. Indeed it must finish with $4,2,1$, since the pair
cannot be left once entered. Apply L14183 at $1$.

Write $A_z(l,g)$ for the reciprocal mass of paths with $g$ odd
steps strictly arriving after $l$ steps at $z$, so each earlier
site at distance $i$ exceeds $2^{i/16}z$. The strict rows in
`strict_bands_variation` in the article, integrated against
$1/\max(D_*z,z-U)$ with offset $U$ and absolute product
floor $D_*$, give a fair binomial recurrence with errors
$O_K((1+l)^{-K}/z)$ in sum norm for every $K$. In particular
$$
 A_z(l,g)\ll_K\frac1{z\sqrt{1+l}}
 (1+|2g-l|/\sqrt{1+l})^{-K}.
$$
For shifts of length at most half both $l$ and $|2g-l|$, use
the Gaussian bound. If the deviation is below $\sqrt{1+l}$,
use the peak bound up to half $l$. The remaining shifts cost
arbitrarily high inverse powers. At a fixed point of the label
the sum over counts tends rapidly to $a_z$ by `strict_size_law`,
with $a_z=0$ on nonunits, and is $a_z+O_K((1+l)^{-K}/z)$.

A nonunit fixed point $z$ is odd. Send it to the head $w$
reached from $Tz$ at its landing date $r$. Then $t(z)=1+r+t(w)$,
$w\le 2z\le2^{1+(r+1)/16}w$. The size formula
$Tz\ge D_* w 2^r/3^g$ implies $g\ge15r/(16\log_2 3)-O(1)$.
The point bound, summed on this flank, and injectivity of the
odd step bound the sum of $1/z$ for each $w,r$ by
$O_K((1+r)^{-K}/w)$.

Partition the starts at the label. For each fixed point with
$t(z)\le n+2$ use the row $l=n+2-t(z)$. Consequently
$$
 |L-H_n-B_P(n+2)|+|\Delta_n|
 \ll_K\sum_{z\in V,\ z\text{ a head}}\frac{(1+|n-t(z)|)^{-K}}z .
$$
The shift $r+1$ on nonunits preserves every inverse power by
convolution. The first difference includes the new initial row.

With $d_n=n^p-(n-1)^p$, the sum of $d_n B_P(n+2)$ through $N$
is the moment truncated at $N$ after subtracting three from
each time and taking the positive part. For finite $t\le2N$
the error per head in the weighted sum is
$O_p((1+t)^{\max(0,p-1)}/z)$. Absorb it at large $t$ using
$a_z\asymp1/z$ by L14130. Beyond $2N$ the error sums to $O_p(1)$.
In particular, with $M(N)=1+\sum a_z\min(t(z),N)^p$ over the
heads in $P$, for positive constants $C_p,C'_p$,
$$
 M(N)\le C_p+C'_p\sum_{n=1}^N d_n(L-H_n),\qquad
 \sum_{n\ge1}\min(n,N)^p|\Delta_n|\ll_p M(N).
$$
The second inequality follows by summing the difference
estimate with $K>p+1$. Taking limits proves both implications
from the positive deficit sum to the moment and from the
moment to the weighted variation. The mass at infinity is zero exactly when $L=\kappa d(V)$.
Telescoping to the limit proves the last implication.

For the power bound sum the difference estimate past $2N$,
splitting at $t=7N/4$. Average the deficit over $N$ through
$b=\lfloor3N/2\rfloor$ using cumulative weights
$W(j)=\exp((j-b)/\sqrt N)$ there, zero earlier and one later.
The main term sums $a_zW(t(z)-3)$ and dominates $B_P(7N/4)$.
Outside distance $N^{1/4}$ from a time the error is rapidly
small. Inside it the atom costs $O(N^{-1/2}W(t(z)-3))$ or is
exponentially small in $\sqrt N$. Absorb the summed error.
An individual delay past $2N$ with $x\le N^K$ gives a head
of size at most $2x$ still delayed at $7N/4$ for large $N$.
Remove factors of two, take an odd step and land, losing only
$O_K(\ln N)$ time. Thus $1/x\ll N^{-p}$ under the power
hypothesis, choosing $K>p$. This gives the claimed time bound.
