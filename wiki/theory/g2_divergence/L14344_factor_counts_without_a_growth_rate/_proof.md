---
name: theory/g2_divergence/L14344_factor_counts_without_a_growth_rate/_proof
desc: |
  Cut earliest copies of short words and bound their cost on
  each interval of positive limiting log height. Count low
  starting positions by parity residues. Decode distinct factors
  with one sequence of binary tests.
tags: []
sources: []
created: 2026-12-23T00:41:40Z
updated: 2026-12-23T00:41:40Z
---

# theory/g2_divergence/L14344_factor_counts_without_a_growth_rate/_proof

***

Use the notation of
[[theory/g2_divergence/L14344_factor_counts_without_a_growth_rate/_index|L14344]]
and binary logarithms. We give the repeated-summands estimate
needed here, a case of the proposition on repeated summands in
`paper/parts/p07_machinery/separation_lemmas.tex`. Its only
imported input is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

## A segment that stays high

Consider $l$ steps starting at $y=y_0$, with $y_t=T^ty$. Fix
$c,C>0$ and $K\ge1$. Suppose $\log y\le Cl$ and $\log y_t\ge cl$
for $0\le t\le l$, including the output. Partition the word into
at most $K$ nonempty pieces. If $D$ is the sum of the lengths
of the distinct pieces, counting each word once, then
$$
                    l\le\log y+\theta D+o(l) .                \tag{5}
$$

Let $J_t$ count odd inputs before $t$ and set $g_t=2^t3^{-J_t}$.
A piece $B$ of length $d$ with $s$ ones takes $z$ to
$(3^sz+A_B)/2^d$. Its integer constant satisfies
$$
 0\le A_B\le\sum_{i=0}^{d-1}2^i3^{d-1-i}=3^d-2^d.
$$
Write $c_B=A_B/3^s$. At the successive piece starts $t_i$ use
$G_i=g_{t_i}$ and denote the pieces by $B_i$. Telescoping gives
$$
        g_l y_l=y+\sum_i G_i c_{B_i}.
$$
Each term $G_i c_{B_i}$ is the increase of $g_t y_t$ across
its piece. Since
$$
 \frac{g_t y_t}{y}=\prod_{u<t,\ y_u\text{ odd}}
                   \left(1+\frac{1}{3y_u}\right)
                  =1+O(l2^{-cl}),
$$
every term is at most $2^{-cl/2}y$ for large $l$. Omit terms
and generators with $c_B=0$.

### The product estimate

Use $S=\{\infty,2,3\}$ with $|p|_p=p^{-1}$. Suppose nonzero
vectors in $\mathbb Z[1/6]^r$ can be cleared by a common power
product of two and three to integral vectors of maximum norm
at most $2^{O(l)}$. Suppose also that no fixed nonzero rational
linear form vanishes on infinitely many of the vectors. For
any fixed basis of rational linear forms at each place,
$$
                 \prod_{v\in S}\prod_{i=1}^r
                     |L_{i,v}(z)|_v\ge 2^{-o(l)} .           \tag{6}
$$
Indeed clearing preserves the product. For $r\ge2$, an exponential
saving along a subsequence gives the Subspace Theorem inequality
with a fixed positive exponent. One proper rational subspace
would recur. For $r=1$ the product of the three absolute values
of a nonzero integer is at least one, and the fixed coefficients
cost only a constant.

### Selecting the forms

Suppose (5) fails by $\epsilon l$ for a fixed $\epsilon>0$ along
a sequence $l\to\infty$. Fix the number of pieces, their equality
pattern and the zero terms on a subsequence. Take $0<\tau<\epsilon$.
For $j\ge0$ let $\mathcal H_j$ list the monomials in the $G_i$
of total degree at most $j$, including one. Choose a fixed $s$
with $(1+\tau)^s>(s+1)^K$.

Consider the list
$$
             yh,\qquad c_B h\qquad (h\in\mathcal H_s)
