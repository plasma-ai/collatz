---
name: theory/g2_divergence/L14345_parity_order_from_two_window_lengths/_proof
desc: |
  Two traversals of the same window counts force a forest of
  equalities. Bound the resulting number of repeated starts by
  pricing distinct arcs at one height and counting crossings below it.
tags: []
sources: []
created: 2026-12-23T00:46:01Z
updated: 2026-12-23T00:46:01Z
---

# theory/g2_divergence/L14345_parity_order_from_two_window_lengths/_proof

***

For [[theory/g2_divergence/L14345_parity_order_from_two_window_lengths/_index|L14345]]
we use the [[theory/g2_divergence/L13796_superlinear_parity_complexity/support|integral sum lemma of L13796]]
at infinity, two and three. Use binary logarithms and put
$$
 \lambda=\log 3,\qquad \beta=\lambda-1,\qquad
 B=1+1/\beta=1/\rho .
$$
Let $p(l)$ count distinct length-$l$ factors wholly in $W$ and
$D_N(l)=N-l+1-p(l)$ count the starts that have an earlier occurrence.
Shortening a factor at its right end preserves each such start.

We will show that for $0<c\le1$ the hypothesis
$$
 \liminf_{N\to\infty}\frac{D_N(\lfloor tN\rfloor)}{N}
       \ge 2(c-t)\qquad\text{for each fixed }0<t<c              \tag{1}
$$
implies $2Bc\le1$. First we give the two reductions to (1).

## 1. A different order forces a forest

The following argument works for any finite word. For each
length-$K$ word $v$, subtract $\sum_e C_W(ev)$ over letters $e$
from $C_W(v)$. The result is one for the initial word and zero
otherwise. Write $V_i$ for the length-$K$ word at $i$. The
length-$(K+1)$ factors are directed edges $V_i\to V_{i+1}$
indexed by $0\le i<N-K$. A different order with the same counts
starts at $V_0$ and traverses the same edges with their multiplicities.

Match the common initial edges to themselves, then match remaining
copies of identical edges arbitrarily. At the first changed edge
$a$ the other traversal uses an edge $c'>a$ with
$$
 V_a=V_{c'},\qquad W_{a+K}\ne W_{c'+K}.
