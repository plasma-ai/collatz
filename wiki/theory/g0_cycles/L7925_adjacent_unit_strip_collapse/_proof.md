---
name: theory/g0_cycles/L7925_adjacent_unit_strip_collapse/_proof
desc: "A cyclic strip of adjacent positive integers that is total under literal unit phase maps contains a periodic row."
tags: []
sources: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:38:31Z
---

# theory/g0_cycles/L7925_adjacent_unit_strip_collapse/_proof

***

Write $\operatorname{low}(n)=2^{\nu_2(n)}$ for positive integers.
On an adjacent pair the difference of the two images is

$$
F_\alpha(n+1)-F_\alpha(n)
=\frac{3+\operatorname{low}(n+1)-\operatorname{low}(n)}{2^\alpha}.
$$

For both images to belong to an adjacent integer pair, this difference
must be $-1,0$ or $1$.

If $n$ is odd and $k=\nu_2(n+1)$, the numerator is $2+2^k$.
It is a power of two only for $k=1$, giving $\alpha=2$ and
$n\equiv1\pmod4$. The images are increasing and adjacent.

If $n$ is even and $k=\nu_2(n)$, the numerator is $4-2^k$.
For $k=1$ this gives an increasing adjacent edge at $\alpha=1$.
For $k=2$ it gives a merger whenever $2^\alpha\mid3n+4$.
For $k\ge3$, the magnitude $2^k-4=4(2^{k-2}-1)$ is a power
of two only when $k=3$. This gives a reversing edge at $\alpha=2$.

In that last case $n=16h+8$ and the next lower endpoint is $12h+7$,
which is $3\pmod4$. The odd case shows that such an adjacent pair has
no total outgoing edge for any positive exponent. Therefore no reversing
edge occurs in a cyclic total strip. Each induced map between the two
ordered points is nondecreasing. Their composition is a nondecreasing
self-map of a two-element ordered set, which has a fixed point: either
the lower point is fixed, or it maps to the upper point, which must then
be fixed. Following it supplies the required periodic row $B$.

The three possible nonreversing types have endpoint valuations in
$\{0,1,2\}$. Put $b=\min_i\nu_2(B_i)$,
$R_i=B_i/2^b$, $q_i=\nu_2(B_i)-b$ and $y_i=R_i/2^{q_i}$.
Homogeneity gives $2^{\alpha_i}R_{i+1}=3R_i+2^{q_i}$ and

$$
2^{v_i}y_{i+1}=3y_i+1,\qquad
v_i=\alpha_i+q_{i+1}-q_i=\nu_2(3y_i+1)\ge1.
$$

The heights are canonical and at most $2$; the exponents sum to $a$.
Multiplication around the cycle gives $2^a>3^t$. Iterating the affine
equations gives $DR_0=N(q)$ with $D=2^a-3^t$,
$A_j=\sum_{i<j}\alpha_i$ and
$N(q)=\sum_{j<t}3^{t-1-j}2^{A_j+q_j}$, so full ordinary
conductor divisibility is automatic, not a truncated congruence.
The odd cycle has primitive period dividing $t$. If it contains $1$,
all its odd cores are $1$, every $v_i=2$, and $a=2t$. Thus $a<2t$
excludes the trivial cycle. Relative to a primitive source of ranks
$(2t,2a)$, the resulting primitive ranks are $(p,ap/t)$ with $p\mid t$,
strictly smaller in both entries.

Finally suppose $a<2t$ but no edge is coalescing. All edges are increasing.
If a lower endpoint is even, it must be $2\pmod4$ and its exponent is
$1$; its next lower endpoint remains even. The same reasoning continues
around the strip, with strictly increasing values, impossible cyclically.
Otherwise every lower endpoint is odd, every exponent is $2$, and
$a=2t$, again impossible. Hence a merger is necessary in this domain.

The literal merger is $(4u,4u+1)$ with $u$ odd, whose numerators both
equal $12u+4$. This is not a proof of a source-to-strip construction.
For comparison $3x-1$ also has a merger, $(3,4)\mapsto(2,2)$ at
exponent $2$, while $5x+1$ would require $2^k-1=5$ and has none.
These local comparisons do not imply a global result about either map.