$$
using each distinct nonzero $c_B$ label once per word. Every entry
has logarithmic height $O(l)$ and denominator a power of three.
Pass to a subsequence on which the weight $\lim l^{-1}\log|z|$
exists for each entry $z$. These limits are finite. For each rational
linear combination of the list in turn, restrict to a subsequence
where it always vanishes or never vanishes. A diagonal subsequence
makes each fixed combination either eventually zero or eventually
nonzero. Work in the rational vector space of these sequences
modulo eventual equality. Any independent sublist now satisfies
the hypotheses of (6).

Let $r_j$ be the rank of the $yh$ with $h\in\mathcal H_j$.
For each $B$ the corresponding $c_Bh$ have rank at most $r_j$
by multiplying relations by $c_B/y$. Since $r_0=1$ and
$r_s\le(s+1)^K$, some $j<s$ has $r_{j+1}\le(1+\tau)r_j$.

Choose a basis greedily from the list through degree $j+1$ in
order of increasing weight. At equal weight take $yh$ first,
and among these take smaller degrees first. Exactly $r_j$ of
the selected entries are $yh$ of degree at most $j$. To see this,
suppose such an entry is passed over. It is a fixed combination
of earlier selected entries. Its difference from the combination
of the same-weight entries is a combination of strictly smaller
weight. Every same-weight entry used here is of type $yh'$ and
degree at most $j$.

After dividing by $y$, the difference on the left is a fixed
combination of units $h,h'$ of the same weight. It must vanish
eventually. Otherwise express it on an independent sublist of
those units and replace a coordinate with nonzero coefficient by
that form at infinity. Use the coordinate forms at two and three.
Each unit has product of absolute values one, so the new product
is the magnitude of the difference divided by that of the replaced
unit. The weight gap makes this exponentially small, contradicting
(6). Here independence of the units is equivalent to independence
after multiplication by $y$. Thus all omitted $yh$ through degree
$j$ lie in the span of the selected ones of those degrees, proving
the count.

### Paying once for each piece

Use the selected basis as coordinates at infinity and three.
At two replace each selected $yh$ of degree at most $j$ by
$$
             h g_l y_l=yh+\sum_i c_{B_i}(hG_i).
$$
Each added term has degree at most $j+1$ and weight strictly
below that of $yh$, by the bound on the increase across a piece.
It is a fixed combination of earlier basis entries. The simultaneous
replacements are triangular with diagonal one.

Each replaced entry contributes at most $y2^{-l}$ to (6), since
$y,y_l$ are integers, $|g_l|_2=2^{-l}$ and $h$ is a unit. Other
$yh$ contribute at most $y$. Each $c_B h$ contributes at most
$A_B\le 3^{|B|}$. At most $r_{j+1}$ entries of each type, with
$B$ fixed for the latter, were selected. Hence the log product
is at most
$$
 r_{j+1}(\log y+\theta D)-r_j l
 \le r_j\big((1+\tau)(1-\epsilon)-1\big)l .
$$
This contradicts (6), proving (5) for fixed $c,C,K$.

## From repeated factors to a cut

Take $k=\lfloor\lambda N\rfloor$ and assume there is a repeated
factor of that length. We use the first-occurrence construction
of [[theory/g2_divergence/div/L13872_threefold_residence/_proof|L13872]],
giving details for restriction to a subinterval. Fix
$0<\delta<\lambda/3$ and take $q=\lfloor\delta N\rfloor\ge1$.
Tile $V$ in lengths $q$ with a possible shorter final tile. For
each tile choose its earliest occurrence anywhere in $V$.

There are $R=N-k+1-p_V(k)>0$ starts $s$ whose length-$k$ factor
has an earlier copy. None of the chosen occurrences can meet
$$
                         [s+q-1,s+k-q+1).
$$
An interval of at most $q$ letters meeting this middle portion
would be wholly in $[s,s+k)$ and could move to an earlier copy,
even if the copies overlap. The $R$ middle portions have distinct
integer starts and common length $k-2q+2$. Their union contains
at least $k-2q+2+R-1=N-p_V(k)-2q+2$ letters.

