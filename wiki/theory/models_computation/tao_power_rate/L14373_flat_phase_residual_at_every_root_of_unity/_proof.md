---
name: theory/models_computation/tao_power_rate/L14373_flat_phase_residual_at_every_root_of_unity/_proof
desc: |
  Place translated sets of targets so no target visits another.
  Route a second odd input to each target and exchange their
  images. The phases make two infinite products with arbitrarily
  many vanishing factors at each root of unity.
tags: []
sources: []
created: 2026-12-23T00:50:53Z
updated: 2026-12-23T00:50:53Z
---

# theory/models_computation/tao_power_rate/L14373_flat_phase_residual_at_every_root_of_unity/_proof

***

For [[theory/models_computation/tao_power_rate/L14373_flat_phase_residual_at_every_root_of_unity/_index|L14373]]
use the first visit count of L13795, the simultaneous meeting
estimate of L13744(b1) and the density criterion of L13806.
All visits and paths in the construction use $T$.
Let $J_k(x)$ count the odd inputs in the first $k$ steps from $x$.

## Two odd inputs

Take $M$ a common multiple of $\ell$ and of $l-1$ for primes
$l>3$ dividing $D$. Choose $q\ge2$ divisible by $M$ and
$p\equiv1\bmod M$ with $p-q>8$ and
$$
          1<r=\frac{2^p}{3^q}<1+\min(1/50,\epsilon/3).
$$
Indeed the fractional parts of $k\log_2 3$ approach $1/M$
from below for arbitrarily large $k$ by irrationality. Use
$q=Mk$ and $p=1+M\lfloor k\log_2 3\rfloor$. Modulo each such
prime $l$ the difference $2^p-3^q$ is one, and it is prime to six.

Choose targets $a$ from the single progression
$$
 (2^p-3^q)a\equiv 3^q-2^q\pmod{2D3^q},\qquad
 b(a)=\frac{2^pa+2^q-3^q}{3^q}.
$$
Then $a$ is odd and prime to three, and $b=b(a)$ is an integer
congruent to $a$ modulo $2D$. Since $b+1$ equals $2^q$ times
the odd integer $(2^{p-q}a+1)/3^q$, the first $q$ departures
from $b$ are odd and $T^q b=2^{p-q}a$. Exactly $p-q$ halvings
then give $a$. All intermediate sites exceed $a$ for large $a$,
as $a<b<ra$.

Exchanging $Ta$ and $Tb$ preserves their residues modulo $D$.
The output difference is $3(b-a)/2<(r-1)Ta$, and even the
smaller output exceeds $b$. Hence every sufficiently large
target meets the size requirements.

## Choosing whole translates

We require every target to reach one, no target to be reached
from $[1,B]$, and no positive iterate of any target to equal
any target, including itself. At a finite stage suppose the old
targets have these properties. We show how to add a translate
of any fixed finite set of offsets containing zero, all distinct
nonnegative multiples of $2D3^q$. The least new target may be
required to lie in any one fixed subprogression of the target
progression and to exceed any fixed bound.

Take $z=(4^h-1)/3$ with $h$ positive and prime to three.
This is odd and prime to three since four has order three
modulo nine. Choose $z$ above every site visited by an old
target or by a start through $B$ that reaches one. Those
orbits have finite union. After $z$ the orbit goes to a
power of two and then to the ordinary cycle.

By L13795 with ternary exponent zero there are $\gg_z Z$
integers $y\in(Z/4,Z)$ visiting $z$ for every sufficiently
large $Z$. The odd returns there are a subsequence of the
shortcut path. Round $y$ up to the prescribed subprogression
and add the fixed offsets. All possible displacements from
$y$ belong to a fixed finite set $H$ of nonnegative integers.
Put
$$
        t=\lfloor(\log_2 Z)/2\rfloor,\qquad
        Y=\lfloor Z^{99/100}\rfloor.
