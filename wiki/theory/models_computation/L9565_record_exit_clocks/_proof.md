---
name: theory/models_computation/L9565_record_exit_clocks/_proof
desc: "Exact record renewal and first-exit crossing clocks, with their global limsup and fixed-orbit rate interfaces."
tags: []
sources: []
created: 2026-10-28T14:40:00Z
updated: 2026-10-28T14:40:00Z
---

# theory/models_computation/L9565_record_exit_clocks/_proof

***

Write $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$.
A finite path ending above all its proper vertices cannot repeat: after a
repetition the future is periodic and cannot reach a new value. Thus all
maxima below are attained among finitely many paths of distinct integers.

## Renewal and crossing

For a positive-length path ending at $y$, choose its largest proper vertex
$r<y$. The suffix starting at $r$ is precisely its first-record excursion;
thus $f(r)=y$. The prefix length is at most $D(r)$, proving one inequality
in the renewal formula. Conversely, concatenate a maximizing prefix for
$D(r)$ with the actual first-record excursion. It ends at $y$, and all its
proper vertices are below $y$. Determinism prevents any repetition across
the join. This proves the formula for $D$ without changing the endpoint.

For a first-exit path at cutoff $Y$, its largest proper vertex is some
$r<Y$ and its final vertex is $f(r)\ge Y$. The same decomposition and
concatenation prove

$$H(Y)=\max\bigl(\{0\}\cup
\{D(r)+\ell(r):r<Y\le f(r)\}\bigr).$$

An exit is an odd step from an input at most $Y-1$, so its endpoint is at
most $(3Y-2)/2<3Y/2$. Its entire prefix is below that endpoint, giving
$D(Y)\le H(Y)\le\max_{Y\le z<3Y/2}D(z)$.
As $Y$ grows, $\log z/\log Y$ tends uniformly to one on this range.
Taking upper limits, including the value infinity, proves the stated
global limsup equality. This does not equate cofinal lower envelopes.

## Native endpoint residues

The only possible predecessor below $y$ is $(2y-1)/3$, which is an odd
positive integer exactly when $y\equiv2\pmod3$. This proves the zero
case and the existence of a one-step path in the other case. If
$y\equiv2,5\pmod9$, that predecessor $u$ is not $2\pmod3$ and hence
has no odd predecessor. Its even predecessor $2u$ is at least $y$.
No longer path stays below $y$, proving $D(y)=1$. In particular a record
at time at least two on one orbit must be $8\pmod9$.

## One prescribed divergent source

An unbounded integer orbit has no repetition, so it eventually leaves every
bounded interval. Let $(\tau_i,R_i)$ be its strict records. A record with
$\tau_i\le C\log_2R_i$ gives the first-exit statement at $Y=R_i$.
A first exit at $Y$ is a record $R_i\ge Y$, giving the converse. Records
give the asserted large values directly. Conversely, for a large value at
time $n$, the last record satisfies $R_i\ge x_n$ and $\tau_i\le n$;
the selected record indices are unbounded. This proves all three exact
infinitely-often statements with the same constant.

For intermediate times the last record bounds $\log_2 x_n/n$ above by
$\log_2R_i/\tau_i$. For intermediate cutoffs the first-exit record does
the same for $\log_2Y/n_x(Y)$. Records themselves attain the comparison
sequences, so the three limsups agree. Initial zero denominators are omitted.

A limsup equal to $1/C$ need not attain that boundary. The eventually
positive increasing integer sequence
$\lfloor2^{n/C}/(n+1)\rfloor$ illustrates the logical distinction;
it is not asserted to be a Collatz orbit. On an actual orbit a rate at least
$1/C$ does imply boundary attainment infinitely often for every $C'>C$.

The renewal and crossing decompositions also apply to the native controls;
they do not eliminate their cycles, which never exit above their maxima.
The overshoot constant and endpoint residues here are specific to $3x+1$.
No theorem bounding $D$ or $H$ logarithmically follows from these identities.
