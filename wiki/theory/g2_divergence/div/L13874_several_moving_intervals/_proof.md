---
name: theory/g2_divergence/div/L13874_several_moving_intervals/_proof
desc: |
  Choose a short shift on each interval. Apply the product
  of the shifts to one sum and bound each gap by its largest
  suffix gain. Cut the escaping orbit at a height threshold.
tags: []
sources: []
created: 2026-12-15T04:18:17Z
updated: 2026-12-15T04:18:17Z
---

# theory/g2_divergence/div/L13874_several_moving_intervals/_proof

[[theory/g2_divergence/div/L13874_several_moving_intervals/_index|..]]

***

Write $x_{i+1}=(3^{a_i}x_i+a_i)/2$ for the shortcut map on positive
integers, with $a_i=x_i\bmod 2$, $J_i=\sum_{j<i}a_j$ and
$\theta=\log_2 3$. Fix a path with $x_i\to\infty$ and an integer
$k\ge1$. Mark at most $k$ disjoint intervals of departures $[u,v)$
in $[0,N)$. On each require
$$
 M\lambda^j\le x_{u+j}\le3M\lambda^j\qquad(0\le j\le v-u),
 \qquad M>0,\quad 1/2\le\lambda\le3/2.                         \tag{1}
$$
The parameters may vary with the interval and with $N$. Adjacent
intervals test their common endpoint in both bands.

Let $C$ count the marked departures. For each unmarked gap $G=[l,r)$
before or between marked intervals put
$$
 S_G=\max_{l\le i\le r}\{\theta(J_r-J_i)-(r-i)\}.
$$
The empty suffix gives zero. Assuming the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]], we prove uniformly over all choices of marks
and bands that
$$
 C\le\sum_G S_G+o(N),\qquad C\le(1-1/\theta)N+o(N).             \tag{2}
$$
If $\log_2 x_i/i\to g$, we also have $C\le gN/(1+g)+o(N)$.

## A segment at exponential height

Restart the indices and odd count on any segment $x_0,\ldots,x_L$
with $L\le N$ and $2^{cN}\le x_i\le2^{AN}$ for fixed $A>c>0$.
Stop at the last marked endpoint, keeping the same $N$. With no
marks there is nothing to prove. Allow the unmarked gaps to be
subdivided into at most $m$ pieces in total, using $G$ for the
resulting pieces. For fixed $c,A,k,m$ we claim uniformly that
$$
 C\le\log_2 x_0+\sum_G S_G+o(N).                               \tag{3}
$$
We use one shift for each marked interval. Their product will
leave just one term involving the initial height.

Suppose (3) fails with $C\ge\log_2 x_0+\sum_G S_G+\xi N$ for some
fixed $\xi>0$ along a sequence $N\to\infty$. Take $\eta>0$ small
with $\theta k\eta<c/2$ and $k\eta<\xi$, subject to one further
bound below. Put $K=\lfloor\eta N\rfloor$ and $U=2^{-cN}$.

### A shift on one interval

Use local dates $0,\ldots,h$ on a marked interval. Set
$\alpha=\log_3(2\lambda)\in[0,1]$. By putting the $K+1$ fractional
parts of $j\alpha$, $0\le j\le K$, into $K$ equal subintervals
and reducing the resulting fraction, choose coprime $p,q$ with
$$
 1\le q\le K,\qquad 0\le p\le q,\qquad
 |\delta|\le1/K,\qquad \delta=q\alpha-p.
$$
We show that
$$
                  J_{i+q}-J_i=p                               \tag{4}
$$
except at $O_\eta(1)$ dates $0\le i\le h-q$. If $h<q$ there
are no comparisons.

Put $w_i=\log_3(x_i/(M\lambda^i))\in[0,1]$ and
$e_i=a_i\log_3(1+1/(3x_i))\in[0,U]$. We have
$$
 \begin{aligned}
 w_{i+1}-w_i&=a_i-\alpha+e_i,\\
 w_{i+q}-w_i&=A_i-\delta+E_i,\qquad
 A_i=J_{i+q}-J_i-p,\quad E_i=\sum_{j=i}^{i+q-1}e_j.
 \end{aligned}
