---
name: theory/g2_divergence/L14367_arc_energy_of_finite_misses/_proof
desc: |
  A smooth cutoff gives a finite prediction rule. Six comparisons
  per residue balance the unequal times to a common site. Two
  inverse trees then force a lower bound on rotation disagreement.
tags: []
sources: []
created: 2026-12-23T00:45:05Z
updated: 2026-12-23T00:45:05Z
---

# theory/g2_divergence/L14367_arc_energy_of_finite_misses/_proof

***

We prove [[theory/g2_divergence/L14367_arc_energy_of_finite_misses/_index|the deadline bounds of L14367]].
Only the last estimate of rotation spacing uses L328. Put
$f_h(n)=[\tau(n)>h]$, $e(t)=\exp(2\pi i t)$ and
$K=1+E_{I,h}(N)$. All constants in the proof may depend on the
fixed arc $I$. We indicate any dependence on a missed start.

## 1. From the integral to periodic intervals

Extend the bits on $[N,2N)$ by zero on both sides to a sequence
$w$. Take a nonzero smooth function $\psi$ supported inside $I$
and write $a_j=\int\psi(t)e(-jt)\,dt$. The coefficients are
absolutely summable. Parseval gives
$$
 \sum_{j\in\mathbb Z}|(a*w)_j|^2
 \le \|\psi\|_\infty^2 E_{I,h}(N).
$$

There are fixed integers $p,R\ge1$ and a $\delta>0$ such that
among all two-sided binary sequences $u$ with
$|(a*u)_j|<\delta$ for $|j|\le R$, the bits at $-p,\ldots,-1$
determine the bit at zero. Otherwise choose two such sequences
for each $p=R=l$, $\delta=1/l$, agreeing on the indicated past
and differing at zero. Pass to a common coordinatewise convergent
subsequence. Absolute summability shows that their limiting
difference $d$ satisfies $a*d=0$ everywhere, $d_j=0$ for $j<0$
and $d_0=\pm1$.

To see the contradiction, define the distribution
$D(\phi)=\sum_{j\ge0}d_j\widehat\phi(-j)$ on smooth test functions.
This converges by two integrations by parts. Every Fourier
coefficient of $\psi D$ vanishes, so $D$ vanishes on an open arc
where $\psi$ is nonzero. Pair $D$ with $(1-ze(-t))^{-1}$.
The geometric expansions give $\sum_{j\ge0}d_jz^j$ inside the
unit disk and zero outside. Near a point of the missing arc,
multiply the kernel by a smooth function equal to one near the
support of $D$ and zero near that point. The pairing is unchanged
off the circle and holomorphic across it since the denominator
stays away from zero on the cutoff support. Analytic uniqueness
would give $d_0=0$.

By translation the prediction rule applies to $w$ except at most
$(2R+1)\delta^{-2}\|\psi\|_\infty^2 E_{I,h}(N)$ centers. Within
any run of good centers the preceding $p$ bits evolve
deterministically. Within $2^p$ steps the run ends or a register
state repeats. Split failures and the initial transients into
singletons. This partitions $[N,2N)$ into $O_I(K)$ half-open
intervals with integer endpoints on each of which the bits depend
only on the residue modulo
$$
 P=\operatorname{lcm}(1,\ldots,2^p)=2^a q,\qquad q\text{ odd}.
$$

## 2. Comparisons at different arrival times

Let $L=N/2^a$ and $H=h-a$. For large $N$ and integers
$z\in[L,2L)$ we have $f_h(2^a z)=f_H(z)$. Divide the interval
endpoints by $2^a$, keeping the resulting real endpoints. In
each piece the sampled bits now depend only on $z\bmod q$.

