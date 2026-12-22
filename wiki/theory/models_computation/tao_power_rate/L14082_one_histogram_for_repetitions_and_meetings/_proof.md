---
name: theory/models_computation/tao_power_rate/L14082_one_histogram_for_repetitions_and_meetings/_proof
desc: |
  Use a smaller tilt to bound the discarded mass, then compare finite groups by concavity.
tags: []
sources: []
created: 2026-12-17T21:45:58Z
updated: 2026-12-17T21:45:58Z
---

# theory/models_computation/tao_power_rate/L14082_one_histogram_for_repetitions_and_meetings/_proof

[[theory/models_computation/tao_power_rate/L14082_one_histogram_for_repetitions_and_meetings/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14082_one_histogram_for_repetitions_and_meetings/_index|notation of the statement]].
All constants may depend on $q$. Write $\alpha=0.90679804$
and fix rational $\alpha<r<q$.

## A first site with a summable power

For rational $0<c\le1/128$ let $P_c(x)$ be the site at the
first minimum of $2^{ci}T^i x$ over $i\ge0$, at date $j_c(x)$.
The search is computable since $j_c(x)\le(\log_2 x)/c$.
This date is the first visit to $D_c=\{x:j_c(x)=0\}$.
Indeed the winner minimizes its own tail and any earlier visit
would give an earlier value no larger. Omit the subscript at
$c=1/128$. Since $D_c\subset D$, the dates add and $P_c=P_c\circ P$.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
the original site law $\pi$ is computable in total variation,
with $\pi(h)\ll1/h$ and $\pi(C)=d_C$. There is $\eta>0$
with $\#(D\cap[1,X])\ll X^{1-\eta}$ by Section 1 of the
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_proof|proof of L13817]].
In particular $\pi([X,\infty))\ll X^{-\eta}$ and $\pi$
has a finite log moment. The law $\mu=(P_c)_*\pi$ is computable
for fixed $c$ and has the same component masses.

We choose $c$ small enough that
$$
 \#(D_c\cap[1,X])\ll X^r,\qquad
 \mu([X,\infty))\ll X^{r-1}.                                  \tag{2}
$$
Take an integer $K>1$ with $K\eta>1-r$. Partition $[1,K]$
into finitely many intervals $[v,w]$ of length below $r-\alpha$.
For each choose $0<u<1/w$ and $\epsilon>0$ with
$$
 w(1-(1-\alpha)u+\epsilon)-v<r-1.
