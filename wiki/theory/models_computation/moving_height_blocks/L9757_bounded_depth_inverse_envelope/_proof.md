---
name: theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_proof
desc: |
  Argument for L9757, with exact native guards and its stated limitations.
tags: []
sources: []
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T12:55:00Z
---

# theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_proof

***

## Complete finite basis

Include the empty path, so m_D(y) exists and is at most y. If its minimum
z is smaller than y, choose a shortest path from z to y. Every vertex on
that path is at least z: it is itself an ancestor of y at depth at most D.
Every vertex after z is strictly greater than z, since a return to z
would shorten the path. Oddness makes those vertices at least z+2.

Consider an inverse edge from n to u on this path, with r edges still
needed to reach z, counting that edge. Its valuation a satisfies
2^a n=3u+1. The forward bound

\[
S^k(z)\le(3/2)^k(z+1)-1
\]

follows by induction from S(v)<=(3v+1)/2. Thus

\[
2^a=\frac{3u+1}{n}
 <3(3/2)^{r-1}\frac{z+1}{z+2}
 <\frac{3^D}{2^{D-1}}.
\]

Since 3^D is not a power of two, this implies
a<=bitlength(3^D)-D=E_D. It applies to every edge of a minimizing path.
This bounds valuations for the minimum; it does not bound every ancestor.

For a word w=(a_1,...,a_l), define A_0=C_0=0 and

\[
A_{i+1}=A_i+a_{i+1},\qquad C_{i+1}=3C_i+2^{A_i}.
\]

Its unique possible source at endpoint y is
g_w(y)=(2^A_l y-C_l)/3^l. If this number is a positive integer, the word
is native. Indeed, the congruence modulo 3 first makes the last inverse
edge integral; dividing by 3 repeats the argument for the preceding
edges. All these inverse sources are odd and positive, and
3u+1=2^a n with n odd makes each valuation exact. Conversely, every
native word has this affine identity. The stated minimum therefore uses
a finite complete basis at every endpoint size.

The same proof of the valuation bound applies to the native controls
(d,c)=(3,-1),(5,1), replacing E_D by bitlength(d^D)-D and using
S_(d,c)(v)<=(d/2)(v+1)-1. It does not force strict decrease.

## Carry predecessor cells

Group words by (l,A,r), where r=C*2^(-A) modulo 3^l, and retain their
entire carry support. For y congruent to r, the least positive source in
that group uses the greatest supported C strictly below 2^A y. Thus a
sorted support with a predecessor query is exact. Dropping the positivity
cut or replacing the support by its extrema is not justified.

For example the complete two-edge formula, for positive odd y, is

\[
m_2(y)=
\begin{cases}
(2y-1)/3,&y\bmod9\in\{2,5\},\\
(4y-5)/9,&y\bmod9=8,\\
(8y-5)/9,&y\bmod9=4,\\
y,&y\bmod9\in\{0,1,3,6,7\}.
\end{cases}
\]

This follows by testing the six nonempty words over {1,2} of length at
most two. In particular every odd x=4 mod 9 has the smaller native
ancestor (8x-5)/9, with forward word (1,2). This is an induction
certificate for that source class, conditional on convergence of smaller
integers; it is not an unconditional proof that every such source converges.

## Transfer and the changed consumer

Let a native block take y to z in t odd edges. Concatenating it onto any
path of length at most D to y gives a path of length at most D+t to z.
Taking the least sources proves

\[
m_{D+t}(z)\le m_D(y).
\]

For an actual orbit starting at x, keep its original threshold and
cumulative coordinates n=x(P+Q), P=3^T/2^A, Q=C/(2^A x). A branch of
m_D(n)/x is exactly

\[
\frac{2^a}{3^l}(P+Q)-\frac{c_w}{3^l x},
\]

with the positive-integral word guard above. The potential m_T(n)/x
starts at 1 and is nonincreasing across the actual changing boundaries.
No different source is substituted into the forward history.

If m_D(n)=p<x, one actual positive integer p reaches the actual iterate
n of x. Under strong induction p converges, hence so do n and x. This
accepts a merger even when n>=x. Universal strict improvement somewhere
would therefore prove convergence, but neither nonincrease nor a finite
fixed-D table proves that strict improvement. No uniform exit or bound
on the number of support cells as D grows is asserted.

## Evidence and controls

The evidence enumerates all 5460 nonempty basis words at D=6 (3838
carry cells), compares the grouped and ungrouped minima, and compares
against complete source-cutoff inverse queries. Those inverse queries
use the forward cap, for odd cutoff x and r remaining edges,

\[
M_r=\left\lfloor
\frac{d^r(x-2)+c(d^r-2^r)/(d-2)}{2^r}\right\rfloor.
\]

At a reverse state n, only positive odd predecessors
(2^a n-c)/d<=M_(r-1) are enumerated. The cap follows from repeatedly
using S_(d,c)(v)<=(dv+c)/2 and is nondecreasing in r for the tested
maps and x>=3. It is complete for all path lengths at most r. Independent
forward enumeration checks this query on all odd x<64, depths 1,2,5,
and odd endpoints x<=y<1024, for all three maps.

The 3x-1 cycle minima 5 and 17 survive the depth-four query. For 5x+1,
the queried sources 5 and 17 survive, while 13 has minimum ancestor 5
and 27 has minimum ancestor 17. In particular 13 is a cycle minimum
but has a smaller source outside its cycle: 5 reaches 13 in one edge.
A merger can remove a cycle minimum without excluding its basin of
nonconvergence. These controls supply no cycle-exclusion theorem.