$$
Thus $A_i\in\{-1,0,1\}$ for large $N$. Every block sum
$B_t=\sum_{j=0}^{q-1}w_{t+j}$ is $q/2+O(1)$. Indeed the phases
are within $\epsilon=1/K+qU$ on the circle of the fractional parts
of $w_t-jp/q$. These form a translated grid with sum $q/2+O(1)$.
At most $1+2q\epsilon$ grid points are within $\epsilon$ of zero
on the circle. Allow error one there, including either endpoint
convention, and $\epsilon$ elsewhere. This suffices since
$q\epsilon\le1+N^2U$. Even for overlapping end blocks,
$$
 \sum_{i=0}^{h-q} A_i
 =B_{h-q+1}-B_0+(h-q+1)\delta-\sum_{i=0}^{h-q}E_i
 =O(1+N/K).
$$
If $\delta<0$ a positive discrepancy is impossible. If $\delta>qU$
a negative one is impossible. This proves (4) in both cases.

Suppose $0\le\delta\le qU$. Now each $w_i$ is within $NU$ on the
circle of $w_0-ip/q$, since $\sum_{j<i}e_j$ and $i\delta/q$ both
lie in $[0,NU]$. At $A_i=1$ the phase goes from within $qU$ of
zero to within $qU$ of one, and $E_i\le\delta$. At $A_i=-1$ it
goes the other way, and $E_i\ge\delta$. All such switches start
in one residue class modulo $q$, since $4NU<1/q$ and their grid
points are within $2NU$ of zero on the circle. In that class every
phase lies within $3NU$ of an endpoint. A zero discrepancy moves
the phase by at most $qU$, so successive switches alternate in
sign. For $q=1$ only one nonzero sign is possible, proving (4).

For $q>1$ we have $|3^p-2^q|\ge1$ and
$|3^{p+\delta}-3^p|=O(3^q qU)=o(1)$. Since
$\lambda^q=3^{p+\delta}/2^q$, we get
$$
 |\lambda^q-1|\ge2^{-q-1},\qquad NU=o(2^{-q}).
$$
Take opposite switches at $i<j$. At offsets $1\le t<q$ their
common grid point is at least $1/q-2NU$ from zero on the circle.
Thus $|w_{j+t}-w_{i+t}|\le2NU$ in real distance. Since $j-i$
is a positive multiple of $q$, the ratio
$x_{j+t}/x_{i+t}=\lambda^{j-i}3^{w_{j+t}-w_{i+t}}$ is greater
than one for $\lambda>1$ and less than one for $\lambda<1$.
Subtracting the one-step phase equations at $1\le t\le q-2$
gives $|a_{j+t}-a_{i+t}|\le4NU+U<1$. The two blocks differ by
two odd departures. Thus at offsets $0,q-1$ the positive block
has two odds and the negative block two evens, also when $q=2$.

The correction on an odd departure decreases with the state.
For $\lambda>1$ a positive switch followed by a negative one
would give $E_i>E_j$, contrary to $E_i\le\delta\le E_j$.
For $\lambda<1$ a negative followed by a positive would give
$E_i<E_j$, contrary to $E_i\ge\delta\ge E_j$. Three alternating
switches contain both orders. This proves (4) uniformly in the
slope.

### Applying the shifts together

Return to the segment dates. For the marked intervals indexed by
$b$ form
$$
 P(X)=\prod_b(3^{p_b}X^{q_b}-2^{q_b}),\qquad
 Q=\sum_b q_b\le k\eta N,\qquad D=L-Q>0.
$$
Here $L\ge C\ge\xi N$. Write the expansion as $\sum_t c_t X^{s_t}$
with one term for each choice from the factors, even when exponents
coincide. Each $c_t$ is a signed product of powers of two and three,
$\sum_t|c_t|\le2^k3^Q$, and $P(1)$ is a nonzero integer.

Let $S$ shift forward by one date. Direct subtraction gives
$$
 z_i=2^i3^{-J_i}(2x_i+1),\qquad
 \Delta z_i=z_{i+1}-z_i=2^i3^{-J_{i+1}}.
$$
For interval $b$ with dates $[u,v)$ and $u\le i<v-Q$, apply its
factor last in $P(S)\Delta z_i$. Each term of the other factors
shifts by some $s\le Q-q_b$. The equality
$$
 3^{p_b}\Delta z_{i+s+q_b}=2^{q_b}\Delta z_{i+s}
