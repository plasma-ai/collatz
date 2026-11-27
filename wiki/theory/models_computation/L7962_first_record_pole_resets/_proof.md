---
name: theory/models_computation/L7962_first_record_pole_resets/_proof
desc: Finite pole credits reset at the first next record across a fixed number of native steps.
tags: []
sources: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:45:00Z
---

# theory/models_computation/L7962_first_record_pole_resets/_proof

***

This is an author-recorded proof of
[[theory/models_computation/L7962_first_record_pole_resets/_index|L7962]].
Write $\lambda=\log_2(3/2)$ and fix $\epsilon<\lambda$.
For $x_B=2^B-1$, its first shortcut iterate is
$y_B=3\cdot2^{B-1}-1>x_B$. These are consecutive records relative
to the chosen initial value, and
$\log_2(y_B/x_B)\longrightarrow\lambda$.

## Necessity of the pole and positive credit

If $-1\notin S$, then for every $p\in S$ both endpoint valuations
are eventually equal to $v_2(-1-p)$. Thus $H_S(y_B)=H_S(x_B)$
for large $B$, and the claimed drift bound contradicts the limiting
logarithmic ratio.

If $-1\in S$, its valuation dominates every other pole for large $B$.
Therefore $H_S(y_B)-H_S(x_B)=-1$. The bound would require

$$
a\ge\lambda-\epsilon>0.
$$

## Missing predecessor pole at a first record

Choose $k\ge1$ with $-2^k\notin S$, possible since $S$ is finite.
Let $\ell$ be the least positive integer with $(3/2)^\ell>2^k$.
For large $B>\ell$ start at

$$
R_B=2^k(2^B-1).
$$

There are $k$ even steps followed by $\ell$ odd steps. The intermediate
odd values are $3^j2^{B-j}-1$. For $j<\ell$ their leading coefficients
are less than $2^k$, so all intermediate values are below $R_B$ once
$B$ is large. Equality of these leading coefficients is impossible by
unique factorization. The final value

$$
Y_B=3^\ell2^{B-\ell}-1>R_B
$$

is exactly the first new record, after the fixed time $k+\ell$.
For each $p\in S$,

$$
R_B-p=2^{B+k}-(2^k+p),\qquad
v_2(R_B-p)=v_2(2^k+p)
$$

for all large $B$. The excluded pole makes this value finite, so
$H_S(R_B)$ is independent of $B$ eventually. But

$$
H_S(Y_B)\ge B-\ell-c_{-1}.
$$

The logarithmic ratio tends to the finite positive number
$\ell\lambda-k$. Since $a>0$, the potential gain tends to infinity
across a fixed number of steps. This contradicts the drift bound and,
in this case, any fixed additional constant on its right side.
Both endpoint potentials are finite for all sufficiently large $B$.

## Exact instance and controls

For $k=1$, $\ell=2$, the path is

$$
2(2^B-1),\quad2^B-1,\quad3\cdot2^{B-1}-1,
\quad9\cdot2^{B-2}-1.
$$

At $B=6$ it is $126,63,95,143$. The valuation at pole $-1$ rises
from zero at the initial record to $B-2$ at the next record.

For the native controls $T_{a,c}$, put

$$
z=(2^B-c)/(a-2),\quad R=2^kz,\quad
Y=(a^\ell2^{B-\ell}-c)/(a-2),
$$

where $\ell$ is least with $(a/2)^\ell>2^k$. For $(a,c)=(3,1)$,
$(3,-1)$, or $(5,1)$ with even $B$, these are positive integer paths
for sufficiently large $B$, with the same first-record construction.
The finite evidence checks all intermediate native values. These families
are finite excursions; no control cycle is removed and no divergent
orbit is asserted.

The obstruction is uniform over initial integers. It does not refute a
bound restricted to eventual records of one fixed divergent orbit.
A successful restriction would itself require a proof connecting that
orbit to the selected record class.
