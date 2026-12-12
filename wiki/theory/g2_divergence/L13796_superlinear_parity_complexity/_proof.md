---
name: theory/g2_divergence/L13796_superlinear_parity_complexity/_proof
desc: |
  Compress the graph of overlapping parity words. A bound on
  the number of words forces regular visits to small states.
  Distinct small states need different parity words.
tags: []
sources: []
created: 2026-12-12T12:42:17Z
updated: 2026-12-12T12:42:17Z
---

# theory/g2_divergence/L13796_superlinear_parity_complexity/_proof

[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|..]]

***

Use positive integer numerators $x_t$ for the orbit with odd
denominator $z$. Thus $x_{t+1}=x_t/2$ for even $x_t$ and
$x_{t+1}=(3x_t+z)/2$ otherwise. Taking $z=1$ gives the
integer shortcut. In the limits below $\log z=o(m)$.
All logarithms are binary. Put

$$
\lambda=\log 3,\qquad \beta=\lambda-1,\qquad h_t=\log x_t.
$$

Let $u_t$ count the odd inputs before time $t$ and set
$B_t=2^t3^{-u_t}$. Let $p_N(j)$ count the distinct parity
words of length $j$ starting at $0,\ldots,N-1$. Thus a prefix
of $n$ inputs gives $p_N(m)$ with $N=n-m+1$. Write $p(m)$
for the count on the entire orbit, or on one lap of a cycle
of least period $P$, reading across its end.

## A recent small state

We use the [integral sum lemma](support.md) in the following
form. Along a sequence with $m\to\infty$ and $t=O(m)$, let
a nonzero integer $Y$ be a sum of boundedly many terms
$(B_s/B_t)c_i$, $0\le s\le t$, with fixed rational multipliers.
The rational generators $c_i$ may vary with $m$. Their common
denominator has logarithm $O(m)$ and its part prime to six
has logarithm $o(m)$. Take nonnegative bounds

$$
\limsup m^{-1}\log|c_i|_v\le\mu_{iv}
\qquad(v=\infty,2,3),
$$

with $|p|_p=1/p$. Put $\Lambda=\sum_{i,v}\mu_{iv}$ and
$M=\max_i\mu_{i,\infty}$. The lemma gives a time $s$ in
the sum with

$$
t-s\le(\Lambda+o(1))m,\qquad
|Y|\le 2^{(M+o(1))m}|B_s/B_t|.
$$

For $Y=x_t$ this immediately gives

$$
t-s\le(\Lambda+o(1))m,\qquad h_s\le(M+o(1))m. \tag{1}
$$

Indeed $B_jx_j$ increases by $zB_j/3$ on odd inputs and stays
constant on even inputs. Thus $B_s/B_t\le x_t/x_s$.

Suppose now that $p_N(m)\le(C+o(1))m$ and $h_0/m\to\kappa$,
with $C,\kappa$ finite. For each fixed $D$, uniformly for
$0\le t\le\min(N,Dm)$, some $s\le t$ satisfies

$$
t-s\le(\lambda C+\kappa+o(1))m,\qquad
h_s\le(\kappa+o(1))m. \tag{2}
$$

## The graph of overlapping words

Choose any sequence of terminal times $t$ in this range.
We may take subsequences throughout. This proves uniformity
since a failure by any fixed positive margin would persist
on every subsequence of offending times.

The counts $p_N(j)$ are nondecreasing since we use the same
$N$ starting positions at every length. By averaging, choose
$\lfloor m/2\rfloor\le l<m$ with
$p_N(l+1)-p_N(l)\le 2C+2$. Use the following $l$ letters
at times $0,\ldots,N$ as vertices, identifying equal words.
Each distinct word of length $l+1$ starting before $N$ is
an edge from its prefix to its suffix of length $l$. The edge
emits its first letter.

The resulting walk traverses every edge. Only the first
vertex can lack an incoming edge and only the last can lack
an outgoing edge. Each degree is at most two. Since there are
at least $p_N(l)$ vertices and exactly $p_N(l+1)$ edges, only
boundedly many vertices have either degree different from one.
Mark them and the vertices at $0,t,N$. Suppress all unmarked
vertices. The resulting bounded number of arcs partition the
edges, since a cycle entirely of unmarked vertices could
never be entered from the marked start. Their total length
is $p_N(l+1)\le p_N(m)$.

