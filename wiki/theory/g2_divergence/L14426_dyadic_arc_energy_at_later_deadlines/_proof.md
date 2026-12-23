---
name: theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/_proof
desc: |
  Weight odd predecessors and stop at a size or depth cutoff.
  Compare the two deadlines in both directions for the upper
  limit. At an approximant scale, lift predecessors from a
  smaller interval to separate their phases.
tags: []
sources: []
created: 2026-12-23T03:04:59Z
updated: 2026-12-23T03:04:59Z
---

# theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/_proof

***

We prove [[theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/_index|the dyadic bounds of L14426]].
Write $N=2^k$, $f_h(n)=[\tau(n)>h]$, $E_k=E_{I,h_k}(2^k)$,
$K_k=1+E_k$ and
$$
 \alpha=\log_2(3/2),\qquad s=\frac{2401}{3000},\qquad
 \lambda=\frac{201}{200}.
$$
A unit here means an integer prime to three. All arc lengths
are measured on $\mathbb R/\mathbb Z$ of total length one.

## 1. An inverse tree with a prescribed deadline

Fix a positive odd unit $y$ which is nonperiodic for the map
taking an odd site to the next odd site. We first show that
for all sufficiently large $X$ there are $\gg_y X^s$ distinct
units in $[X,2X)$ reaching $y$ within $82\log_2 X$ shortcuts.
The units counted here can be even.

For an odd unit $z$ take as children the unit integers
$$
 x_a(z)=\frac{2^a z-1}{3},\qquad 1\le a\le22 .
$$
Every such child is positive and odd. Its next odd site is
$z$ after exactly $a$ shortcuts. Set $m=3^8$, $B=10^9$ and
$c_a=\lfloor B(3/2^a)^{4/5}\rfloor$. Take $w_0(r)=B$ on
units modulo $m$ and keep all weights zero on nonunits.
For a unit $0\le r<m$ put
$$
 w_{j+1}(r)=
 \min_{z\in\{r,r+m,r+2m\}}
 \left\lfloor \frac1B
   \sum_{\substack{1\le a\le22\\3\mid 2^a z-1}}
   c_a w_j(x_a(z)\bmod m)\right\rfloor .
$$
This formula uses the same arithmetic on the representatives
regardless of parity. The residue of the actual odd parent
modulo $3m$ determines integrality and every child residue
modulo $m$.

The [[theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/evidence/_index|integer calculation for the weight update]]
gives $w=w_{27}>0$ on every unit and
$$
 G=\min_{3\nmid r}\frac{w_{28}(r)}{w_{27}(r)}
   =\frac{7474427107}{7382161348},\qquad
 3(200\cdot7474427107)^{3000}>
     2^{22}(201\cdot7382161348)^{3000}.
$$
The minimum is first attained at $r=3077$. Both floors
round down. Replacing $4/5$ by $s$ multiplies each real
coefficient by at least $(3/2^{22})^{1/3000}$. Thus for the
mass $M(z)=w(z\bmod m)z^{-s}$, using $x_a(z)<2^a z/3$,
$$
 \sum_{\text{children }x} M(x)
 \ \ge\ G(3/2^{22})^{1/3000}M(z)>\lambda M(z).
$$

Root the tree at $y$. Stop each branch when the site first
reaches at least $X/2^{22}$ or the depth reaches
$J=\lfloor40\log_2 X\rfloor$. All sites are below $X$ for
large $X$, since each expanded site is below the size cutoff.
A repeated site at equal depths would have the same path
to $y$ by forward uniqueness. A repeated site at different
depths would make $y$ periodic.

Discount the masses at depth $j$ by $\lambda^{-j}$. The total
discounted mass on the leaves is at least $M(y)$. Even
including leaves that reach the size cutoff exactly at depth
$J$, that depth contributes at most
$$
 O\left(\lambda^{-J}\sum_{1\le z<X}z^{-s}\right)
 =O\left(\lambda^{-J} X^{1-s}\right)=o(1).
$$
Indeed $\lambda^{200}>2$ and $1-s<1/5$. Each remaining leaf
has mass $O(X^{-s})$, giving $\gg_y X^s$ leaves. Double each
into $[X,2X)$. They retain distinct odd parts. If the lifted
start $n$ takes $H$ shortcuts with $j$ odd departures to $y$,
then $2^H y\le n4^j$ since $3x+1\le4x$ for $x\ge1$. Hence
$H\le\log_2(2X)+2J\le82\log_2 X$ for $X\ge2$.

