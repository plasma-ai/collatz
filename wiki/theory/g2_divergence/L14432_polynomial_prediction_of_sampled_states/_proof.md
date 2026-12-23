---
name: theory/g2_divergence/L14432_polynomial_prediction_of_sampled_states/_proof
desc: |
  Substitute each possible sequence of affine branches into the
  prediction. Count transitions between irreducible factors by
  a determinant and rule out returns along proportional factors.
  A repeated branch sequence forces a binary congruence.
tags: []
sources: []
created: 2026-12-23T03:05:25Z
updated: 2026-12-23T03:05:25Z
---

# theory/g2_divergence/L14432_polynomial_prediction_of_sampled_states/_proof

***

We prove [[theory/g2_divergence/L14432_polynomial_prediction_of_sampled_states/_index|L14432]]
from the shortcut formula and polynomial algebra. Use the
notation of (1) and (2) on the card. Each prediction either
forces a branch by a polynomial identity or puts the time and
state on the zero set of a nonzero polynomial. We count the
second kind of date first.

## The branches and the prediction

For a binary word $w$ of length $k$, apply the maps
$y\mapsto y/2$ and $y\mapsto(3y+1)/2$ in the order prescribed
by its zeros and ones. This gives
$$
 A_w(y)=\frac{3^j y+B_w}{2^k},
$$
where $j$ counts ones and $B_w$ is an integer. On an integer
input, integrality of the final value forces all $k$ parities.
Indeed, if the first branch has the wrong parity, its numerator
is odd. Each later step multiplies that numerator by an odd
integer and adds an even integer, leaving it odd. Hence the
first branch must be correct, and induction applies to the
remaining word from its integer input.

The numerator congruence modulo $2^k$ has one solution class
since $3^j$ is odd. Every word therefore occurs, the affine maps
of distinct words of the same length are distinct, and two inputs
following the same word differ by a multiple of $2^k$.

For each sample date $i$ let $w_i$ be the $q$ parities taking
$Y_i$ to $Y_{i+1}$. Use vertices consisting of $d-1$ successive
words and edges consisting of $d$ successive words. An edge goes
from its first $d-1$ words to its last $d-1$ words. For $d=1$
there is a single empty vertex. There are $V$ vertices and
$2^{qd}$ edges.

For an edge $e$, write $A_{e,r}$ for the affine formula of
its first $r$ words, with $A_{e,0}(y)=y$. Form
$$
 H_e(t,y)=c(t)A_{e,d}(y)
       -P(t,A_{e,0}(y),\ldots,A_{e,d-1}(y)).
$$
Its total degree is at most $D=\max(1+\deg c,\deg P)$.
At each date $0\le i<N$ the observed edge satisfies
$H_e(i,Y_i)=0$.

At a given vertex the inputs to $P$ are fixed affine formulas.
At most one outgoing edge has $H_e$ identically zero, since
$c$ is nonzero and the common prefix has nonzero slope.
If there is such an edge, call the vertex forced. At any
observed date there, (1) with $c(i)\ne0$ makes the output
of this edge equal to the integer $Y_{i+d}$. Integrality
forces its full word, so the actual edge must be this one.

## Transitions between events

Call a date at a vertex that is not forced an event. From
the nonzero $H_e$ of its observed edge, select one irreducible
factor over $\mathbb C$ vanishing at $(i,Y_i)$. A nonzero
constant cannot vanish. Use the pair of edge and factor as
the label, fixing representatives up to nonzero scalar.
The sum of the total degrees of all available labels is at
most $2^{qd}D=E$, hence there are at most $E$ labels.

An event edge determines the time and state substitution
to the next event, if one follows in the interval. Its first
word gives the next sample, and the edge gives the next
vertex. Follow forced edges until the next vertex that is
not forced. No forced vertex on this stretch can recur,
since a recurrence would keep the path on a forced circuit.
Thus for consecutive events at $i$ and $i+h$ the substitution
is
$$
 B(t,y)=(t+h,ay+\beta),\qquad
 1\le h\le V,\qquad a=3^j/2^{qh}
$$
for some integer $j\ge0$. It depends only on the first edge.
This includes $d=1$, when consecutive events have $h=1$.

Fix an ordered pair of labels with factors $F,G$ of total
degrees $f,g$ that occur at consecutive events. Put $K=G\circ B$.
Then $F$ and $K$ vanish at the first time and state. Both are
irreducible because $B$ is invertible affine. We show that
unless they are proportional over $\mathbb C$, there are at
most $2fg$ possible first dates for this pair.