Write $Y=L2^t$ for $0\le t<1$. On each piece let $F_r(t)$ be
its bit for residue $r\bmod q$, filling unused entries arbitrarily
but constantly on that piece. These step functions have a common
set of $O_I(K)$ breaks including the wrap at zero. Put
$\alpha=\log_2(3/2)$ and take $d=1$ or $2$ so that
$3Y/(2d)\in[L,2L)$. This last point has coordinate $t+\alpha$
modulo one.

Use all residues $r$ if $3\nmid q$, and only those prime to three
otherwise. Call this set $U$. Except on $O_I(K)$ intervals of
total length $O_I(K/L)$, we have simultaneously
$$
 F_r(t)\ge F_{s_b(r)}(t+\alpha),\qquad
 s_b(r)=\frac{3r+2^b}{2d}\pmod q,\quad r\in U,\quad 1\le b\le6.       \tag{1}
$$
Indeed choose an odd $x$ with $A=2^b x\equiv r\bmod q$ and
$|A-Y|\le128q$. The progression has spacing $2^{b+1}q$.
The integer
$$
 B=\frac{2^b T(x)}d=\frac{3A+2^b}{2d}
$$
differs from $3Y/(2d)$ by at most $192q+32$. Excluding
neighborhoods of radius $Cq/L$ of all breaks and their inverse
rotations keeps both witnesses in the respective pieces, since
$dY/dt\ge L\ln 2$. This also covers the switch of $d$.
The paths from $A,B$ reach $T(x)$ after $b+1$ and
$b-\log_2 d$ steps respectively. Neither visits one earlier for
large $L$. A hit by $H$ from $A$ thus implies one by $H$ from
$B$, proving (1).

## 3. Balance and reduction to one bit

For each fixed $d$ the arrows $r\mapsto s_b(r)$ stay in $U$.
Each $s\in U$ receives exactly six arrows with multiplicity.
Solve $3r\equiv2ds-2^b\bmod q$.

* If $3\nmid q$, each $b$ gives one solution.
* If $3\parallel q$, three choices of $b$ match $2ds$ modulo
  three. Each fixes $r$ modulo $q/3$ and allows both nonzero
  residues modulo three.
* If $9\mid q$, the six powers run over the units modulo nine.
  Exactly two match $2ds$ modulo three but differ modulo nine.
  Each gives three lifts of a unit modulo $q/3$.

Thus with $G(t)=|U|^{-1}\sum_{r\in U}F_r(t)$ the average of the
six differences per residue is $G(t)-G(t+\alpha)$, even though
$d$ varies. Its integral is zero. Outside the exceptions of (1)
it is nonnegative and at least $1/(6|U|)$ wherever any comparison
is strict. Its absolute value is at most one everywhere. Hence
all the comparisons are equalities off a set of measure $O_I(K/L)$.
This set still has $O_I(K)$ interval components, by the common
breaks and their translates.

Write $q=3^v q'$ with $3\nmid q'$. Discard also the exceptions
translated by $-j\alpha$ for $1\le j\le v$. At either $t$ or
$t+\alpha$, residues equal modulo $q'$ give equal bits. Indeed
$v$ iterations with $b=1$ multiply their difference by $3^v$
times a unit modulo $q$. The set $U$ projects onto every residue
modulo $q'$. There $s_1$ is onto and $s_2-s_1=1/d$ generates
the additive group. By (1) with equality the bits at $t+\alpha$
are constant on $U$, hence so are those at $t$, with the same
value. This includes $q'=1$.

Choose one coordinate $g=F_r$ with $r\in U$. It has $O_I(K)$
breaks and satisfies
$$
 \epsilon=|\{t:g(t+\alpha)\ne g(t)\}|\ll_I K/L.                       \tag{2}
$$
At the samples $t=\log_2(z/L)$ with $3\nmid z$ it equals $f_H(z)$
apart from $O_I(K)$ errors. Indeed the samples within the chart
have spacing at least $1/(2L\ln2)$. Apply this to the exceptional
intervals, using both their total length and their number.

## 4. Both bits occur at the sampled deadline