Fix the compressed graph on a subsequence and take limits
of all arc lengths divided by $m$. Call an arc short if that
limit is zero. Every strongly connected component of short
arcs containing a cycle is a simple directed cycle. Otherwise
some vertex has two internal incoming arcs. Complete each to
a walk from this vertex back to itself ending in that arc,
using boundedly many short arcs. The emitted words $U,V$ end
in different letters, since distinct edges entering the same
vertex differ in their first letter. But $UV$ and $VU$ both
have length $o(m)<l$ and start at the same vertex. Overlap
forces both to equal the prefix of that length of its label,
contradicting their last letters. This uses only graph paths.

Through time $t$ there are boundedly many traversals of arcs
with positive limiting length ratio. Each intervening walk
of short arcs visits each component at most once. In a cyclic
component it consists of full laps from its entry vertex and
a final partial lap. Thus the walk to $t$ splits into boundedly
many single arcs and powers of short cycles. After extraction
their order and types are fixed, though the powers may vary.

## The cost of the arcs

For an arc of length $d$ let $v_j$ count ones in its first
$j$ letters. Put $Z_j=2^j3^{-v_j}$ and choose $j_*$ maximizing
$Z_j$ over $0\le j\le d$. Its affine map is
$(3^{v_d}x+zJ)/2^d$, where

$$
J=\sum_{j\ \mathrm{with\ letter}\ 1}2^j3^{v_d-v_{j+1}}
$$

with positions numbered from zero. For a traversal from $a$
to $b$ the increment of $B_jx_j$ is $B_{a+j_*}c$ with

$$
c=\frac{zJ}{3^{v_d}Z_{j_*}}
 =\frac{z\sum_{j\ \mathrm{with\ letter}\ 1}Z_j}{3Z_{j_*}}.
$$

Omit zeros. Use the same $c$ for every single traversal of this arc.
Its real size is at most $zd/3=2^{o(m)}$. Its denominator divides
$2^{j_*}3^{v_d-v_{j_*}}$. Taking limits after extraction,
its costs at two and three sum to at most

$$
\lim\frac{j_*+\lambda(v_d-v_{j_*})}{m}
\le\lambda\lim\frac d m.
$$

For one lap of a short cycle use the same formula for $J$.
Its affine map fixes $r=zJ/(2^d-3^{v_d})$. The denominator
is nonzero and $J\le d3^{d-1}$, so numerator and denominator
have size at most $2^{o(m)}$. A power from $a$ to $b$ gives
the increment $(B_b-B_a)r$ since it fixes $r$ as well.
These finitely many generators cost zero at all three places
and meet the common denominator condition.

Sum the increments starting with $B_0x_0=x_0$ and divide
by $B_t$. The initial generator costs only $\kappa$ at
infinity. The total arc length bound gives
$\Lambda\le\lambda C+\kappa$ and $M\le\kappa$. This proves
(2) by (1).

## Escape and long prefixes

Suppose $x_0,\ldots,x_{N-1}$ are distinct, $N/m\to\infty$
and $\limsup h_0/m<1$. Then $p_N(m)/m\to\infty$. In particular
on every escaping orbit

$$
\lim_{m\to\infty}p(m)/m=\infty. \tag{3}
$$

The same holds along primitive cycles with $P/m\to\infty$
and $\limsup h_{\min}/m<1$, starting at a least state.

Otherwise take a subsequence with $p_N(m)/m\to C<\infty$
and $h_0/m\to\kappa<1$. Equal length-$m$ words force equal
starting states modulo $2^m$, since their difference gets
multiplied by $3^u/2^m$ with $u$ the common number of ones.
Hence at most $p_N(m)$ input times have $h_t<m$.

Call a time low if $h_t\le(\kappa+\epsilon)m$ for fixed
$0<\epsilon<1-\kappa$. Cut the first $\lfloor Dm\rfloor$
inputs at all low times, starting at zero. End the last
interval at $\lfloor Dm\rfloor$. By (2) at its last input,
each half-open interval has length at most
$(\lambda C+\kappa+o(1))m$. Every interval reaching $h_t\ge m$
uses at least $(1-\kappa-\epsilon)m$ inputs below $m$ on
the rise. Indeed $x\mapsto(3x+z)/2$ is increasing and at
most $2x$ above $z$. We may start the upper comparison at
$2^{(\kappa+\epsilon)m}\ge z$. Thus

$$
D\le C+\frac{C(\lambda C+\kappa)}{1-\kappa-\epsilon},
$$

which fails for a sufficiently large fixed $D$.

## The minimum of a cycle

Let $K$ be the odd count in a period. Multiplying the step
ratios gives