$$
holds whenever (4) holds at $i+s+1$, whose comparison ends by $v$.
There are at most $2^{k-1}$ such shifts. Thus $P(S)\Delta z_i$ vanishes
on this range apart from $O_{\eta,k}(1)$ dates.

Telescope to obtain the integer identity
$$
 3^{J_L}P(S)z_D=X_0+\sum_{0\le i<D}3^{J_L}P(S)\Delta z_i,
 \qquad X_0=3^{J_L}P(S)z_0.                                    \tag{5}
$$
All indices are at most $L$ and the left side is divisible by $2^D$.
The exact product along the path gives
$$
 2^i3^{-J_i}=\frac{x_0}{x_i}
 \prod_{j<i,\ a_j=1}\left(1+\frac1{3x_j}\right)
 \le x_0 U\exp(NU/3).
$$
Hence $\sum_{i<L}|\Delta z_i|=O(Nx_0 U)$. Before multiplying by
$3^{J_L}$, both the total absolute size of the expanded corrections
and $|P(S)z_0-P(1)z_0|$ are $O_k(3^Q Nx_0 U)=o(x_0)$. Thus $X_0$
dominates the corrections by a factor tending to infinity. Writing
$X_0=3^{J_L-J_Q}b_0$ gives a nonzero integer $b_0$ with
$$
 \log_2|b_0|\le\log_2 x_0+2\theta Q+O_k(1),
$$
since $b_0=3^{J_Q}P(S)z_0$ and $|P(1)|\le2^k3^Q$.

### The product of absolute values

In (5) keep each signed monomial at each exceptional interior
date as a separate coordinate. Group the corrections in each gap
into one coordinate, and those in the last at most $Q$ departures
of each marked interval into one more per interval. Intersect each
group with $[0,D)$ and omit zero groups.

For a nonempty group $[u,v)$ remove the common factor
$2^u3^{J_L-J_{v+Q}}$. The remaining terms are integers. A term
from date $i$ and shift $s=s_t$ has, apart from $c_t$, binary logarithm
$$
 i+s-u+\theta(J_{v+Q}-J_j)
 =v+Q-u-1+\theta(J_{v+Q}-J_j)-(v+Q-j),
 \qquad j=i+s+1.
$$
Here $u\le j\le v+Q$. Summing absolute values bounds the binary
logarithm of the residual magnitude by
$$
 v-u+Q+S_{[u,v+Q)}+\theta Q+k+\log_2(N+1).
$$
For a gap $G=[l,r)$ meeting $[0,D)$ we have $u=l$,
$v=\min(r,D)$ and $r\le v+Q\le r+Q$. Every extra departure
contributes at most $\theta-1$, so $S_{[u,v+Q)}\le S_G+(\theta-1)Q$
even for a suffix wholly beyond $r$. For a marked end the extended
length is at most $2Q$.

Call the correction coordinates $X_j$, $j>0$. Take coordinate
forms at infinity and three, and at two replace the leading form
by the full sum in (5). Normalize $|p|_p=p^{-1}$. The product is
$$
 \Pi=\left|\sum_{j\ge0}X_j\right|_2 |X_0||X_0|_3
             \prod_{j>0}|X_j||X_j|_2|X_j|_3 .
$$
The first factor is at most $2^{-D}$ and $|X_0||X_0|_3\le|b_0|$.
Each isolated monomial contributes one. Each group contributes
at most its residual magnitude. Since $\sum_G|G|=L-C$,
$$
 \log_2\Pi\le
 \log_2 x_0+\sum_G S_G-C+O_{k,m}(Q+\log(N+1)).
$$
Only the groups and the leading term incur a loss here. In
particular the coefficient of $Q$ is independent of $\eta$.
Choose $\eta$ small enough that $\Pi\le2^{-\xi N/2}$ eventually.
With this choice fixed, the number of coordinates is bounded.
Their magnitudes are at most $2^{BN}$ for some fixed $B>0$ by
(5), the height bound and the coefficient estimate.

We use the rational Subspace Theorem in the following form.
For fixed $d\ge2$ take a fixed basis of rational linear forms
$L_{v,j}$ at each $v\in\{\infty,2,3\}$. For fixed $\tau>0$ the
nonzero integral vectors $y$ satisfying
$$
 \prod_{v\in\{\infty,2,3\}}\prod_{j=1}^d |L_{v,j}(y)|_v
 <\|y\|_\infty^{-\tau},\qquad \|y\|_\infty=\max_j|y_j|,