$$
Indeed at $u=1/w$ and zero slack this reads $w-v<r-\alpha$.
For each pair of parameters take the horizon constant $A$
of [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
and require $c(A+1)<1/w-u$. If $X^v\le h\le X^w$ with
$X\ge2$ and $P_c(h)\ge X$, then throughout the first
$\lceil A\log_2 h\rceil$ steps
$$
 T^i h\ge X2^{-ci}\ge h^u .
$$
Here the tilted minimum value is at least its site. Apply
L13886 with zero corrections through $X^w$ and charge
$O(X^{-v})$ per original head. The sum over this interval
is $O(X^{r-1})$. Heads below $X$ cannot qualify and heads
above $X^K$ cost $O(X^{-K\eta})$. For the first bound of (2)
take one more use of L13886 with $u$ close to one and exponent
below $r$, shrinking $c$ to satisfy $c(A+1)<1-u$. Each
$h\in D_c$ with $h\ge2$ then satisfies its survival condition.

On each octave, concavity and (2) give
$$
 \sum_{X\le h<2X}\mu(h)^q
 \ll (X^r)^{1-q}(X^{r-1})^q=X^{r-q}.
$$
Thus for some fixed integer $B_0$,
$$
 \sum_{h>L}\mu(h)^q\le B_0 L^{r-q}\quad(L\ge1).                \tag{3}
$$
The choice of $c$ and this constant need not be effective
in the inputs to L13886. They are fixed in the existence
claims about algorithms.

## Replacing the first visit

Let $\phi$ be the standard normal density,
$G(m)=R^{-1}\phi((m-N)/R)$ and $t=5b$.
Apply [[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817 (1)]]
to $A=D_c$ with error parameter $1/2$. The initial target
$A\cup D$ is $D$, and its first-site law is $\pi$. The joint
law at first visit to $D_c$ differs in summed absolute error
by $O(b^{-1/4})$ from
$$
              \sum_{h:P_c(h)=z}\pi(h)G(m-j_c(h)).
$$
The sample normalization costs $O(2^{-b})$. Dropping the
shifts costs $O(\sum_h\pi(h)j_c(h)/R)=O(1/R)$ by integrating
the absolute Gaussian derivative. Outside $0\le m\le t$
the unshifted Gaussian has exponentially small mass since
$1/g<5$. The same truncation of the true law costs at most
that tail plus the comparison error. Consequently
$$
 \sum_y |p_y-\widetilde p_y|\ll b^{-1/4},\qquad
 \widetilde p_y=\sum_{\substack{0\le m\le t,\ z\ge1\\
                     T^{t-m}z=y}}\mu(z)G(m).                   \tag{4}
$$

Write $V_b(p)$ for the expression on the left of (1).
The function $f_b$ is increasing, concave and subadditive.
Its Lipschitz constant is $b^{1-q}$, so (4) costs
$O(b^{3/4-q})$ in $V_b$. A single head of mass $d$
contributes at most
$$
 (R I_q)^{-1}d^q\sum_m\phi((m-N)/R)^q\ll_q d^q
$$
even if sites repeat. Thus deleting heads $z>L$ costs at
most $O(L^{r-q})$ by (3) and subadditivity.

For a path with no repeat through $t$, the contribution of
a head of mass $0\le d\le1$ alone is
$$
 (R I_q)^{-1}\sum_{m=0}^t f_b(d\phi((m-N)/R))
                   = d^q+O(b^{-1/2}).                         \tag{5}
$$
Indeed $I_q=\int_{\mathbb R}\phi^q$. For the pure power use
a mesh sum with error $O(1/R)$ by bounded variation. For the
linear cutoff the pointwise loss is at most $b^{-q}$, used
within $\ln b$ standard deviations. The remaining Gaussian
power tail is smaller than any inverse power. This proves
the uniform error since $q>1/2$.

## The limit

Keep a fixed finite list of heads in (4). Every fixed finite
set of sites contributes $O_{\rm list}(R^{q-1})$ when its size
is bounded in terms of this list, disposing of periodic paths
and the initial pieces of escaping paths. For each escaping
component align the retained paths on one representative
by fixed shifts of $m$. Each shift $s$ costs $O(|s|/R)$
in first norm for the truncated Gaussian by bounded variation.
The resulting change in $V_b$ is $O_{\rm list}(b^{1-q}/R)$.
Hence (5) applies on the common path with the sum of its
retained head masses. Exhaust the list using (3) both for
$V_b$ and for the sum of component powers. This proves (1).

## Decoding

For positive integers $L,n$ take the heads $z\le L$ with
$z\in D_c$. Group by the transitive closure of meetings
through date $n$ on each path. Mark a group if any member
has a repeat through date $n$. Set
$$
 U(L,n)=B_0 L^{r-q}+\sum_{G\ {\rm unmarked}}\mu(G)^q .
$$
Then $U(L,n)\ge W$. Indeed (3) pays for omissions,
a witnessed meeting stays within a component, and merging
can only decrease the sum of powers. Every marked group is
eventually periodic. At fixed $L$ the partition and flags
eventually stabilize to the true ones. The excess is then
at most $B_0 L^{r-q}$ by monotonicity. Taking running minima
of rational upper enclosures proves upper semicomputability.
With the two decision tables the final groups are known for
any $L$, so $W$ is computable relative to these tables.

By L13778 each input through $Y$ maps to a fertile head
$v\le2Y$ of mass $\pi(v)\ge a/(2Y)$ for a fixed $a>0$.
It lies on that input's path within $O(\log(2Y))$ steps.
Indeed take the odd part and one odd return if needed to
obtain a unit, then minimize at the original tilt. Use
$P_c(v)$ as the query head, reached within the same order
of time, with $\mu(P_c(v))\ge\pi(v)$ and $P_c(v)\le2Y$.
Let $m$ be the least mass of these query heads.

For $L\ge2Y$ a retained unmarked group of a query that
eventually repeats costs at least $m^q$ in surplus. Two
separate escaping groups of queries that will meet cost
at least
$$
 s^q+t'^q-(s+t')^q\ge(2-2^q)m^q=:\Delta_Y                      \tag{6}
$$
in surplus, where $s,t'\ge m$ are their masses. Combine
these groups first and use monotonicity of the difference
in each variable. Thus $U-W<\Delta_Y$ suffices for the
retained unmarked answers to be correct. Follow marked
inputs to identify their cycles and compare those directly.
A mixed pair cannot meet.

Take $c_q=(2-2^q)(a/2)^q/2$. Given the promised $w$, search
over $L\ge2Y,n$ and precision until $U(L,n)-w<\Delta_Y$ is
certified. This halts by stabilization and (3). Only the
precision guarantee uses $a$ since the actual query masses
are computable.

## From score error to witness times

Fix $\alpha<s<q$ and take $r<s$ in (2). The octave
argument gives $\sum_C d_C^s\le\sum_z\mu(z)^s<\infty$,
here including all components. Truncate each model path to
path dates $0\le i\le H=\lfloor t/2\rfloor$. Write $K_z$
for the array depositing $G(t-i)$ at $T^i z$ on these dates,
adding coincidences. Dropping later dates gives a lower bound
by monotonicity. If the retained path is injective then
$$
 V_b(dK_z)=d^q+O(b^{s-q}d^s),\qquad 0\le d\le1 .
$$
Indeed $5/2<1/g<5$ makes both omitted Gaussian tails
exponentially small. The pure power mesh error is $O(d^q/R)$.
Use $0\le u^q-f_b(u)\le b^{s-q}u^s$ and the bounded normalized
mesh sum for $\phi^s$.

