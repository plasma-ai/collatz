---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/moving_windows
desc: Moving pd windows preserve fixed-term quantifiers; a growing-term arithmetic inequality remains open.
tags: []
sources: []
created: 2026-10-26T22:50:00Z
updated: 2026-10-26T22:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/moving_windows

***

[[theory/g1_tower/L3199_moving_pd_window_bound/_index|L3199]]
applies the fixed-term theorem at the actual moving bank. For each fixed
$k$, the next $k$ pd anchors fit eventually in
$(c_i,c_i+31\log_2(x_{c_i}+1)]$. This forces an increasing count in those
state-sized windows. Its additive constant still depends on $k$.

The minimum-depth consequence is

$$
\log_2(x_{c_i}+1)\ge
\frac{k}{30.45}\min_{1\le j\le k}d_{i+j}-O_k(1).
$$

Only under eventually nondecreasing depths does this imply that state
bit length divided by the next depth tends to infinity. Under
$\log_2(x_{c_i}+1)\le\gamma\log_2c_i$, the conclusion is the double limit
$\lim_{k\to\infty}\limsup_{i\to\infty}\min_{j\le k}d_{i+j}/\log_2c_i=0$.
A zero limit in each fixed window does not follow. Irregular large
depth spikes remain in the residual problem.

## Open growing-term inequality

Use the notation of
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]]:
an actual anchor with $y_{c_0}=2^{d_0}m_0$, any $k$ later selected
anchors, $F=\sum_{\ell=1}^k d_\ell$,
$N=e(c_k)-e(c_0)$, and $w=\log_2 3$.
The following assertion, denoted $\Sigma$, is **open**:

There are an absolute $C$ and constants $C'(\epsilon)$ such that for all
these integer-orbit configurations,

$$
wF-(w-1)N
\le C\sum_{\ell=1}^k\log_2(d_\ell+1)
 +(1+\epsilon)\log_2m_0+\epsilon w(N+d_0)+C'(\epsilon).
$$

The missing input is a uniform arithmetic loss after eliminating all
intermediate banks, with no hidden term-count dependence in $C$.
L1452 supplies only fixed-$k$ constants.

This inequality would imply L527. Indeed, on sufficiently late consecutive
pd anchors all selected depths exceed a threshold $s$. Since
$\log_2(d+1)/d$ tends to zero, choose $s$ so the first sum is at most
$\eta F$ with arbitrarily small fixed $\eta>0$. The complete-gap bound
gives $F>(2/5)N$. For small enough $\eta,\epsilon$,

$$
\bigl(1-3w/5-2\eta/5-\epsilon w\bigr)N
\le (1+\epsilon)\log_2m_0+\epsilon w d_0+C'(\epsilon).
$$

The coefficient is positive. At one fixed starting anchor the right side
is fixed, while the number of later consecutive pd anchors can tend to
infinity and $N\to\infty$. This is a contradiction. No converse or
strict-weakness classification for $\Sigma$ is established.

## Finite calibration and its limits

For $\epsilon=.01$, the evidence visits distinct prefixes from
$27$, $63728127$, $7887663552367$, $2^{40}-1$, and $3^{25}$.
At each available anchor it selects the next $k=1,2,4,8,16,32$
anchors, using both all anchors and pd-only selections. The pd labels
include the subsequent cycle in the suffix-maximum comparison, while only
pre-cycle anchors are selected. There are 5289 tested windows.

The largest floating ratio of the excess above the terms not containing
$C$ to $\sum\log_2(d_\ell+1)$ is about $1.130465$.
This is a calibration, not a certified constant, an H1 sample, or
evidence of a term-count-uniform theorem. No conclusion depends on the
floating comparison being an exact upper enclosure.