Use the roots $1$ and a fixed missed odd integer $y$ prime to
three. Such a $y$ exists by stripping factors of two from a missed
start and continuing to the next odd site. For either root $u$
construct a tree of odd predecessors prime to three. At a vertex
$w$ take gaps $s\in\{2,\ldots,7\}$ giving
$$
 w'=(2^s w-1)/3\in\mathbb Z,\qquad 3\nmid w'.
$$
Exactly two gaps work, since the six powers run over the units
modulo nine and $2^s w$ must be $4$ or $7$ modulo nine.
Each $w'$ is positive odd, is less than $43w$, and has next odd
site $w$ after exactly $s$ steps. At fixed depth the leaves are
distinct since the forward odd returns recover all their gaps,
even on a cycle.

Take depth $\lfloor\log_{43}(L/u)\rfloor$ and double each leaf
into $[L,2L)$. All leaves are at most $L$ before doubling, and
their different odd parts keep the samples distinct. Those from
$y$ always miss. Those from one hit within
$$
 7\log_{43} L+\log_2(2L)\le H
$$
for large $N$, since $\beta=\log_{43}2$ satisfies $1+7\beta<3$.
Thus each bit occurs at least $c_y L^\beta$ times among the
sampled units for some $c_y>0$. With
$u_*=\min(|\{g=0\}|,|\{g=1\}|)$, spacing on each interval of
the less frequent bit and the sample error bound give
$$
 c_y L^\beta\ll_I L u_*+K.                                           \tag{3}
$$

## 5. Rotation spacing

Take an integer $m\asymp_I K$, at least two and at least eight
times the number of breaks of $g$. If $u_*\le m\epsilon$, then
(2) and (3) give $K\gg_{I,y}L^{\beta/2}$. Since $43<64$,
$\beta/2>1/12>10/143$. Thus the dependence on $y$ can be absorbed
into the threshold for the weaker exponent.

Otherwise each bit has a positive measure of starting points
whose first $m$ rotation samples all have that bit. Indeed,
the union of the first $m-1$ inverse translates of the disagreement
set has measure at most $(m-1)\epsilon$. Put
$$
 H_m(t)=\frac1m\sum_{j=0}^{m-1}g(t+j\alpha),\qquad
 \Delta=\min_{1\le j<m}\|j\alpha\|_{\mathbb R/\mathbb Z}.
$$
The $m$ translates of an interval of length $\Delta/2$ are
disjoint. Each break of $g$ therefore contributes at most $1/m$
to the oscillation of $H_m$ on that interval. The oscillation is
at most $1/8$. Moving around the circle from a value zero to a
value one, the first jump reaching $1/2$ lands in $[1/2,5/8]$.
On an interval $J$ of length $\Delta/2$ containing this point,
every sampled string has both bits. Each has an adjacent change.
Writing $D=\{t:g(t+\alpha)\ne g(t)\}$, disjointness gives
$$
 \Delta/2=|J|
 \le\sum_{j=0}^{m-2}|(J+j\alpha)\cap D|\le\epsilon.                  \tag{4}
$$

For $1\le j<m$ take the nearest integer $p$ to $j\log_2 3$.
Then $\|j\alpha\|=|j\log_2 3-p|$. The different integers $3^j$
and $2^p$ differ by at least one, and $2^p\le2^{1/2}3^j$.
The mean value theorem gives $\Delta\gg3^{-m}$. By (2) and (4),
$L\ll_I K3^m$, so $K\gg_I\log L$.

Using instead [[theory/g1_tower/L328_rhin87_effective_measure/_index|the two-sided measure in L328]]
at $p/j$ gives $|j\log_2 3-p|>1/(360j^{133/10})$. Hence
$K/L\gg_I m^{-133/10}$ and $K^{143/10}\gg_I L$.
Since $L=N/2^a$ with fixed $a$ depending only on $I$, subtracting
one from $K$ gives both asserted estimates for large $N$.
