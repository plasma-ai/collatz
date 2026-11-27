---
name: theory/models_computation/L7955_mechanical_window_depth/_proof
desc: |
  Proof of L7955, with its hypotheses, controls and exact limitations.
tags: []
sources: []
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T16:26:47Z
---

# theory/models_computation/L7955_mechanical_window_depth/_proof

***

Use the family and pure inverse heights of
[[theory/models_computation/L7952_guarded_mechanical_blocks/_index|L7952]],
which give $0<H_j<3\log_2 a-2$ at every nonempty prefix.
Write $L=\log_2 a=t+\beta$ with $t=\lfloor L\rfloor$.

## Counting windows on one literal path

A length-$K$ factor of the mechanical driver is determined by a phase
$\theta\in[0,1)$ and the $K$ discontinuities of
$\lfloor\theta+j\beta\rfloor$, $1\le j\le K$. Thus there are
at most $K+1$ driver factors. Each contains at most
$r=\lceil K\beta\rceil$ blocks of length $t+1$; all other
blocks have length $t$. Choosing the one odd inverse position in each
block gives at most $B_K=t^{K-r}(t+1)^r$ full native codes per driver.

The entering values of block windows are distinct positive integers
below $y$, because a literal path is injective. A full window with
$K$ odd inverse steps and total length $s$ satisfies

$$
a^K z_{\rm out}=2^s z_{\rm in}-cR.
$$

It fixes $z_{\rm in}$ modulo $a^K\ge y$. Consequently the same
full code cannot occur at two actual window entrances. If $q\ge K$
there are $q-K+1$ windows, so

$$
q-K+1\le(K+1)B_K.
$$

The case $q<K$ is immediate. Since $r=K\beta+O(1)$ and
$a^K<ay$, this proves the power estimate with the stated $\delta$.
Moreover $t<a$ and $t+1<a$ for every odd $a\ge3$, so $\delta<1$.
At $a=3$, $t=1$ and $\delta=(L-1)/L$.

## Large minimum in this restricted family

For inverse bits $b_j$, let $K_j=\sum_{i\le j}b_i$ and
$H_j=K_jL-j$. Direct substitution in the inverse affine recurrence
gives, for $c=1$,

$$
x_j=2^{-H_j}y-\frac1a\sum_{\substack{i\le j\\b_i=1}}2^{H_i-H_j}.
$$

The height range gives $2^{-H_j}>4/a^3$, and each summand including
its coefficient $1/a$ is less than $a^2/4$. There are at most
$q+2$ summands. Thus

$$
x_j>\frac4{a^3}y-\frac{a^2}4(q+2).
$$

The power estimate gives $q=o(y)$ uniformly in the family. For
sufficiently large $y$ the right side is at least $2y/a^3$.
The endpoint itself also satisfies that lower bound.

This does not repair a large-minimum assumption for arbitrary wide
paths: no representation of those paths by this family is proved.
The absolute correction can still be of order $q$, and cannot be
removed from a residue guard because its ratio to $y$ tends to zero.
For the minus sign the window bound assumes the strict-record condition;
native cycle words alone do not satisfy it.
