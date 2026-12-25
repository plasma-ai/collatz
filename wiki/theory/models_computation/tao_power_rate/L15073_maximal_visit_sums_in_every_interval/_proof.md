---
name: theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_proof
desc: |
  The image count bounds starts with little contraction.
  Cut a path where its inverse multiplier, penalized
  by time, first reaches its maximum.
tags: []
sources: []
created: 2026-12-25T01:26:07Z
updated: 2026-12-25T01:26:07Z
---

# theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_proof

***

For [[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]]
## A finite test on every interval

Write $\theta=\log_2 3$, $R_i=2^i3^{-J_i}$ for $J_i$ odd
departures in $i$ steps. Use $k,s$ in L15072 and choose
$0<e<\min(1/4,1-g-s)$. We have
$$
 R_iT^ix=x+\frac13\sum_{j<i,\ T^jx\ {\rm odd}}R_j .
$$
In any interval of $2^L$ positive integers, at most
$O(2^{(1-g)L})$ starts have $R_i\le2^{eL}$ through
$i=kL$. Indeed for large $L$ there are at most $2^{sL}$
final pairs, and at most $1+kL2^{eL}/3$ starts per pair.
Also any segment of distinct sites meets an interval
of $Y$ consecutive positive integers in $O(Y^{1-g})$
sites. Take $L=\lceil\log_2 Y\rceil$, omit the final
$kL$ sites and count distinct images under $T^{kL}$.
The cases of bounded $L$ are immediate. In particular the
reciprocal sum over the whole segment is bounded by
a geometric sum.

## A normalized record count

Fix $0<a<\min(e/k,1/16)$ and put $D_i=\log_2 R_i-ai$.
Let $A_z(t,q)$ consist of starts with
$T^t x=z,J_t=q,D_t>D_i$ for all $0\le i<t$. Include
the empty record. Put $R=2^t3^{-q}$ and
$L_z(t,q)=\#A_z(t,q)/R$. Uniformly in $z$,
$$
 \sum_q L_z(t,q)\ll1,\qquad
 \#([1,X]\cap\bigcup_{t,q}A_z(t,q))\ll X/z.
$$
Here is the argument. A nonempty cell has $R\ge2^{at}$
and $R(z-C_a)\le x\le Rz$ with $C_a=1/(3(2^a-1))$
by summing $R_i/R\le2^{-a(t-i)}$.

On each cell the sum of $3\mathbf1_{x\equiv2\bmod3}-1$
is $O(R(1+t)^{-4})$. For large $t$ put $r=\lfloor at/4\rfloor$.
Within the enclosing positive interval retain only the
final state and the tests at $r\le i<t$. This depends
only on $(T^r x,J_r)$ so T1 in the sum form
`ternary_digits_interval_sum` in
`paper/parts/p07_machinery/ternary_digits.tex` costs
$O(Rt^{-4}+2^r)$. An erroneous inclusion requires
$D_i\ge D_t>D_{2r}$ for some $i<r$. Hence the proportion
of odd steps from $i$ to $2r$ exceeds $(1-a)/\theta>1/2$.
Summing binomial tails over $i$ in complete periods
of $2^{2r}$ gives exponentially small proportion.
A final incomplete period costs at most $2^{2r}\le R2^{-at/2}$.
Bounded times follow from the interval length.

Deleting the initial step preserves the record property.
An even predecessor has relative weight $1/2$, and an
odd one has weight $3/2$ precisely on class two modulo
three. Thus $L_z(t+1,q)$ is at most the mean of the
entries at $(t,q),(t,q-1)$ plus $O((1+t)^{-4})$.
Take error zero off the new row. The error sums over
rows and counts. Hence the array is majorized by the
convolution of a positive bounded mass with
$2^{-t}\binom tq$. Each binomial row has mass one.
Each strip of width one in $t-\theta q$ has bounded
mass by `walk_averaging` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`,
with the sign reversed. Both bounds pass to convolution.
When $z\ge2C_a$ and $x\le X$ we have $R\le2X/z$.
Restoring $R$ on successive unit strips below this limit
in logarithmic scale gives a geometric sum. For smaller
$z$ count at most $X$ distinct starts.

## The two cuts

If $M(x)\ge m$ then
$D_i(x)\le\log_2(x/m)+i/(3m\ln2)-ai$ by the product
of the odd corrections. For large $m$ cut at the first
global maximum. The cut site $z\ge m$ satisfies
$D_i(z)\le0$ forever. In each octave $[Z,2Z)$ the
finite test thus leaves $O(Z^{1-g})$ sites, since $ak<e$.
Each accounts for $O(X/Z)$ starts. Sum from the octave
containing $m$. Bounded $m$ costs only a constant.

For the first visit to $y$, cut at the first maximum
through that visit. Write $z\leadsto y$ when $r=t_y(z)$
is finite and $D_i(z)\le0$ through $r$. Then
$$
                  W(y)\ll\sum_{z\leadsto y}1/z .
$$
The cutoff estimate for records proves this for the
first supremum. At a fixed arrival time $n$ the prefix
has length $t=n-r$. For these first visits $x/(R_tz)$
is bounded below by a positive absolute constant, by
the product over odd departures and the bounded reciprocal
sum on distinct segments. Apply $1/x\ll1/(R_t z)$ before
enlarging the count to the full record row. This gives
the other supremum.

## Summing over targets

In an octave with $Z=2^L\ge2$, for $r\ge kL$ the same
$O(Z^{1-g})$ starts $z$ work for all targets. Each has
$O(Y^{1-g})$ distinct first visits in $I$. For shorter
paths fix $r,J_r$. Then $0\le R_ry-z\ll2^{ar}\le Z^{1/4}$
and $R_r\le Z^{1/4}$. At one target the short paths cost
$O((1+\log Z)^2 Z^{-3/4})$ including all pairs.
At all $y$ in the interval the possible starts lie in
an interval of length $O(Y Z^{1/4})$ at a fixed pair.
Each $z$ gives just one output at that date. This costs
$O((1+\log Z)^2\min(1,Y Z^{-3/4}))$ altogether on the octave.
Handle $Z=1$ directly by the distinct visit count.
For one site sum from the octave of $m_y$. For the
interval split the short path sum at $Z=Y^{4/3}$ for
$O((1+\log Y)^3)$ in total. Sum the resulting interval
bound over target octaves after dividing by their lower
endpoints to get the last estimate.