Apply this first to $y=5$, which reaches one in four more
shortcuts. For the other bit, strip factors of two from the
fixed missed start and take one odd return, giving a missed
odd unit $v$. Among $1\le a\le6$ exactly two values give
unit children of $v$, since $2^a v$ runs through the six
units modulo nine and must equal $4$ or $7$ modulo nine.
At most one child can lie on a cycle, as a periodic $v$ has
only one periodic predecessor under odd returns. Choose
a nonperiodic child as $y$. Every site reaching $y$ must
miss one, since the orbit of one cannot reach $v$. We use
these two fixed trees below. Constants involving $y$ may
depend on the original missed start.

## 2. The step function and both bits

Use [[theory/g2_divergence/L14367_arc_energy_of_finite_misses/_proof|Sections 1 to 3 of the proof of L14367]].
They give a period $P=2^a q$ with $q$ odd, depending only on
$I$. At any of our deadlines put
$$
 L_k=2^{k-a},\qquad H_k=h_k-a .
$$
For sufficiently large $k$ there is a binary step function
$g_k$ on the circle with $O_I(K_k)$ breaks and
$$
 \epsilon_k=\|g_k(\cdot+\alpha)-g_k\|_1\ll_I K_k/L_k .
 \tag{1}
$$
Apart from $O_I(K_k)$ unit samples $z\in[L_k,2L_k)$,
$$
 g_k(\log_2(z/L_k))=f_{H_k}(z).
 \tag{2}
$$
Here the periodic intervals for $f_{h_k}$ are sampled at
multiples of $2^a$. Their quotients have the exact deadline
$H_k$. The six comparisons for the odd period $q$ give (1)
and collapse the residue dependence on units in (2). These
steps involve no irrationality measure.

Write $u_k$ for the smaller of the two level set measures
of $g_k$. For any integer $0\le b\le k/2+1$ take
$X=L_k/2^b$. Double the two supplies of Section 1 a further
$b$ times to reach $[L_k,2L_k)$. Both labels apply by $H_k$
since
$$
 82(k-a-b)+4+b\le100k-a\le H_k
$$
for large $k$. The phases of samples so obtained have spacing
at least $1/(2X\ln 2)$ in $[0,1)$ by the mean value theorem.
On the intervals of the less frequent bit the number of
these samples is $O_I(Xu_k+K_k)$, counting one endpoint
allowance per interval. Including the exceptions in (2)
therefore gives, uniformly in $b$ and the deadline,
$$
 X^s\ll_{I,y} Xu_k+K_k .
 \tag{3}
$$

## 3. Consecutive scales

Assume $1\le h_{k+1}-h_k\le D$ eventually, with $D$ a fixed
positive integer. We prove
$$
 \|g_{k+1}-g_k\|_1\ll_{I,D}2^{-k}(K_k+K_{k+1}).
 \tag{4}
$$
Put $L=L_k$. For $0\le t<1$ take a unit $z$ within a bounded
distance of $L2^t$. The unit $2z$ takes one extra step to
reach $z$. Since $H_{k+1}\ge H_k+1$ this yields
$g_{k+1}(t)\le g_k(t)$ outside the exceptions detailed below.

For the other inequality choose a unit $x\equiv-1\bmod 2^D$
with $A=2^{D+1}x$ within $O_D(1)$ of $2L2^t$. For instance
take $x\equiv-1\pmod{3\cdot2^D}$. Its first $D$ departures
are odd, and
$$
 w=T^D x=\frac{3^D(x+1)}{2^D}-1\equiv-1\bmod3 .
$$
With $j=\lfloor t+D\alpha\rfloor$ we have $0\le j\le D$.
The unit $B=2^{D-j}w$ is within $O_D(1)$ of
$L2^{\{t+D\alpha\}}$, where braces denote fractional part.
The paths from $A$ and $B$ reach $w$ in $2D+1$ and $D-j$
steps. Neither has visited one earlier for large $k$. Their
time difference $D+1+j$ covers $H_{k+1}-H_k$. A hit by the
larger deadline from $A$ forces one by the smaller deadline
from $B$. Thus $g_{k+1}(t)\ge g_k(t+D\alpha)$ off exceptions.

For both comparisons remove neighborhoods of radius $C_D/L$
around the wraps at zero, the breaks and the phases of all
misread samples in (2). Do this in the arguments $t$ and
$t+D\alpha$ for the smaller scale and $t$ for the larger.
The derivative of $L2^t$ is at least $L\ln 2$, so for $C_D$
large enough each chosen integer is in the intended interval,
has the intended step value and is read correctly. The total
removed measure is $O_{I,D}((K_k+K_{k+1})/L)$. On the
remainder a difference between the two step functions forces
$g_k(t)\ne g_k(t+D\alpha)$. Its measure is at most
$D\epsilon_k$ by translation and (1). This proves (4).