If either polynomial depends only on time, its roots give
at most $\max(f,g)\le2fg$ dates.
Otherwise write $m=\deg_y F>0$, $n=\deg_y K>0$. Both are
primitive in $y$ over $\mathbb C[t]$, since a nonconstant
content would factor them. A product of primitive polynomials
is primitive, since reduction modulo each irreducible in
$\mathbb C[t]$ gives a product of nonzero polynomials over a
field. Thus a factorization over $\mathbb C(t)$ would, on
clearing denominators and removing contents, give the same
factorization over $\mathbb C[t]$ up to a constant scalar.
Likewise two primitive polynomials proportional over
$\mathbb C(t)$ already have constant ratio. It follows that
the nonproportional $F,K$ are coprime over $\mathbb C(t)$.

Over $\mathbb C(t)$ take the linear map
$$
 (U,W)\longmapsto UF+WK,\qquad \deg_y U<n,\qquad \deg_y W<m
$$
into polynomials of $y$-degree below $m+n$. Its kernel is
zero, as $F$ must divide $W$ in a dependence and then
$W=U=0$. Its matrix in the monomial bases is square, with
$n$ columns of time degree at most $f$ and $m$ of time degree
at most $g$. The determinant is a nonzero polynomial of
degree at most $nf+mg\le2fg$. At a common zero $(i,Y_i)$
the specialized image lies in the kernel of evaluation at
$Y_i$, a proper subspace since it excludes the constant one.
This forces a determinant zero even if a leading coefficient
vanishes at $i$. Each transition has its own first date.
Summing the bound over ordered pairs gives at most $2E^2$
transitions for which the two factors are not proportional
after substitution.

## Proportional factors

Split the event list at those transitions. Within any remaining
run a repeated label would give, by composing substitutions,
$$
 F(t+p,\lambda y+\gamma)=\mu F(t,y),\qquad
 p\ge1,\quad \lambda=3^j/2^{qp},\quad \mu\ne0 .
$$
Here $p$ counts sample steps. The positive slope $\lambda$
differs from one because its numerator is odd. Set
$y_*=\gamma/(1-\lambda)$ and write
$$
 F(t,y_*+z)=\sum_r f_r(t)z^r.
$$
For each nonzero $f_r$ the relation reads
$\lambda^r f_r(t+p)=\mu f_r(t)$. Comparing leading time
coefficients gives $\lambda^r=\mu$, possible for only one
$r$. Translation by $p$ fixes the remaining coefficient, so
it is constant. As $F$ is nonconstant we have $r>0$.
Both occurrences would have state $y_*$, against distinctness.
Each run thus has at most $E$ events. With at most $1+2E^2$
runs this gives at most $M$ events.

## Counting forced dates

Each run of forced dates immediately followed by an event
uses distinct vertices, all different from that event's
vertex. Including the event costs at most $V$ dates.
Consequently the final run of forced dates starts by date
$VM$, allowing an empty final run at $N$. If $N\le V(M+1)$,
(2) follows. Otherwise the first $V+1$ vertices of the
final run contain a repeated vertex at dates
$s<t\le V(M+1)$.

The forced edges from $s$ and $t$ agree for $N-t$ sample
steps. Taking the first word of each edge gives a common
parity word of length $q(N-t)$. Thus $2^{q(N-t)}$ divides
the nonzero integer $Y_t-Y_s$. Positivity and
$T(y)+1\le(3/2)(y+1)$ give
$$
 2^{q(N-t)}\le |Y_t-Y_s|
 \le \max(Y_t,Y_s)\le (3/2)^{qt}(Y_0+1).
$$
Taking binary logarithms yields
$N\le(1+\log_2(3/2))t+\log_2(Y_0+1)/q$, proving (2).

## Eventual rules

Suppose the equality holds on a tail. Start at a fixed
sample $i_0$ on that tail beyond every nonnegative integer
root of $c$. Replace $b$ by $b+qi_0$ and the time argument
of both polynomials by $t+i_0$. The right side of (2) is
now fixed. If the orbit were not eventually periodic,
determinism would make all states distinct, contradicting
(2) for sufficiently large $N$. Conversely, on an eventual
cycle of shortcut period $p$, the equality $Y_{i+p}=Y_i$
holds eventually since the two dates differ by $qp$
shortcuts. This gives (1) with $d=p$, $c=1$ and $P=y_0$.
