---
name: theory/models_computation/tao_power_rate/L14326_component_sizes_at_the_prefix_peak/_proof
desc: |
  Count arrivals at a small tilted minimum once the path fits.
  Before the peak a large component forces a deep predecessor
  with an unusually high odd count. Count these predecessors
  over all early exits at once.
tags: []
sources: []
created: 2026-12-23T00:44:14Z
updated: 2026-12-23T00:44:14Z
---

# theory/models_computation/tao_power_rate/L14326_component_sizes_at_the_prefix_peak/_proof

***

For the [component bounds](_index.md) use the shortcut $T$,
the first minimizing date $h$ and the peak $Z$ of the statement.
Write $P(x)=T^{h(x)}x$ and $\log=\log_2$. Since each orbit
value is at least one, no date beyond $128\log x$ can minimize
the score. Hence $P(x)\le x$. Each head $z=P(x)$ is odd since
a halving strictly decreases the score. Comparing scores on the
suffix gives $P(z)=z$.

## 1. Two uniform estimates

By [[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|L14115, Section 1, after (1) and in (2)]]
there are absolute $\beta,c>0$ such that for $V,H\ge1$ and
integers $l\ge1$,
$$
 \begin{aligned}
 \#\{u\le V:P(u)>H\}&\ll VH^{-\beta},\\
 \#\{u\le V:\exists j\in[l,h(u)],\ T^ju>V2^{-j/8}\}
      &\ll V e^{-cl}.
 \end{aligned}                                                    \tag{1}
$$
All starts counted here are positive integers.

For each odd $z$ prime to three with $P(z)=z$, the number of odd
$u\le V$ with $P(u)=z$ is $\gg V/z$ uniformly as $V/z\to\infty$.
Indeed, [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
with $d=e=0$ counts odd $u$ with $T^r u=z$ for some $r\ge0$
and $T^i u>2^{(r-i)/128}z$ for $0\le i<r$. The coefficient
$b_z$ is bounded below by a positive absolute constant. The strict
inequalities exclude all earlier minimizers, and $P(z)=z$ excludes
any lower later score. Thus the arrival date is $h(u)$.

## 2. At and above the peak

Fix $0<\varepsilon<1/2$. Work on $D\le x<2D$ for a large power
of two $D$. Choose
$$
 0<q<\min\{\varepsilon/3,\ c\varepsilon/(3\ln 2)\}.
$$
Discard $P(x)>D^q$ at cost $O(D^{1-q\beta})$ by (1).
If $3\mid P(x)$, every predecessor on the way to it must be
a doubling backwards, since an odd departure has image prime
to three and halving preserves that property. The remaining
heads divisible by three cost $O(D^q\log D)$ starts in all.

For each retained $x$, let $z=P(x)$ and take any $Y\ge Z(x)$.
The component contains $z$, including at equality. Put
$$
 l=\lfloor(\varepsilon/3)\log Y\rfloor,\qquad
 V=\lfloor Y/2^l\rfloor .
$$
Since $z\le D^q\le Y^q$ and $V\gg Y^{1-\varepsilon/3}$,
the arrival estimate supplies $\gg V/z$ starts through $V$.
For each such start the first $l$ steps stay in $[1,Y]$ by
$Tu\le2u$. By the second bound of (1), discarding at most
$O(Ve^{-cl})$ starts keeps the whole route to $z$ inside
$[1,Y]$. This loss is $o(V/z)$ uniformly since
$ze^{-cl}\ll Y^{q-c\varepsilon/(3\ln 2)}$. Consequently
$$
 |B_Y(x)|\gg V/z\gg Y^{1-\varepsilon/3-q}.
$$
The exponent exceeds $1-\varepsilon$, so the claimed lower bound
holds for all large $D$ uniformly in $Y$. Discarding arrivals
reduces only the lower bound on the size of the component of $z$
at this cutoff. It creates no further exceptions among the
original starts.

## 3. Below the peak

Suppose $x\le Y<Z(x)$. Let $j$ be the first date with $T^j x>Y$.
Then $1\le j<h(x)$ since $P(x)\le x$. Put
$$
 k=\lfloor(\varepsilon/2)\log D\rfloor,\qquad
 m=\lfloor k/1000\rfloor .
$$
For all large $D$ and $j>m$ one has $2D\,2^{-j/8}<D$.
The second estimate of (1) with $V=2D$ therefore covers every
start admitting any such exit at cost $O(D e^{-cm})$.

Consider $j\le m$. The last vertex $v=T^{j-1}x$ before exit
has no successor inside the graph. In a finite graph with at
most one outgoing edge per vertex, following arrows ends at
a sink or a cycle. The terminal object is the same at both
ends of every retained arrow, so every vertex in $B_Y(x)$
reaches $v$ within the cut. We have
$$
 D/2<v\le Y<T^j x<2^{m+1}D .
$$
At most two vertices map to any given integer. Hence fewer
than $2^k$ vertices can reach $v$ in fewer than $k$ steps.
If $|B_Y(x)|>Y^\varepsilon$ then $Y^\varepsilon\ge2^k$
forces some path of at least $k$ steps to $v$. Its last
$k$ steps start at a vertex $u\le Y$.

Every site in these steps exceeds $D/2^{k+1}>16$ by
$Tw\le2w$ read backwards from $v$. At an odd departure
$2Tw/w=3+1/w\le49/16$, and at an even departure the ratio
is one. Thus the number $i$ of odd departures satisfies
$$
 (49/16)^i\ge 2^k v/u>2^{k-m-2}.
$$
It follows that $i\ge3k/5$ for large $k$, since
$(3/5)\log(49/16)<999/1000$.

The whole interval $[1,2^{m+1}D]$ comprises complete blocks
of length $2^k$. Each block realizes every parity word of
length $k$ once. Indeed, the first $a$ parities depend only
on the class modulo $2^a$ by iteration. For the two lifts
modulo $2^{a+1}$ take representatives differing by $2^a$.
After $a$ steps they differ by $3^b$, where $b$ counts the
odd departures. Their next parities are opposite, proving
the assertion by induction. Among fair words the fraction
with $i\ge3k/5$ is
at most $e^{-k/50}$. To see this, the exponential moment of
$i-k/2$ at $t>0$ is $\cosh(t/2)^k\le e^{kt^2/8}$.
Use $t=2/5$ and the threshold $k/10$.

There are at most $2^{m+1}D e^{-k/50}$ choices for $u$,
hence at most this many for $v=T^k u$. Each $v$ accounts
for fewer than $2^m$ possible $x$ over **all** depths
$j-1<m$ and all cutoffs together. The number of exceptions
from early exits is therefore at most
$$
 2^{2m+1}D e^{-k/50}.
$$
Since $2m\ln2\le(2\ln2)k/1000$, this saves a fixed power
of $D$. All costs in the shell are $O_\varepsilon(D^{1-\delta})$
for a common $0<\delta<1$. Summing the geometric series over
dyadic shells meeting $[1,X]$ proves the statement.