$$
lie in finitely many proper rational linear subspaces.

Pass to a fixed number of coordinates on a subsequence. Choose
a rational linear subspace $V$ of least dimension $d$ containing
infinitely many of the vectors. Restrict to them. On $V$ the
leading coordinate is independent of the span of the corrections.
Indeed any fixed linear combination of them is $o(|X_0|)$.
Keep it and a basis chosen from the correction coordinates.
This projection identifies $V$ with $\mathbb Q^d$ and gives
integral vectors $y$. The full sum at two has coefficient one
on $X_0$, since the omitted corrections are fixed rational
combinations of the retained corrections. Thus the forms still
give a basis at each place. The product cannot increase, since
each omitted nonzero integer has product of absolute values at
least one. In dimension one this same fact contradicts the
saving directly. Otherwise take $\tau=\xi/(4B)$. The inverse
image of one of the theorem's proper subspaces contains infinitely
many retained vectors, contradicting minimality. This proves (3).

## Returning to the fixed escape

First, a single interval from a large state $x$ has length
$h\le(1+o(1))\log_2 x$ uniformly in the band. Otherwise fix
$\epsilon>0$ with $h\ge(1+\epsilon)\log_2 x$ along an unbounded
sequence of starts. Take the first
$H=\lceil(1+\epsilon/2)\log_2 x\rceil$ steps. For $\lambda\ge1$
all states there are at least $x/3$. For $\lambda<1$ positivity
at date $h$ gives $3M\lambda^h\ge1$. Since $x/3\le M\le x$,
the same prefix has minimum at least
$$
 (x/3)(3x)^{-H/h}\gg_\epsilon x^{\epsilon/(2(1+\epsilon))}.
$$
All states are at most $3x(3/2)^H$. Thus (3) applies with ambient
size $H$, fixed positive height exponents and no gaps. It gives
$H\le\log_2 x+o(H)$, a contradiction.

On the fixed escape skip a fixed initial part after which this
single-interval bound gives $h\le2\log_2 x$ at every start.
Any interval cut by this skip still satisfies (1) with its floor
shifted. Fix $0<c<1/2$. In each remaining interval retain just
the steps whose two endpoint values of the lower envelope
$M\lambda^j$ are at least $2^{2cN}$. By monotonicity the discarded
part is one end, possibly the entire interval. Its first state is
at most $6\cdot2^{2cN}$ since $\lambda\ge1/2$. Thus the discarded
length is $O_k(cN+1)$ in total.

Take the maximal runs of states at least $2^{cN}$ containing a
retained interval. There are at most $k$. In each begin at the
first state of the run and stop at its last retained endpoint.
For large $N$ the original start is below threshold, so each run
starts with binary logarithm at most $cN+1$ by one-step growth.
All states through $N$ are at most $2^N x_0$ with $x_0$ the fixed
start. Apply (3) in each run with the original $N$, marking the
retained intervals. Keep discarded ends separate from the original
gaps. Their suffix maxima total at most $\theta-1$ times their
total length. Each used part of an original gap is a suffix, since
the right cutoff of a run is a retained endpoint. Its maximum
is at most the original $S_G$, and no two runs can use the same
gap. The initial skip costs only a fixed number of steps.

Summing gives $C\le\sum_G S_G+O_k(cN+1)+o_c(N)$ on the fixed
path. Divide by $N$, take the upper limit and then let $c$ decrease
to zero. This proves the first bound in (2). Since
$S_G\le(\theta-1)|G|$ and $\sum_G|G|\le N-C$, the second follows.

Finally, if $\log_2 x_i/i\to g$, then $g\ge0$ and
$\max_{i\le N}|\log_2 x_i-gi|=o(N)$ by separating a fixed initial
part. Nonnegative corrections give
$$
 \theta(J_r-J_i)-(r-i)\le\log_2 x_r-\log_2 x_i
 \le g(r-i)+o(N)
$$
uniformly for $0\le i\le r\le N$. Hence $C\le g(N-C)+o(N)$,
which gives the asserted speed bound.
