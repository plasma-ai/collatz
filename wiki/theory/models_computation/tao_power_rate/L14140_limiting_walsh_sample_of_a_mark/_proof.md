---
name: theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_proof
desc: |
  Determine all finite block patterns by inclusion and exclusion.
  Approximate the sets by midpoints. Count gaps by Brownian
  excursions and restart at the first qualifying end.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_proof

***

For [[theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_index|the limit in L14140]]
use [[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136 for the scalar mark]]
and the Brownian calculations in
`paper/parts/p02_two_starts/spectral_sample.tex`. Local labels
refer to that file.

## 1. Which blocks are hit

Assume the finite-place rational Subspace Theorem as in L14136.
The variance $V_n=\operatorname{Var}f(x)$ tends to $V>0$ by
the case $j=n$ of its block variance formula.
Parseval on the uniform cube gives total squared Walsh mass
$V_n$ on nonempty sets, so the sampling law is defined for all
large $n$.

Fix finitely many $[a,b)$, $0\le a<b\le1$, and let $E_n$ be
the union of the integer blocks $[\lfloor an\rfloor,\lfloor bn\rfloor)$.
Refresh these bits independently to obtain $x'$. Conditioning
on the remaining bits keeps exactly the Walsh characters
disjoint from $E_n$. By conditional independence,
$$
 \Pr(A\cap E_n=\varnothing)
 =\frac{1}{V_n}\sum_{\substack{D\ne\varnothing\\D\cap E_n=\varnothing}}
         |\widehat f_n(D)|^2
 =\frac{\operatorname{Cov}(f(x),f(x'))}{V_n}.
$$
The mark is bounded and the list is fixed. Thus total variation
convergence in L14136 applies to the product of the two values.
Its limiting expectation is $w d(f^2)+(1-w)d(f)^2$ for the
common-draw probability $w$. Hence the ratio tends to $w$.

The set $K$ contains $1$ from $s=0$ and is compact by projection
of the closed set of contributing pairs $(s,r)$ in $[0,1]^2$.
The interval contributed by $s$ meets $(a,b)$ exactly when
$\gamma a<1-s<b$. Thus $w$ is the probability that $K$ avoids
the union of the open cells, as in `lem_spectral_avoidance`.
The empty list has avoidance probability one. Almost surely
$W_1\ne0$, so $0\notin K$. Zeros arbitrarily close to time zero
from the right give an interval of positive length ending at $1$.
Hence including either outer endpoint in a neighboring open
cell does not change its hit probability. These tests are
measurable by taking minima of $|W|$ on closed rational
subintervals. The tests on rational cells determine distances
to rational points, hence the random compact set.

For fixed $m\ge1$ use the cells $((j-1)/m,j/m)$, $1\le j\le m$,
and the corresponding integer blocks cut at $\lfloor jn/m\rfloor$.
Avoidance of every sublist gives convergence of the pattern of
hit blocks by inclusion and exclusion (`spectral_sample_weights`).
Replace each hit block by the midpoint of its cell. The resulting
set lies within Hausdorff distance $1/(2m)+1/n$ of $K_n$.
For $K$ the error is at most $1/(2m)$ since every point belongs
to a nontrivial interval in $K$, including at grid boundaries.
Compactness follows from the Hausdorff distance argument after
`lem_probability_compactness` in
`paper/parts/p07_machinery/probability_and_analysis.tex`.
For a continuous test use uniform continuity, first passing to
the limit on the finite patterns at fixed $m$, then sending
$m\to\infty$. This proves convergence in law.

## 2. The expected number of gaps

Write $L_t$ for the last Brownian zero by time $t$. The minimum
of $K$ is $1-L_1>0$ almost surely. For a completed excursion
$(g,g')$, $0<g<g'<1$, the consecutive left endpoints $1-g'$ and
$1-g$ leave a gap precisely if
$$
 1-g'<\gamma(1-g).
$$
The gap is then $((1-g')/\gamma,1-g)$. Indeed the right endpoint
increases weakly with the left endpoint. Every gap inside
$[\min K,1]$ arises this way by taking the nearest left endpoints
on its two sides. Immediate recurrence and $W_1\ne0$ exclude
excursions starting at zero or ending at one.

By Lévy's last-zero law, proved in `lem_reflection_zeros` (ii)
in the probability file above, $L_t$ has density
$1/(\pi\sqrt{u(t-u)})$ on $(0,t)$. For $0<a<b<s<t<1$ at most
one excursion starts in $(a,b]$ and ends in $(s,t]$. Its
probability is $\Pr(L_s\in(a,b])-\Pr(L_t\in(a,b])$. Taking the
difference of the densities on these rectangles gives the
expected counting measure of `lem_excursion_intensity`,
$$
 \frac{dg\,dg'}{2\pi\sqrt g\,(g'-g)^{3/2}} .
$$
These rectangles determine the measure and countably many
cover the triangle. For the gap count $G$ integrate from
$g'=1-\gamma(1-g)$ to $1$ to get
$$
 \mathbb E G
 =\left((1-\gamma)^{-1/2}-1\right)
       \int_0^1\frac{dg}{\pi\sqrt{g(1-g)}}
 =(1-\gamma)^{-1/2}-1.
$$
In particular $G$ is finite almost surely and $M=G+1$.

## 3. Restart after a gap

Use the restart in `spectral_sample_endpoints`. Let $\tau$ be
the first qualifying end $g'$ and set $\tau=\infty$ if there
is none. This is a stopping time. By time $t<1$ inspect the
excursions straddling rational times in $(0,t)$, testing the
inequality only for those already completed. Their union
detects every qualifying end by $t$. At $1$ take the union
over rational $t<1$.

Apply the strong Markov property at $\tau\wedge1$ and Brownian
scaling, both justified in `lem_reflection_zeros`. On $\tau<1$
the remaining motion, rescaled to unit time and divided by
$\sqrt{1-\tau}$, is fresh Brownian motion from zero. Both sides
of the gap test scale by $1-\tau$. The interval at $\tau$
extends the top of the rescaled copy to $(1-\tau)/\gamma$ and
does not change any internal gap. Thus given a first gap the
number of further gaps has the original law of $G$. Writing
$q=\Pr(G\ge1)$ gives $\Pr(G\ge k)=q^k$ for $k\ge0$ and
$\mathbb E G=q(1+\mathbb E G)$. The integral in §2 gives
$1-q=\sqrt{1-\gamma}$, which yields the stated law of $M$.