Subdivide the union of earliest occurrences at all their endpoints
and copy each subdivision back to the original tile. The resulting
pieces number $O_\delta(1)$ and are copies of disjoint cells in
the union. In particular their distinct length satisfies
$$
                            D\le p_V(k)+2q-2.                 \tag{7}
$$
To restrict to any subinterval, make its first endpoint a cut.
If this splits a piece, split every occurrence of that piece in
the partition at the same offset. Do the same for the second
endpoint and discard pieces outside. Each such operation can
at most double the number of pieces and cannot increase $D$.

## Counting low positions and high intervals

Take a subsequence attaining $P$. If $P=1-\lambda$ we already
have (2). Otherwise a repeat exists eventually. Let $u=0$ or $N$
be the window start and interpolate linearly at the mesh points
$$
          f_N(t/N)=N^{-1}\log(x_{u+t}+1)\qquad(0\le t\le N).
$$
All slopes lie in $[-1,a]$ because
$1/2\le(Tz+1)/(z+1)\le3/2$. At zero $f_N(0)\le b+o(1)$ since
$x$ is fixed. By compactness pass to a uniformly convergent
subsequence with nonnegative limit $f$. It has the same slope
bounds on secants and $f(0)\le b$.

Call $[0,1-\lambda]$ the readable interval. Its subset with
$f<\lambda$ has length at most $P$. Indeed take a finite union
of closed intervals in this subset. By a strict margin and uniform
convergence, all corresponding mesh inputs are below $2^k$ for
large $N$, and their length-$k$ words fit since
$(1-\lambda)N\le N-k$. These inputs are distinct since the orbit
escapes. Two equal words would force $2^k$ to divide their input
difference by subtracting the affine identities with odd leading
coefficient. Hence there are at most $p_V(k)$ such mesh points.
Divide by $N$, pass to the limit and exhaust the relatively open
low set.

For each component $I$ of $\{f>0\}$ in $[0,1]$, with left
endpoint $s$, we claim
$$
                         |I|\le f(s)+\theta P .               \tag{8}
$$
Take a fixed closed interval $[v,w]$ of positive length strictly
inside $I$. Round the endpoints inward to the mesh. All its
states, including the output, have log height bounded below by
a fixed positive multiple of $N$ and above by $O(N)$.
The difference between $\log x_i$ and $\log(x_i+1)$ is at most
one. With $l=(w-v)N+O(1)$ use (5) on this interval and (7) on
the restricted partition. At fixed $\delta$ and interval, first
send $N$ to infinity to get
$w-v\le f(v)+\theta(P+2\delta)$. Send $\delta$ to zero and
then approach the endpoints of $I$. This proves (8). It counts
the same word again if used in a different component.

Consider just those components reaching height at least $\lambda$
at a readable time. There must be one, by the low count and
$P<1-\lambda$. Between two such components a descent to zero
takes at least $\lambda$ units of time and the next ascent takes
at least $\lambda/a$. Hence there are finitely many, say $m$.
Their total length is at most $b+m\theta P$ by (8), since only
one can begin with positive height.

In each component mark the first and last readable times at or
above $\lambda$. Between consecutive components, the part from
the earlier last mark to the end of its component and the part
from the start of the next component to its first mark are low
and readable except at endpoints. Together they have length at
least $\lambda+\lambda/a$. In the prefix the first ascent from
zero also uses at least $\lambda/a$. These disjoint low portions
therefore use at least
$$
       (m-1)(\lambda+\lambda/a)+e\lambda/a=g_m\lambda .
$$
This proves the first inequality in (1). After the very last mark
there is at least $\lambda$ more length in its component, either
to descend to zero or to reach the end of the window. None of
that length consists of readable high times. Thus
$$
  1-\lambda\le P+\big(b+m\theta P-g_m\lambda-\lambda\big).
$$
This gives the other inequality, including when the last mark
is exactly at $1-\lambda$. For $m=1$ use the second inequality,
and for $m\ge2$ the first, to obtain (2).

