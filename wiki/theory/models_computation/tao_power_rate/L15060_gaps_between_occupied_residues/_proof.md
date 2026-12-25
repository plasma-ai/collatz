---
name: theory/models_computation/tao_power_rate/L15060_gaps_between_occupied_residues/_proof
desc: |
  Remove intercepts by a common-input coupling. A
  finite sample of coalescing paths attains the limiting
  intensity. Trace gaps back along the dual walks.
tags: []
sources: []
created: 2026-12-24T23:44:42Z
updated: 2026-12-24T23:44:42Z
---

# theory/models_computation/tao_power_rate/L15060_gaps_between_occupied_residues/_proof

***

For [[theory/models_computation/tao_power_rate/L15060_gaps_between_occupied_residues/_index|L15060]]
## Comparison

Start with the label of the word at a Haar binary input $U$.
At $Q=J_k(U)$ the intercepts in the proof of L15059 are
$h_d=b_{d-Q}-3^db_{-Q}$. Their relative intercepts are
integral and bounded as required there. At position $j$ the
multiplicity $M_j$ is the number of $d$ for which
$$
 I(d)=d+J_k(3^d U+h_d)-Q=j.
$$
Indeed let $w$ be the true word at $U$, take a candidate
$v$ of count $p=Q+j-d$ and put $L_j(v)=N(v)+3^pb_{j-p}-b_j$.
Lift $V_0$ to $L_0(w)$ and iterate in $\mathbb Z[1/3]$.
For $X_d=3^dU+h_d$ we get
$$
 L_j(v)-V_j=2^k\big(v(X_d)-3^j w(U)\big).
$$
The two values on the right are in $\mathbb Q_2$. The
terms in $U$ cancel so the difference is rational.
Divisibility of the left side by $2^k$ at two says
exactly that $v$ is the true word of $X_d$.

Each index coalesced to $d$ through half time also contributes
there, so by the fixed class estimate and binomial selection
argument of L15059 the $a$th moments of $\sqrt k/M_{I(d)}$
are uniformly bounded for $1<a<3$.

Compare each index to its untranslated version on the same
$U$. Up to $C\sqrt{k\ln k}$ in absolute value the pair
bound at equal counts, transferred over $O(\sqrt{k\ln k})$
possible central counts as in L15059, gives a failure
probability $O(k^{-1/4}(\ln k)^{3/4})$ per index. Outside
this range a hit in the window needs a count deviation
of at least $|d|/4$. Summing even over the $k+1$ tables
and the $O(k)$ possible indices costs $O(k^{-2})$ for
large $C$. Thus the expected sum of changes of multiplicities
in absolute value, divided by $\sqrt k$, is
$O_\epsilon(k^{-1/4+\epsilon})$. A lost hit changes every
index there. Weight changes by $1/M_{I(d)}$ on the side
with the hit. Hölder gives $O_\epsilon(k^{-1/6+\epsilon})$
for the expected number of changed hits, with $a$ close
to three.

To sample an occupied point uniformly use density proportional
to $1/X$ with $X=M_0/\sqrt k$. For the two phases together
the contribution to the first norm of the difference of
these weights from either $X<k^{-1/16}$ is
$O_a(k^{-(a-1)/16})$, using the larger inverse there.
Elsewhere multiply the bound for the change of $X$ by
$k^{1/8}$. Both normalizers tend to $2/\sqrt\pi$.
Another application of Hölder to the event of a changed
hit gives the stated rate.

## The zero phase

Before conditioning take $V_0=-U$ uniform modulo $2^k$.
The set of hit indices is the image of
$d\mapsto d+J_k(3^dU)$ by parity inversion.
Subtract $k/2$ and divide by $\sqrt k$. The expected
number of points on an interval of length $l$ tends
to $2l/\sqrt\pi$ by stationarity and L15059.
For a fixed finite sample of indices the endpoints converge
to coalescing Brownian motions of variance rate $1/4$ at
time one by `tracks_coalescing_rows`. Equality indicators
converge jointly. Full coalescence by L14135 accounts for the
whole Brownian mass of equality, the upper bound by closedness.

Use a grid of starts of spacing $u$ with independent uniform
shift, rounded to the mesh. First pass to the limit on a
finite grid, then extend it both ways. Counting a new endpoint
only when it differs from its left neighbor gives expected
count $l(1-E(u))/u$ by reflection and integration over the
shift. The limit as $u$ decreases to zero reaches the full
intensity, bounding the probability of missing any point in
a bounded interval by a difference tending to zero.

For $x_1<x_2<x_3<x_4$ the limiting probability of missing
both intervals between the first and last pairs is
$E_{12}E_{34}-E_{13}E_{24}+E_{14}E_{23}$ with
$E_{ij}=E(x_j-x_i)$. To see this, trace gaps backwards in
the coalescing fair walk approximation on the even
space-time lattice. A gap at $y$ comes from $y$ minus
the previous arrow at $y$. This gives the same coalescing
law. Forward and backward probabilities converge by the
invariance principle, since Brownian paths cross immediately
after hitting. In the dense limit both dual pairs must meet.
Replace distances in the formula by distances divided by
the square root of time. The expression solves the heat
equation with generator $\sum_i\partial_i^2/8$, vanishes
at zero time in the interior and reduces at collision to
the remaining pair probability. Stop at first collision
to get the formula. One interval uses just reflection.

With $[0,u]$ occupied and adjacent intervals empty up to
$-r,s$, subtract the probability of missing the whole.
The limit is
$$
 E(r)E(s-u)-E(r+u)E(s)+E(r+s)(E(u)-1).
$$
Its derivative at zero is $2G(r,s)/\sqrt\pi$. Moving either
outer endpoint by $u$ leaves this derivative unchanged.
Middle counts of two or more contribute $O(u^3)$ by
subtracting $1-E(u)$ from the expected count. Divide by
the expected middle count and use stationarity to condition
at a hit. With one gap the same argument differentiates
$E(s-u)-E(s)$ instead.