$$
For each positive $d\in H$, L13744(b1) bounds the number of
$y$ in the entire interval with $T^t(y+d)\ne T^t y$ by
$O_d(Z/\sqrt t+2^t)$. Use periods of length $2^t$ and discard
the remainder. Summing before restricting to visitors of $z$
costs $o(Z)$ exceptions. Every path here stays above $z$
through $t$ by the lower bound $Z/(4\cdot2^t)$. Thus all new
targets reach $z$. Before $z$ none can visit an old target,
whose orbit avoids $z$. After $z$ no odd site above one occurs.
Neither an old target nor any start through $B$ can reach a new
target, since that would give it a visit to $z$ followed by one.

We exclude visits within the new set in two time ranges.
For any $x$ and $k$ the affine rule gives
$$
 T^k x=\frac{3^{J_k(x)}}{2^k}x+V,\qquad
               0\le V\le (3/2)^k-1.
$$
The upper bound follows by taking the odd branch at each
update of the constant term. On $2^k$ consecutive inputs the
parity words occur once each. Indeed adding $2^i$ preserves
the first $i$ bits and changes the site at time $i$ by the
odd number $3^{J_i}$, proving the claim inductively. Therefore
the fraction with $J_k>3k/5$ is at most $\lambda^k$ where
$$
                \lambda=(5/4)(3/2)^{-3/5}<1.
$$
Use the mean $(5/4)^k$ of $(3/2)^{J_k}$.

