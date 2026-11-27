---
name: theory/models_computation/L5050_eventual_unit_section_rigidity/_proof
desc: Exact prefix identities, overlapping binary and ternary cylinders, and an expanding index map prove the eventual rigidity implication.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# theory/models_computation/L5050_eventual_unit_section_rigidity/_proof

***

Set $h(n)=f(3n+1)$ and $g(n)=f(3n+2)$ for $n\geq0$. The native equations
give, for every $m\geq0$,

$$
g(2m)=h(m),\qquad h(2m+1)=g(m),\qquad
g(4m)=g(3m),\qquad g(4m+2)=g(m).
$$

For example, the third identity follows through indices
$12m+2,6m+1,9m+2$, and the fourth through $12m+8,6m+4,3m+2$.

Let $M=\max(N,1)$. For every $n\geq M$, the eventual equality $h=g$
and the first two identities imply

$$g(2n)=g(n)=g(2n+1).$$

Apply this twice and use $g(4n)=g(3n)$ to obtain $g(3n)=g(n)$.
Next compute $g(6n+3)$ in two ways:

$$g(6n+3)=g(3n+1),\qquad
g(6n+3)=g(2n+1)=g(n).$$

Finally,

$$
g(12n+9)=g(6n+4)=g(3n+2),\qquad
g(12n+9)=g(4n+3)=g(2n+1)=g(n).
$$

Every argument at which a tail identity is used is at least $M$. We have
therefore proved, for $n\geq M$,

$$g(2n+r)=g(n)\quad(0\leq r<2),\qquad
g(3n+s)=g(n)\quad(0\leq s<3).$$

Thus appending binary or ternary digits to a prefix at least $M$ preserves
$g$. Fix $a,b\geq M$. The interval

$$\left(\frac{b}{a+1},\frac{b+1}{a}\right)$$

has positive length. Since $\log2/\log3$ is irrational, there are arbitrarily
large nonnegative integers $k,l$ with $2^k/3^l$ in any fixed compact
subinterval of that open interval. For completeness, the closure of the
integer multiples of an irrational element $\alpha$ of
$\mathbb R/\mathbb Z$ is the whole circle, since a proper closed subgroup
is finite. Pigeonholing the first $q+1$ multiples into $q$ equal arcs
also gives an unbounded sequence of positive integers $q_j$ with
$q_j\alpha\to0$ in the circle. For each fixed integer $t$, the positive
multiples $(q_j+t)\alpha$ therefore approach $t\alpha$. Thus every tail
of the positive orbit is dense as well. Apply this to
$\alpha=\log2/\log3$ and choose $l$ so that
$k\log2-l\log3$ is in the specified logarithmic interval; as $k$ grows,
so does $l$.

The intervals

$$[a2^k,(a+1)2^k),\qquad [b3^l,(b+1)3^l)$$

then overlap with a length bounded below by a positive constant times
$3^l$. For large $k,l$ their intersection contains an integer $t$.
Its binary prefix is $a$ and its ternary prefix is $b$, so repeated prefix
deletion gives $g(a)=g(t)=g(b)$. Hence $g$ is constant on its tail.

The exact identity $g(4n+2)=g(n)$ propagates this constant to every
$n\geq0$, because iteration of $n\mapsto4n+2$ tends to infinity.
Finally every positive integer is a power of two times $2n+1$ for some
$n\geq0$, and

$$f(2n+1)=f(3n+2)=g(n).$$

Therefore $f$ is constant. All equalities concern individual integer
indices; no density, norm completion, or almost-everywhere identification
is involved. This is an author-recorded complete proof.
