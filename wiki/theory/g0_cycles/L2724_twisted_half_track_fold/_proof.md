---
name: theory/g0_cycles/L2724_twisted_half_track_fold/_proof
desc: "Full-cover proof of legal folded endpoints, twisted seam formulas and simultaneous closure identities."
tags: []
sources: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-28T16:25:57Z
---

# theory/g0_cycles/L2724_twisted_half_track_fold/_proof

***

First $h_{i+t}=-h_i$ and
$h_{i+1}-h_i=e_{i+t}-e_i$. Hence the two tracks exchange after $t$
steps. The map $z\mapsto\max(-z,0)$ is decreasing and 1-Lipschitz,
so $\ell_{i+1}-\ell_i$ lies between $0$ and $e_i-e_{i+t}$.
Consequently $\alpha_i$ lies between the two positive integers
$e_i$ and $e_{i+t}$ and is positive. Since $r_i-\ell_i=h_i$,

$$
\alpha_{i+t}-\alpha_i
=e_{i+t}-e_i+h_i-h_{i+1}=0.
$$

Also
$\sum_{i<t}\alpha_i=a+h_0+\ell_0-r_0=a$.
Both tracks are legal on the full $2t$-cover:

$$
\alpha_i+\ell_{i+1}-\ell_i=e_i\ge1,
\qquad
\alpha_i+r_{i+1}-r_i=e_{i+t}\ge1.
$$

The edge inequalities are $q_{i+1}\ge q_i+1-\alpha_i$.
Coordinatewise minima and maxima each preserve these inequalities: take
the minimum, respectively maximum, of the two bounds at each endpoint.
The pointwise minimum of $\ell,r$ is 0 and their maximum is $H$.
Both are $t$-periodic, so they descend to legal half profiles.

When one instead wraps the first $t$ values of $\ell$, only the last
edge changes. Its endpoint is changed from $\ell_t=r_0$ to $\ell_0$,
so its exponent is $e_{t-1}+\ell_0-r_0=e_{t-1}-h_0$.
For $r$ the same computation gives $e_{2t-1}+h_0$.
The former is positive if $h_0\le0$, the latter if $h_0\ge0$.

Both need not be positive. For the word

$$
e=(1,1,1,2,1,1,1,2,\ 3,2,1,3,3,2,2,2)
$$

one has $h_0=-4$,
$\alpha=(3,2,1,3,1,1,1,2)$ and
$r=(0,0,0,0,0,2,3,4)$ over the first half. Its periodic r-wrap is

$$
(3,2,1,3,3,2,2,-2).
$$

The exact evidence additionally checks that this positive rational source
has integer U at every phase and S denominator 893. It is a counterexample
to an unrestricted algebraic seam assertion, not to an ordinary-source
half-target implication.

For the closure identities, the full-cover recurrences are

$$
2^{\alpha_i}P_{i+1}=3P_i+2^{\ell_i},\qquad
2^{\alpha_i}Q_{i+1}=3Q_i+2^{r_i}.
$$

Their twisted boundary is $P_t=Q_0$, $Q_t=P_0$. Iterating the two
recurrences over $t$ steps therefore gives

$$
2^aQ_0=3^tP_0+N(\ell),\qquad
2^aP_0=3^tQ_0+N(r).
$$

Adding gives $D S_0=N(\ell)+N(r)$, and subtracting the first equation
from the second gives $M U_0=N(r)-N(\ell)$.
At every position $2^{\ell_i}+2^{r_i}=1+2^{H_i}$, proving the other
sum identity. No separate periodic closure of the individual tracks was
used. Divisibility of this sum does not by itself imply divisibility of
one legal numerator.

All arguments here are algebraic and do not distinguish ordinary from
rational sources. They also apply to changed odd forcing after inserting
that forcing in the recurrence. They make no sign or multiplier exclusion
claim. Integrality must be supplied separately when admitting a target or
using the integer cut lower bound.