$$
It must later use an edge from $[a,c')$. Call the first such edge
$b$ and its predecessor $d-1$ in original indexing. This predecessor
has index at least $c'$, since edges before $a$ are already used.
Consequently
$$
 a\le b<c'<d\le N-K,\qquad V_b=V_d .
$$

Join the positions $a+i,c'+i$ and $b+i,d+i$ for $0\le i<K$.
We prove that these $2K$ undirected edges form a forest, counting
parallel edges as a cycle. Translate $a$ to zero and set
$p=c'-a$, $u=b-a$, $w=d-c'$. The first family forms chains
contracting the positions in $[0,p+K)$ to their residues modulo
$p$. All second sources lie there. Second targets at least $p+K$
are new vertices, each used once. This deals with all second edges
if $w\ge K$.

Otherwise put $L=K-w$. The remaining edges on residues join
$u+i$ to $w+i$ modulo $p$ for $0\le i<L$. At $i=L$ the residues
have unequal letters. Indeed $u+L$ has the letter at $p+K$ by
the second family, while $w+L=K$ has the different letter at $K$.
Hence $L<p$, since otherwise this omitted pair would be included.
On the circle of residues these edges are part of the permutation
adding $w-u$. Its cycles are the classes modulo $g=\gcd(p,|w-u|)$.
If the $p-L$ consecutive omitted starts numbered at most $g$,
each cycle would lose at most one edge. The unequal pair would
still be connected along its cycle. Thus $p-L>g$, every cycle
is broken, and contraction has left a forest. This proves the
assertion also for $b=a$ and $d=N-K$.

For $1\le l\le K$ keep just offsets $0\le i\le K-l$ in both
families, now on the $N-l+1$ complete starts. Each edge identifies
two length-$l$ words, and each component has one label. Thus
$$
                        D_N(l)\ge 2(K-l+1).                    \tag{2}
$$
This counts the independent equalities without requiring disjoint
targets. If recovery fails infinitely often, pass to a subsequence
of ambiguous words with $K/N\to c>\rho/2$. Then (2) gives (1),
contradicting $2Bc\le1$.

For the other assertion, disjoint targets directly give
$D_N(l)\ge\sum_{j=1}^2\max(0,L_j-l+1)\ge L_1+L_2-2l$.
A positive limit $2c$ of their total length divided by $N$ on
any subsequence therefore gives (1) and $2c\le\rho$.

## 2. The height profile

Assume (1). Interpolate $\log(x_i+1)/N$ linearly at $i/N$ for
$0\le i\le N$. The slopes lie in $[-1,\beta]$, since on odd
inputs $Tx+1=3(x+1)/2$ and on evens $(Tx+1)/(x+1)$ lies
between $1/2$ and one. The initial values tend to zero.
Pass to a uniformly convergent subsequence with limit $f$ and put
$$
 g(u)=\min(f(u),1-u),\qquad A(t)=|\{u\in[0,1]:g(u)>t\}|,
$$
where bars denote length. The same slope bounds hold for $g$ in
the sense of increments, and $g(0)=g(1)=0$.

If two complete length-$l$ words agree, the difference of their
starting states is multiplied by $3^v/2^l$ over the two paths,
with $v$ their common odd count. Therefore $2^l$ divides the
starting difference. For distinct starts this difference is nonzero
by the departure hypothesis. One state has log height at least $l$,
and both starts have at least $l$ departures left. For every fixed
$0<t<c$, (1) supplies such a pair at $l=\lfloor tN\rfloor$
eventually. It follows that $\max g\ge c$.

We next prove that whenever $0<t<c$, $|\{g=t\}|=0$ and
$\{g>t\}$ is connected,
$$
                   A(t)\le\lambda\big(A(t)-2(c-t)\big).        \tag{3}
$$

## 3. A graph of complete factors at a connected level

Fix $a<z$ with $[a,z]$ inside the open interval $\{g>t\}$. Put
$n=\lfloor zN\rfloor$. For fixed $0<\epsilon<t/3$ choose
an integer $l$ in $[(t-2\epsilon)N,(t-\epsilon)N]$ so that
both $p(l+1)-p(l)+1$ and the number of crossings of the cut
$x<2^l$ are bounded independently of $N$. Indeed the first
quantity is nonnegative since only the last factor may lack a
right extension, and sums to $O(N)$ over these widths by
telescoping. Each shortcut step crosses at most one binary
threshold. Average the sum of the two quantities. Put $M=N-l$.
Since $z<1-t$, eventually $n<M$.

Use the distinct length-$l$ words at positions $0,\ldots,M$
as vertices. Each distinct length-$(l+1)$ word is a single edge
from its prefix to its suffix, emitting its first letter. In each
direction the sum of the degrees in excess of one is at most
$p(l+1)-p(l)+1$, since at most one vertex lacks an edge in that
direction. Mark all vertices of either degree different from one
and the vertices at $0,n,M$. Call an edge date low if both
$x_i,x_{i+1}<2^l$. Mark the two ends of each maximal run of
low dates. The crossing bound leaves boundedly many marks.

A mark is on a label, so it cuts the walk at every occurrence.
Suppress the unmarked vertices into arcs between marks. The arcs
partition the distinct edges, since a cycle of unmarked vertices
could never be entered from the marked start. Their number is
bounded by the sum of the outdegrees of the marks.

Write $x_i=2^l y_i+r_i$ with $0\le r_i<2^l$, $a_i=W_i$. Then
$$
 2y_{i+1}=3^{a_i}y_i+e_i,\qquad
 e_i=(3^{a_i}r_i+a_i-2r_{i+1})/2^l.
$$
The divisibility in section 2 makes both remainders functions of
the edge label. In particular $e_i$ is a fixed integer on that
edge and $|e_i|/3^{a_i}\le1$ by the remainder bounds. A low date
has $e_i=0$. Its starting label cannot occur at another low date,
since distinct inputs below $2^l$ cannot agree modulo $2^l$.

Each low run consists of whole arcs. Omit every arc seen there
from the cost below, since all its corrections vanish even on
other traversals. If there are $L$ low dates, they remove $L$
different edges. The remaining distinct arcs have total length
at most
$$
                p(l+1)-L=M-L-D_N(l+1).
$$
At each of the $M-L$ other dates, the whole cell
$[i/N,(i+1)/N]$ eventually lies in $\{g\ge t-3\epsilon\}$.
One endpoint has log height at least $l$, uniform convergence
and the slope bounds give the assertion for $f$, and $1-u\ge l/N$
throughout the cell. Also $l+1\le\lfloor tN\rfloor$ eventually.
By shortening factors and using (1), the upper limit of the total
remaining length divided by $N$ is at most
$$
                  |\{g\ge t-3\epsilon\}|-2(c-t).               \tag{4}
$$

## 4. One contributing date before the interval

Write $J_i=\sum_{j<i}a_j$ and $B_i=2^i3^{-J_i}$. A single
increment of $B_i y_i$ is $B_i e_i/3^{a_i}$. For an arc of
length $d$ traversed from $v$, set $w_j=J_{v+j}-J_v$ and
choose $j_*$ maximizing $2^j3^{-w_j}$ over $0\le j\le d$.
The increment on the arc is $B_{v+j_*}c_*$, where
$$
        c_*=\sum_{j<d} e_{v+j}2^{j-j_*}3^{w_{j_*}-w_{j+1}} .
$$
This rational is common to all traversals of the arc. Its real
size is at most $d$ and its denominator divides
$2^{j_*}3^{w_d-w_{j_*}}$. Thus the sum of its logarithmic costs
at two and three is at most $j_*+\lambda(d-j_*)\le\lambda d$.

We need a bounded number of summands as well as generators. Fix
the finite graph of arcs on a subsequence and take limits of
their lengths divided by $N$. Arcs of positive limiting length
ratio occur boundedly often by time $n$. Among arcs of length
$o(N)$ every strongly connected component containing a cycle is
a simple cycle. Otherwise two internal arcs entering the same
vertex can each be made the last arc of a return walk there with
boundedly many arcs. The last emitted letters differ, since the
last edges have equal suffixes and distinct labels. Concatenating
the returns in the two orders gives walks of the same length
$o(N)<l$ from the same vertex. Both must emit that prefix of the
vertex label, contrary to their different final letters.

Between successive long arcs the walk therefore splits into
boundedly many single arcs and powers of short cycles. Indeed it
visits each short component at most once and needs less than a
lap after the full laps there. A lap of length $d=o(N)$ with
$w$ ones sends $y$ to $(3^w y+F)/2^d$ with
$|F|\le 3d3^d$ by the recurrence. Its fixed point
$r=F/(2^d-3^w)$ has numerator and denominator of size $2^{o(N)}$.
A power from $v$ to $v'$ contributes $(B_{v'}-B_v)r$, just two
terms regardless of the number of laps.