Different components have disjoint supports. Within each escaping
component of mass $d$, concavity with weights $\mu(z)/d$ on
the arrays $dK_z$ bounds the contribution below by
$d^q-O(b^{s-q}d^s)$. Jensen's inequality applies at each site,
then sum nonnegative terms. Ignoring all other components and
using (4) gives $W_b-W\ge-O(b^{s-q})$ since $s>3/4$.

Suppose two heads $x,y$ of masses $l,m'>0$ in the same escaping
component have no meeting through date $t$ on both paths.
Their truncated supports are disjoint. Every other truncated
path misses at least one of them. Indeed if
$T^i x=T^k z$ and $T^j y=T^n z$ with all indices at most $H$
and $k\le n$, then $T^{i+n-k}x=T^j y$ with $i+n-k\le2H$.
Exchange the heads for the other order.

Keep $lK_x+m'K_y$ fixed. If $e=d-l-m'>0$ use concavity
only on the remainder, taking the arrays
$$
                     lK_x+m'K_y+eK_z
$$
with weights $\mu(z)/e$ over the remaining heads. In each
array one query of mass $u\in\{l,m'\}$ is disjoint from the
rest. Apply the single-path estimate to it and concavity to
the rest of mass $d-u$. Since both parts have mass at least
$\min(l,m')$, (6) gives the lower bound
$$
 u^q+(d-u)^q-O(b^{s-q}d^s)
 \ge d^q+(2-2^q)\min(l,m')^q-O(b^{s-q}d^s).
$$
For $e=0$ use disjointness directly.

For an eventually repeating query head of mass $l$ without
a repeat through $t$, retain just that head in its component.
Its surplus is at least $l^q-O(b^{s-q}l^s)$. Thus even one
of these two kinds of missed witness among query heads for
inputs through $Y$ implies
$$
 W_b-W\ge (2-2^q)(a/(2Y))^q-O_s(b^{s-q}).                     \tag{7}
$$
The errors sum over components only once.

Assume condition 1. Take $A=q/\min(\delta,q-s)$ and
$b=\lceil M Y^A\rceil$ for a sufficiently large constant $M$.
The assumed upper bound and the error together are strictly
below the margin in (7). All periodic query heads therefore
repeat by $5b$ and all meeting escaping pairs meet by then.
Two periodic heads in the same component have each traversed
their common cycle by then. Adding the times to the query
heads proves condition 3 with the asserted exponents by
choosing $s$ sufficiently close to $\alpha$.

## From witness times to score error

Assume condition 3, increasing $A$ to at least one. Fix
$0<\delta<\min\{(1-q)/2,(q-\alpha)/(2A)\}$ and take
$\alpha<r<q-2A\delta$. After (4) use the pure power
$u^q$ for an upper bound in the model. For a head of mass
$d$ in $L\le z<2L$, $L$ dyadic, write
$J=\lceil B(2L)^A\rceil$. If it eventually repeats it visits
at most $J+1$ sites. Concavity and the bound for a single
head give pure score
$O(d^q\min(1,(J/R)^{1-q}))$.

In each escaping component fix the least positive-mass
head as representative. Each head in this octave meets its
representative at respective dates $i,j\le J$. Write
$w_k=\phi((t-k-N)/R)\mathbf1_{0\le k\le t}$ on integer $k$.
Replacing that head by the representative with the same mass
changes the pure score by at most
$$
 \frac{d^q}{R I_q}\left(
 \sum_{0\le k<i}w_k^q+\sum_{0\le k<j}w_k^q+
 \sum_{k\ge0}|w_{i+k}-w_{j+k}|^q\right).
$$
Pair the common tails and use $|u^q-v^q|\le |u-v|^q$
on nonnegative entries and subadditivity. This holds in
the presence of all other masses. For $J\le R$ the initial
pieces and unpaired boundary terms cost $O(J)$ inside
parentheses. Where both indices are in range the mean value
bound gives $O(R(J/R)^q)$ after summation, since
$\sup_{|v-u|\le1}|\phi'(v)|^q$ has mesh sum $O(R)$
by Gaussian decay. The total change is
$O(d^q\min(1,(J/R)^q))$, using separate head bounds for $J>R$.

After alignment the pure score on escaping components is
$W(1+O(1/R))$ by the mesh estimate and disjointness. All
replacements extend from finite lists by (3). Since $q>1-q$,
the sum of both error bounds is
$$
 \ll\sum_{L\ {\rm dyadic}} L^{r-q}
       \min\{1,(L^A/R)^{1-q}\}
 \le R^{-2\delta}\sum_{L\ {\rm dyadic}} L^{r-q+2A\delta}
 \ll b^{-\delta}.
$$
The error $O(b^{3/4-q})$ in (4) is smaller. The lower estimate
proved before (7) applies with $r<s<q-\delta$. This gives
condition 2 and completes the equivalence.