Set $S_k=\sum_{i\ge k}2^{-i}K_i$. If the sum converges,
(4) gives an $L^1$ limit $g$ with
$\|g_k-g\|_1\ll_{I,D}S_k$. This limit is binary almost
everywhere, by taking an almost everywhere convergent
subsequence. It is invariant under translation by $\alpha$
by (1). Irrationality follows from unique factorization.
Density of these rotations and continuity of translation in
$L^1$ give invariance under every shift, hence constancy
almost everywhere by averaging over shifts. Thus $u_k\ll_{I,D}S_k$.
By (3) with $b=0$ and $K_k\le2^k S_k$ we obtain
$$
 S_k\gg_{I,D,y}2^{(s-1)k}.
$$
This also holds if the sum diverges. If $K_k=o(2^{sk})$,
summing a geometric tail would give $S_k=o(2^{(s-1)k})$.
This contradiction proves the asserted positive upper limit
for $E_k=K_k-1$ after division by $2^{sk}$.

## 4. Scales from rational approximations

Use only $h_k\ge100k$. Suppose $Q^2\le N<2Q^2$ and
$|p/Q-\alpha|<Q^{-2}$ with $\gcd(p,Q)=1$. Choose an integer
$\ell\asymp_I K_k$ at least two and at least eight times
the number of breaks of $g_k$. If $\ell>Q/2$ we already have
$K_k\gg_I\sqrt N$. Otherwise for $1\le j<\ell$,
$$
 \|j\alpha\|_{\mathbb R/\mathbb Z}
 \ge\|jp/Q\|_{\mathbb R/\mathbb Z}-j/Q^2\ge1/(2Q).
$$

If $u_k>\ell\epsilon_k$, the first $\ell$ rotation samples are
all zero on a set of positive measure, and all one on another.
Indeed the first $\ell-1$ inverse translates of the disagreement
set have union of measure at most $(\ell-1)\epsilon_k$.
As in the rotation comparison of L14367, average these bits
as a function of the starting point. On any interval of length
$1/(4Q)$ the average oscillates by at most $1/8$. The $\ell$
translates of the interval are disjoint, so each break costs
at most $1/\ell$. Take right-continuous values and follow the
average from zero until it first reaches or exceeds $1/2$.
The jump is at most $1/8$, so on a following interval $J$
of length $1/(4Q)$ the average stays strictly between zero and
one up to endpoints. Each string there has an adjacent change.
With $D_k=\{t:g_k(t+\alpha)\ne g_k(t)\}$ disjointness gives
$$
 \frac1{4Q}\le
 \sum_{j=0}^{\ell-2}|(J+j\alpha)\cap D_k|\le\epsilon_k .
$$
Equation (1) again gives $K_k\gg_I\sqrt N$.

In the remaining case $u_k\le\ell\epsilon_k\ll_I K_k^2/L_k$.
We may assume $K_k<\sqrt N$. Set $b=\lceil\log_2 K_k\rceil$
in (3). Now $X\asymp_I N/K_k$ tends to infinity uniformly,
and $Xu_k\ll_I K_k$. Hence
$$
 (N/K_k)^s\ll_{I,y} K_k,\qquad
 K_k\gg_{I,y} N^{s/(1+s)}=N^{2401/5401}.
$$
Since $s/(1+s)<1/2$, the same lower bound holds in every
case, and subtracting one preserves it for large $Q$.

## 5. Disagreements at a fixed spacing

For fixed integer $d\ge1$ let $C_{k,h}(d)$ count disagreements
of $f_h$ at $n,n+d$ both in $[N,2N)$. Choose a fixed open arc
$I_d$ whose closure misses every zero of $1-\exp(2\pi i d t)$.
Multiplying the polynomial for $E_{I_d,h}(N)$ by this factor
and applying Parseval on the full circle gives
$$
 E_{I_d,h}(N)\ll_d C_{k,h}(d)+2d .
$$
Indeed the squared differences inside the block are zero or one,
and there are at most $2d$ unmatched boundary terms. This gives
both lower bounds for $C_{k,h_k}(d)$ as well.

Conversely, Section 1 of L14367 partitions the bits into
$O_I(1+E_{I,h}(N))$ intervals of common period $P=P(I)$.
Every disagreeing pair at spacing $P$ crosses an interval
boundary, and each boundary accounts for at most $P$ pairs.
Thus $C_{k,h}(P)\ll_I 1+E_{I,h}(N)$. This comparison is
unconditional and may change the spacing.
