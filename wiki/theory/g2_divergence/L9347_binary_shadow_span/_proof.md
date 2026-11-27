---
name: theory/g2_divergence/L9347_binary_shadow_span/_proof
title: "Two switch directions force the span"
desc: "Exact error recurrence at arbitrarily late 01 and 10 transitions gives two inequalities whose sum is the claimed lower bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Two switch directions force the span

***

Put $\beta=q/p$. The geometric series defining $\phi_j$ converges
and satisfies

$$
\phi_j=(1-\beta)\varepsilon_j+\beta\phi_{j+1}.
$$

Both digits occur arbitrarily late, so $0<\phi_j<1$ at every
finite $j$. Consequently $e_j=(\phi_j-\varepsilon_j)/q$ is
positive when $\varepsilon_j=0$ and negative when it is 1, and
$|e_j|<1/p$. Direct substitution gives

$$
q e_{j+1}=p e_j-(\varepsilon_{j+1}-\varepsilon_j).   \tag{1}
$$

Let $a=\limsup e_j$ and $b=-\liminf e_j$. Both are nonnegative.
There are arbitrarily late transitions of each kind. At a 01
transition, $1=pe_j-qe_{j+1}$. Bounds valid sufficiently far
along the sequence, followed by their limit, give
$1\le pa+qb$. A 10 transition gives $1\le pb+qa$.
Adding yields

$$
a+b\ge\frac{2}{p+q}>\frac1p.
$$

For alternating digits, the two errors are exactly
$1/(p+q)$ and $-1/(p+q)$, proving sharpness among real binary
shadows.

Now suppose the positive integer recurrence in the statement holds.
After division by $(p/q)^{j+1}$ its increment is a summable
nonnegative geometric term, so the limit $C$ exists and its tail
is precisely $\phi_j=C(p/q)^j-y_j$. Reduction of the recurrence
modulo $q$ gives $q\mid y_j+\varepsilon_j$ because
$\gcd(p,q)=1$. Thus $(y_j+\varepsilon_j)/q$ is the displayed
integer shadow.

An eventually zero digit tail would require $q^k\mid y_J$ for
every $k$, which is incompatible with $y_J>0$.
For an eventually one tail, apply the same argument to $y_J+1$,
using $q(y_{j+1}+1)=p(y_j+1)$. Thus both symbols recur infinitely,
and the first part applies.

The switch inequalities use real symbolic dynamics only. Their
integer application uses divisibility of the one unchanged
positive integer state to exclude constant tails. This rules out
neither signed cycles nor native-five orbits: no upper bound on their
corresponding error span has been proved. For the GE application
$p=243,q=128$, no upper bound of $1/243$ for ordinary sources has
been proved either. The lemma identifies that missing input rather
than replacing it.