The mark at $n$ permits this decomposition up to $n$ without
splitting an arc. Eventually $y_0=0$ and $y_n>0$ by the height
conditions at zero and $z$. Divide the sum by $B_n$ to express
$y_n$ as a bounded sum of terms $\pm(B_s/B_n)c_i$. Fix the
pattern of terms on a subsequence, taking limits also of the
normalized exponents in each denominator bound. The part of the
common denominator prime to six has logarithm $o(N)$ by the lap
bound. Real costs divided by $N$ tend to zero. With
$|p|_p=p^{-1}$, the sum of the nonnegative upper bounds on
$N^{-1}\log|c_i|_p$ at $p=2,3$ counts each generator once. It is
at most $\lambda$ times (4) in the limit.

The integral sum lemma at scale $N$ gives **the same** $s\le n$
with
$$
 \frac{n-s}{N}\le
 \lambda\big(|\{g\ge t-3\epsilon\}|-2(c-t)\big)+o(1),\qquad
 y_n\le 2^{o(N)}B_s/B_n .
$$
Indeed one may minimize the larger of the two normalized errors
over the finitely many terms, using the lemma for each fixed
positive tolerance. The original $B_i x_i$ is nondecreasing.
Since $x_n<2^{l+1}y_n$, we get
$x_s\le B_n x_n/B_s\le 2^{l+1+o(N)}$. Hence
$f(s/N)\le t-\epsilon+o(1)$, so $s/N<a$ eventually. The left
side of the first inequality is at least $z-a-o(1)$.
Let $\epsilon$ decrease to zero, using $|\{g=t\}|=0$, then
exhaust the connected interval by $[a,z]$. This proves (3).

## 5. Lower levels pay for two ascents and descents

Discard the countably many levels of positive level-set measure
and values of local minima in $(0,c)$. For the latter it suffices
to take minima on closed intervals with rational endpoints.
Let $t_0$ be the infimum of remaining levels with connected high
set, adjoining $c$ before taking the infimum.

At almost every level $s\in(0,t_0)$ there are $u_1<u_2<u_3$
with $g(u_1),g(u_3)>s$ and $g(u_2)<s$. Indeed the high set
is nonempty and disconnected, and a separator with only equality
between two high points would give a local minimum value.
The same strict inequalities hold on a neighborhood of $s$.

For a height band $(v,w)$ with closure inside such a neighborhood
and inside $(0,t_0)$, follow $g$ between the five dates
$0,u_1,u_2,u_3,1$. Each ascent across the band takes at least
$(w-v)/\beta$ inside it and each descent at least $w-v$. Use
the last hit of the starting boundary before the first hit of
the opposite boundary. The clipping at $1-u$ guarantees the
final descent. Rational bands of this kind cover almost every
level below $t_0$. Partition any finite union at all its endpoints
and add the estimates, since disjoint open bands count disjoint
times. Increasing the union gives
$$
                       |\{0<g<t_0\}|\ge 2B t_0 .
$$

If $t_0=c$ this proves $2Bc\le1$. Otherwise (3) gives
$A(t)\ge 2B(c-t)$ at retained connected levels $t\ge t_0$
arbitrarily close to $t_0$. Their high sets are disjoint from
$\{0<g<t_0\}$. Thus $1\ge 2Bt_0+2B(c-t)$. Letting $t\to t_0$
proves the claim in all cases.