For the numerical comparisons use $\theta<317/200$. Indeed
$3^{25}/2^{40}<37/48$ and $8\cdot37^8<48^8$. Replacing $\theta$
by $317/200$ in (2) can only lower the bound. In the prefix
at $\lambda=1/10$ the second and third terms then become
$517/1170$ and $27400/60489$. In the next window at
$\lambda=1/17$ they become $317/1989$ and $83/517$.
The respective minima exceed $0.4418$ and $0.1593$.

## A common decoder

For any word fix a predictor in dimension $D$ and denote its
pre-score states by $\rho_i$ and losses by $e_i$. At a guessed
prefix $v$ let $U_v$ be the composition of the updates for the
letters of $v$ in order, starting with the identity for the empty
prefix. Use the binary effects $U_v^*(M_0),U_v^*(M_1)$ on the
initial state of the factor. Here the adjoint is for the trace
pairing, so the effects are positive and sum to the identity.

Build a single depth-$k$ measurement tree using these tests.
A test with first effect $B$ uses a fresh two-dimensional register
initialized in its first basis state. Its projections are
$$
 \Pi=\begin{pmatrix}B&\sqrt{B(I-B)}\\
               \sqrt{B(I-B)}&I-B\end{pmatrix},
                 \qquad I-\Pi .
$$
Multiplication verifies $\Pi^2=\Pi$. The first block gives the
stated marginal on an undisturbed input. The tree uses earlier
outcomes to choose the next test. Its leaf effects $Q_v$ on the
original $D$ dimensions are positive and sum to the identity,
by summing complementary outcomes at each node and restricting
to the initialized registers.

For a factor starting at $i$, purify $\rho_i$ to a unit vector
$\psi$ including all fresh registers. Along its correct path
let $\Pi_l$ be the required projection at step $l$, acting as
identity on unused registers and the purifying space. On the
original vector,
$\|(I-\Pi_l)\psi\|^2=e_{i+l-1}$ by the pullback through the
correct updates. Put $\psi_0=\psi$, $\psi_l=\Pi_l\psi_{l-1}$
and $d_l=\psi_{l-1}-\psi_l$. The failure probability $f$ satisfies
$$
 \begin{aligned}
 f&=1-\|\psi_k\|^2=\sum_{l=1}^k\|d_l\|^2\\
  &=2\operatorname{Re}\left\langle\psi,\sum_l d_l\right\rangle
                        -\left\|\sum_l d_l\right\|^2\\
  &\le 2\operatorname{Re}\sum_l\langle(I-\Pi_l)\psi,d_l\rangle
   \le 2\sqrt{f\sum_{t=i}^{i+k-1}e_t}.
 \end{aligned}
$$
Here $\Pi_l d_l=0$. Thus $f\le4\sum_{t=i}^{i+k-1}e_t$,
including when the right side exceeds one.

Select one start $i$ per distinct factor $v$. Its success
probability $\operatorname{tr}(Q_v\rho_i)$ is at most
$\operatorname{tr} Q_v$. Summing gives at most $D$, while each
loss is used by at most $k$ selected factors. This proves (3).

## Choosing a length for the loss budget

For an integer $j\ge1$ set
$$
          \lambda=\frac{a(1-b)}{\theta(1+j(j\theta+e))}.
$$
This lies in $(0,1)$ and $1-\lambda\ge g_{j+1}\lambda$, since
$(1-b)(a+j\theta+e)\le\theta(1+j(j\theta+e))$.
If (1) holds with $m>j$, its first inequality gives
$P\ge g_{j+1}\lambda$. For $m\le j$ use
$$
 1-b+g_m\lambda-(1+m\theta)g_{j+1}\lambda
       =(j-m)\frac{\theta\lambda}{a}(j\theta+e-1)\ge0.
$$
The second inequality now gives the same conclusion. Subtracting
$4\lambda E$ by (3) proves (4).

For $E=1$ take $j=2$ in the prefix and $j=3$ in the next window.
The numerators of (4) become $5-2\theta$ and
$(2-\theta)(4-\theta)$, respectively. Increasing $\theta$ to
$317/200$ decreases both bounds to $18300/148039>0.1236$ and
$40089/967801>0.0414$. These strict comparisons give the eventual
claims without an effective threshold.