For $k_0\le k\le t$ with $k_0$ sufficiently large, a visit
from $x=y+d$ to $y+d'$ for $d,d'\in H$ requires $J_k(x)>3k/5$.
Otherwise the multiplier is at most $(3^{3/5}/2)^k$ and the
intercept is $o(Z)$, whereas $(y+d')/(y+d)$ tends uniformly
to one. The loss is $O_H(Z\lambda^{k_0}+2^t)$ by summing over
periods and lengths. Choose $k_0$ after $z,H$ so this removes
less than half the visitor lower bound for large $Z$. For
$1\le k<k_0$ the finitely many multipliers all differ from
one and the intercepts are bounded. No such visit is possible
for sufficiently large $Z$.

For later visits let $\mathcal B$ be the union of the forward
paths from $1,\ldots,Y$, including time zero. At most $Y$
sites have two distinct parents in $\mathcal B$. In the finite
graph of edges traversed by any common truncation of these paths,
outdegree is at most one and indegree at most two. Thus the number
of vertices of indegree two is at most the number of indegree
zero, which is at most $Y$. Any violation in the union would
already have a finite witness. Consequently for every finite
$A\subset\mathcal B$,
$$
                    |T^t A|\ge |A|-tY
$$
by forward closure and the one-step loss bound.

All but $o(Z)$ positive integers $x\le2Z$ have $J_t(x)\le3t/5$.
For these,
$$
          T^t x\le 2Z(3^{3/5}/2)^t+(3/2)^t<Y
$$
eventually, since $\log_2 3<8/5$. Apply the loss bound to the
set of such $x$ in $\mathcal B$. Its size is at most $(t+1)Y$,
so $|\mathcal B\cap[1,2Z]|=o(Z)$. Discard every $y$ with some
$y+d$ in this union or with $T^t(y+d)>Y$. There are $o(Z)$
such $y$ since $H$ is fixed. From time $t$ onward all the new
paths stay in $\mathcal B$, which contains none of the new
targets. This completes the selection.

## Sparse exchanges and the phase

First choose a single large $a_0$ by the selection with offset
zero. At stage $i\ge1$ put $s_{i,0}=0$. For each
$j=1,\ldots,\ell-1$ separately add the targets present at the
**start** of that stage translated by $s_{i,j}$. Require
$2D3^q i!$ to divide $s_{i,j}$ by prescribing the base
progression $a_0\bmod 2D3^q i!$. Each new translate may start
above all previously selected inputs $a,b(a)$. Increase its
least target $N$ until the total number of inputs in all pairs
so far, including the whole translate, is at most
$\min(L(N),\ln(2N))$. Impose this also on the first singleton.
Since $b(a)>a$ and both bounds are nondecreasing, the count
holds at every cutoff.

Each target has a unique representation
$$
 a=a_0+\sum_{i\ge1}s_{i,j_i},\qquad 0\le j_i<\ell,\qquad
                   j_i=0\ \text{eventually},
$$
by disjointness of the successive translates. Set
$c_a=\zeta^{\sum_i j_i}$. The pairs $\{a,b(a)\}$ are disjoint.
Indeed $b(a)$ increases strictly with $a$, and equality of any
$b(a)$ with a target would give a forbidden visit.
No path visits two different pairs, since visiting a pair
forces a visit to its target. Let $U$ exchange the two outputs
of each pair.

For a first entry to the union of the pairs at a target $a$
at time $h\ge0$, set $f(x)=c_a\zeta^{J_h(x)}$. Use zero for
entry at a $b(a)$ or no entry. This support lies among visitors
to one and misses $[1,B]$. Off the pairs the required equation
holds by removing the first step. For a pair $a,b=b(a)$,
$$
 f(a)=c_a,\qquad f(b)=f(Ta)=0,\qquad
 f(Tb)=c_a\zeta^{q-1}=c_a/\zeta .
$$
In fact $a$ cannot revisit its pair. From $Tb$ the first entry
is at $a$ with $q-1$ odd departures remaining. The displayed
values give the equation for $U$ and defects $c_a,-c_a$ for $T$.

For $a=a_0$ choose $1\le g\le6$ with $2^g a\equiv4\bmod9$,
possible since two has order six modulo nine. Then
$u=(2^g a-1)/3$ is a positive odd unit modulo three with next
odd site $a$. It is off the path from $b(a)$ to $a$, whose
last odd gap is $p-q+1>6$. Every visitor to $u$ therefore enters
its pair first at $a$. An earlier visit to $a$ would give a
return, and an earlier visit to $b(a)$ would either place $u$
on that path or also give a return. L13795 at $u$ gives positive
lower density. The support indicator changes under $T$ at most
$O(k+1)$ times in $[2^k,2^{k+1})$ by the logarithmic bound.
Since $\sum_{k\ge0}\sqrt{(k+1)/2^k}<\infty$, L13806 gives
existence of the natural density.

## Cancellation at every root

Since $b(a)-b(a_0)=r(a-a_0)$, the two lists of defects give
$$
\begin{aligned}
 E(w)={}&w^{a_0}\prod_{i\ge1}
          \left(\sum_{j=0}^{\ell-1}\zeta^j w^{s_{i,j}}\right)\\
 &-w^{b(a_0)}\prod_{i\ge1}
          \left(\sum_{j=0}^{\ell-1}\zeta^j w^{r s_{i,j}}\right).
\end{aligned}
$$
The scaled exponents are integers. In each product, including
every tail, distinct eventually zero digit strings give distinct
exponents. This follows for tails by padding the omitted digits
with zeros. The expansions converge absolutely for $|w|<1$ by
the geometric series bound, and the coefficient at $a_0$ is one.

At any fixed root of unity $\omega$ both kinds of factor vanish for every
sufficiently large $i$. Both $s_{i,j}$ and $r s_{i,j}$ are
multiples of $i!$, and $\sum_{j=0}^{\ell-1}\zeta^j=0$. In each
product take a finite prefix containing $m>A+j+1$ vanishing
factors. Its derivative of order $v\le j$ is
$O(|w-\omega|^{m-v})$. The tail has coefficients of modulus
at most one, so its derivative of order $j-v$ is bounded by
$(j-v)!(1-|w|)^{-1-j+v}$. The product rule in the stated cone
gives $E^{(j)}(w)=O((1-|w|)^{m-j-1})$.

Finally $f(2x)=f(x)$, so $F(w^3)-F(w^6)$ keeps just the odd
inputs. The average over the cube roots in $R$ keeps the
terms $f(y)w^{2y}$ with $y\equiv2\bmod3$. Each occurs once
at $y=Tx$ for odd $x$, with $2y=3x+1$. Thus
$$
                        R(w)=\frac w\zeta E(w^3).
$$
This is nonzero. Since $|w^3-\omega^3|\le3|w-\omega|$ and
$1-|w|\le1-|w|^3\le3(1-|w|)$, the chain rule gives the same
estimates for $R$ at $\omega$ from those for $E$ at $\omega^3$.
