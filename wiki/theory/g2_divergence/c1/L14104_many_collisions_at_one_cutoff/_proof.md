---
name: theory/g2_divergence/c1/L14104_many_collisions_at_one_cutoff/_proof
desc: |
  Use two paths with exponents one and two.
  One drop changes in the first child's multiset.
  The first children also witness a lattice collision.
tags: []
sources: []
created: 2026-12-19T01:56:51Z
updated: 2026-12-19T01:56:51Z
---

# theory/g2_divergence/c1/L14104_many_collisions_at_one_cutoff/_proof

[[theory/g2_divergence/c1/L14104_many_collisions_at_one_cutoff/_index|..]]

***

## Scales and paths

Put $N=3X+1$ and $K(y)=\lfloor\log_2(N/y)\rfloor$.
As in [[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133]],
the children of an odd unit $y$ in the window are
$(2^m y-1)/3$ for $m=\epsilon,\epsilon+2,\ldots\le K(y)$.
Here $\epsilon=1$ for $y\equiv2\bmod3$ and $\epsilon=2$
for $y\equiv1\bmod3$. The window length $T$ and slack
$\kappa$ give
$$
 K(y)=\epsilon+2(T-1)+\kappa,\qquad \kappa\in\{0,1\}.
$$
In particular each key determines the scale. The drop
to a child is the parent scale minus the child scale.

Write $P_i=(8^i-1)/7$ and take $N=P_a$ for odd $a\ge7$.
This is $1\bmod3$ by summing alternating powers modulo
three. For $2\le j\le a-3$ put
$$
 K=3j-4,\quad A=P_{a-j},\quad B=P_j/8^j,\quad
 R=N/2^K=16(A+B).
$$
Then $A$ is odd, $A\ge73$ and $1/8<B<1/7$. Take
$$
 \begin{aligned}
 (u,v,w)&=(9A+2,6A+1,8A+1),\\
 (u',v',w')&=(u+162,v+108,w+144).
 \end{aligned}
$$
Each triple follows exponents $1,2$ since $3v=2u-1$
and $3w=4v-1$, with the same identities for the primed
triple. The first two sites in each are odd units with
residues $2,1$ modulo three. Also
$R/2<u<u'<3R/4$ since $8B<2$ and $9A+164<12A$.
Both roots have scale $K\ge2$ and $R\le N/4<X$.

## The affine keys and the two-generation records

For $y=u,u'$ and each odd $1\le m\le K$, the child
$c=(2^m y-1)/3$ satisfies
$$
 \frac{2^{K-m+2}c}{N}=\frac{4(y-2^{-m})}{3R}
                         \in(3/4,1).
$$
Indeed $u-9R/16=2-9B>1/2$ and $u'<3R/4$.
Thus $K(c)=K-m+2$. In the convention of
[[theory/g2_divergence/c1/L163_affine_filtration_growth/_index|L163]],
the selector is true and the two cuts at $2/3,3/4$
are false even for sterile children. The two roots
agree modulo 27 and have the same scale, so their full
$\sigma_1$ keys agree.

Their first children $v,v'$ have scale $K+1$ and
exponents $\ell=2,4,\ldots\le K+1$. At $\ell=2$ we have
$$
 R/4<w<R/2<w'<R
$$
by $1<8B<2$ and $A\ge73$. The drops are zero and one.
For $\ell\ge4$ and $y=v,v'$ we have
$$
 3R/8+2^{-\ell}< y <R/2,
$$
since $v-3R/8=1-6B>1/7$ and the strict upper bound for $m=1$ gives $v'<R/2$.
Consequently the child $(2^\ell y-1)/3$ multiplied
by $2^{K+2-\ell}/N$ lies strictly between $1/2$
and $2/3$. Both scales are $K+2-\ell$.

The sum of drops thus increases by exactly one in
the first child's multiset. This distinguishes $D_2$
even without the grandchild window data, since the
drops include those to sterile grandchildren. There
are $a-4$ indices $j$ with distinct root scales.

## The lattice keys and the one-generation records

Now use $v,v'$ as roots. The same sum distinguishes their
one-generation multisets. They agree modulo 27 and have
the same scale $K+1$. Their normalized positions
$2v/R,2v'/R$ exceed $3/4$ by
$$
 (2-12B)/R,\qquad (218-12B)/R,
$$
both positive and less than $217/R$. At depth $b$
the two cut positions are $2^f/3^b$ and $3^b/2^{f+1}$
with $f=\lfloor b\log_2 3\rfloor$. For $b\le d$ their
denominators are at most $2\cdot3^d$. Every cut unequal
to $3/4$ is at distance at least $1/(8\cdot3^d)$ from it.
Since $R>8^{a-j}$, the inequality
$8^{a-j}>1800\cdot3^d$ ensures that no cut separates
the two positions. This gives one colliding lattice
key per qualifying index, again with distinct scales.

For example, at $a=19$ there are at least 15 affine
collisions and at least 14 lattice collisions at each
depth through five. For the latter bound the smallest
cut above $3/4$ through depth five is $64/81$ by the
two formulas. For $j\le a-4$ we have $R>16P_4=9360$
and $217/9360<64/81-3/4$.

Finally each colliding key still has its two different
records when further cutoffs contribute records to that
key. This proves the pooled bounds.
