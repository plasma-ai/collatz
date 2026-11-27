---
name: theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/_proof
desc: Proof of the bounded ordered Sturmian cocycle theorem and its native gap application.
tags: []
sources: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:45:00Z
---

# theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/_proof

***

This is an author-recorded proof of
[[theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/_index|L7959]].
No independent or formal verification is claimed.

## Compact survivor space

Write $X=X_\alpha$ and let $\sigma$ be its shift. Starting from an
infinite one-sided compatible trajectory, translate its time origin to
infinity and take a subsequential limit in the finite-alphabet product
space. This gives a compatible two-sided trajectory with driver in $X$.
Let $Y\subseteq X\times F$ consist of the driver and current-state pairs
that have a compatible trajectory at every integer time. Consistency on
finite windows is closed, and compactness extends consistent windows to
full trajectories. Thus $Y$ is nonempty and compact.

The skew map

$$
(w,d)\longmapsto(\sigma w,f_{w_0}(d))
$$

is a homeomorphism of $Y$. Forward states are unique; backward states
are unique because the partial maps are injective. Its projection onto
$X$ is nonempty, closed and invariant, and hence all of $X$ by minimality.

Here minimality needs only elementary irrational rotation. Every finite
factor has a phase cylinder containing an open interval. Boundary codings
are one-sided limits of such intervals. The backward translates of an
open interval under irrational rotation cover the circle; compactness
provides a finite subcover. Every factor therefore occurs with bounded
gaps in every coding, including its limits, proving minimality.

## Constant fibre cardinality and ordered graphs

Let $Y_w=\{d:(w,d)\in Y\}$. The skew map bijects $Y_w$ with
$Y_{\sigma w}$, so $n(w)=|Y_w|$ is shift invariant. It is upper
semicontinuous: since $F$ is finite and $Y$ is closed, every fibre
sufficiently near $w$ is a subset of $Y_w$. The nonempty open set where
$n$ is minimal is invariant. Its complement, if nonempty, would be a
proper closed invariant subset of the minimal system. Hence $n$ is
constant, and the subset observation shows that $Y_w$ is locally constant.

For each rank $j\le n$, let $f(w)$ be the $j$th least element of $Y_w$.
This is continuous, and strict order preservation gives

$$
f(\sigma w)=f_{w_0}(f(w)).
$$

A continuous map from a compact subshift into a finite set depends on a
fixed finite coding window $w_{[-r,r]}$.

## The circle graph has no jumps

For a nonsingular phase $\theta$, put $h(\theta)=f(w(\theta))$.
A finite coding window changes only at finitely many points
$n\alpha\pmod1$. Consequently $h$ is a step function away from those
points. Let $J$ be its genuine jump set, comparing the two one-sided
limits; isolated values do not count as jumps.

Except at the two letter-partition endpoints $0,-\alpha$, the driver
letter is constant across a point. The graph equation and injectivity give

$$
\theta\in J\quad\Longleftrightarrow\quad\theta+\alpha\in J
\qquad(\theta\notin\{0,-\alpha\}).
$$

If $j_n$ indicates membership of $n\alpha$ in $J$, then
$j_n=j_{n+1}$ unless $n=-1$ or $n=0$. Its support is finite.
Propagation from the two tails forces $j_n=0$ for $n\le-1$ and
$n\ge1$. A step function on a circle cannot have exactly one genuine
jump, so $j_0=0$ as well. Thus $h$ is constant off the partition points.

Nonsingular codings are dense in $X$. Continuity makes $f$ constant on
all of $X$, say at $d_*$. Both letters occur, so the graph equation gives
$f_A(d_*)=d_*=f_B(d_*)$. Repeating the reasoning for every rank shows
that every state in every fibre is a common fixed point. Thus every
compatible two-sided trajectory is constant, proving the theorem.

## Native gap consequence and the missing quantitative input

Both gap maps are strictly increasing on their integer domains.
$G_A(d)=d$ forces $d=0$. Restricting to any finite positive interval
therefore leaves no common fixed point. It follows that no infinite
positive critical gap trajectory can remain bounded.

Define $T(M)$ to be the greatest number of consecutive critical gap steps
with all states in $\{1,\ldots,M\}$. It is finite: arbitrarily long
confined paths would have an infinite limit in the compact phase subshift
and finite state space.

For a finite critical factor choose an interior phase $t_0$ of its cell
and put $t_j=t_0 3^j/2^{s_j}\in[1,2)$. The signed native correction
is $\delta_j=0$ at $A$ and belongs to $\{-1,0,1\}$ at $B$.
With $\Phi_j=d_jt_j$ the exact identity is

$$
\Phi_j-\Phi_{j-1}=\delta_jt_j/3,
\qquad d_j<2d_0+2j/3.
$$

If $T(M)=o(M)$, choose $M$ large enough that
$2d_0+2(T(M)+1)/3<M$. Any trajectory of length $T(M)+1$ would still
be confined to the box, a contradiction. Thus this unproved quantitative
estimate would exclude unbounded survivors too. Similarly,
$T(M)=O(\log(M+1))$ is equivalent up to constants to the uniform
logarithmic survival statement L7957: use $M=4d_0$ for large $d_0$,
and a fixed sufficiently large box for the finitely many smaller inputs.
The reverse implication follows from $d_0\le M$.

No rate for $T(M)$ follows from compactness. For comparison, the partial
translations $d\mapsto d+1$ and $d\mapsto d-1$ on an $M$-point chain
are ordered and have no common fixed point, yet a middle start survives
any prescribed driver for a number of steps proportional to $M$.
A sublinear estimate must use more than the ordered-cocycle hypotheses.

The generic theorem is not a forward Collatz bound. Its gap application
requires ordinary positive integers in a finite ordered set. The native
interpretation holds for both signs at three and preserves their cycles;
the deterministic difference map itself is unavailable at five. Neither
fact supplies the separate coefficient-three FAST estimate.