$$
0<P-\lambda K
=\sum_{x_j\ \mathrm{odd}}\log(1+z/(3x_j))
\le\frac{Kz}{3(\ln 2)2^{h_{\min}}}.
$$

For $m$ a fixed positive fraction of $P$ or larger, with
$m\le P$, we have $\log z=o(P)$. We claim that
$h_{\min}=o(P)$. Otherwise, on a
subsequence, $P-\lambda K\le 2^{-\eta P}$ for some $\eta>0$.
Apply the same [Subspace Theorem](support.md) to the integer
vectors $(2^P,3^K)$. Use the coordinate forms at two and
three, and the difference and the second coordinate at
infinity. Their product of absolute values is
$1-3^K/2^P\le (\ln 2)2^{-\eta P}$. The maximum norm is $2^P$.
This forces a fixed ratio on a subsequence, impossible by
unique factorization as $P$ grows.

## A whole period

Uniformly for fixed $0<\alpha\le1$ as $P\to\infty$,
primitive positive cycles satisfy

$$
p(m)\ge\min\{P,\sqrt{Pm/\beta}\}-o(P)
\qquad(\alpha P\le m\le P). \tag{4}
$$

Take $N=P$, starting at a least state, so $h_0=h_N=o(m)$.
We also treat finite prefixes with distinct input states,
$h_0=o(m)$ and $\alpha N\le m\le N$. Set $\xi=0$ for a
cycle and $\xi=1$ for a prefix. Pass to limits $N/m\to D$
and $p_N(m)/m\to C$. It suffices to consider $C<D$, so
some input reaches height $m$ or more.

Cut $[0,N)$ at every time with $h_t\le\epsilon m$, where
$0<\epsilon<1$. As above, each interval has length at most
$(\lambda C+o(1))m$. Let $q$ count the intervals reaching
height $m$ or more. Put $a=(1-\epsilon)/\beta$ and
$b=a+1-\epsilon=\lambda a$.

Each such interval uses at least $(a-o(1))m$ inputs below
$m$ before first reaching it. Indeed start the upper comparison
at $2^{\epsilon m}$ and iterate $x\mapsto(3x+z)/2$. This
increases height by at most
$\beta+\log(1+z/(3\cdot2^{\epsilon m}))=\beta+o(1)$ per step.
Thus $C\ge a$, $\lambda C\ge b$ and $q$ is bounded. After
the last input at or above $m$, a return to a low endpoint
uses at least $(1-\epsilon)m-1$ more inputs below $m$ since
a step drops at most one. Only the last interval of a prefix
can lack this return.

At most $p_N(m)$ inputs lie below $m$. Counting those in the
$q$ intervals, then bounding the remaining inputs at or above
$m$ by the space left in these intervals, gives

$$
\begin{aligned}
qb &\le C+\xi(1-\epsilon)+o(1),\\
D-C &\le q(\lambda C-b)+\xi(1-\epsilon)+o(1).
\end{aligned}
$$

Eliminating $q$ yields
$D\le\beta C(C+\xi(1-\epsilon))/(1-\epsilon)$.
Let $\epsilon\downarrow0$. For cycles $D\le\beta C^2$,
which proves (4) by subsequences. For finite prefixes
$D\le\beta C(C+1)$ gives

$$
p_N(m)\ge
\min\left\{N,\frac{\sqrt{m^2+4Nm/\beta}-m}{2}\right\}-o(N).
$$

These bounds allow all the length-$m$ words to be distinct.
They do not rule out escape or a nontrivial cycle.

## Finite automata

Fix a base $b\ge2$. Suppose a finite automaton computes
the parity at time $n$ from the standard base-$b$ expansion
of $n$ read from the most significant digit. We may add an
initial state to ignore leading zeros and give the correct
output for zero. Let the number of states be $r$. For the
least $k$ with $b^k\ge m$, the entire block of outputs on
$[jb^k,(j+1)b^k)$ is determined by the state after reading
$j$, since the remaining $k$ digits run through all suffixes
in order. A length-$m$ word lies in two consecutive blocks,
so there are at most $r^2 b^k\le r^2bm$ such words.

Thus escape precludes such an automaton. For fixed $z$,
failure to escape means the positive integer numerators
revisit a bounded set infinitely often. Some numerator
therefore repeats and the orbit eventually cycles. An eventually
periodic output is automatic in every base since the finite
state can keep the index modulo the period and also its value
capped at the length of the initial nonperiodic part. This
proves the stated equivalence.
