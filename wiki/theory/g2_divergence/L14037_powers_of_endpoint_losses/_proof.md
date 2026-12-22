---
name: theory/g2_divergence/L14037_powers_of_endpoint_losses/_proof
desc: |
  Use the first tilted minimum and the minimum on
  each suffix before summing powers. Count short
  durations on each octave and append one odd step
  to obtain a uniform lower bound.
tags: []
sources: []
created: 2026-12-17T06:38:18Z
updated: 2026-12-17T06:38:18Z
---

# theory/g2_divergence/L14037_powers_of_endpoint_losses/_proof

***

We prove the [[theory/g2_divergence/L14037_powers_of_endpoint_losses/_index|loss moment formulas]].
All starts are included at each positive date.

## Statement

On positive integers use $T(2v)=v$ and $T(2v+1)=3v+2$.
Let $J_n(x)$ count odd departures at dates $0\le i<n$. Put
$$
 D_n(x)=\frac{x3^{J_n(x)}}{2^nT^nx},\qquad
 D_\infty(x)=\lim_n D_n(x),\qquad
 \Delta_n(y)=\sum_{T^nx=y}\frac{1-D_n(x)}x .
$$
Each odd departure at $v$ multiplies $D$ by $3v/(3v+1)$.
Halvings preserve it. Thus the limit exists and the loss is
nonnegative. Count every positive start, including those that
visited $y$ earlier.

Two starts belong to one component if their paths intersect,
allowing different dates. A component without a cycle is escaping,
since each path visits distinct positive integers. Write $p_C$
for the natural density of the entire basin of a cycle $C$,
$|C|$ for its least shortcut period and $c=\ln(4/3)/2$.

Use the coefficients of
[[theory/g2_divergence/L14040_marked_endpoint_maxima/_index|L14040]]
at $f(u)=1-u$. Explicitly, set $\sigma=1/128$ and
$$
 \mathcal D=\{z\ge1:2^{\sigma i}T^iz\ge z\text{ for all }i\ge0\}.
$$
An arrival $T^kx=z$ is strict if
$T^ix>2^{\sigma(k-i)}z$ for every $0\le i<k$. Give mass $1/x$
at $D_k(x)$ to each such arrival, including the empty path at
$k=0$. Write $\mu_{z,k}$ for this measure and $\mu_z$ for its
weak limit. For an escaping component $E$ put
$$
 b_E=\sum_{z\in E\cap\mathcal D}
       \int_{[0,1]}(1-uD_\infty(z))\,d\mu_z(u).
$$

For every fixed $1/2<p<1$,
$$
 \lim_{n\to\infty}\frac1n\sum_{y\ge1}\Delta_n(y)^p
             =\sum_{E\ {\rm escaping}} b_E^p<\infty.          \tag{1}
$$
For $0<p\le1/2$ the unrestricted sum diverges at every $n\ge1$.
For the square, counting each additional cycle once,
$$
 \lim_{n\to\infty}\frac1{n^2}\sum_{y>2}\Delta_n(y)^2
             =\sum_{C\ne\{1,2\}}\frac{(cp_C)^2}{|C|}<\infty. \tag{2}
$$
Empty sums are zero. The first limit vanishes exactly when every
orbit is eventually periodic. The second vanishes exactly when
there is no additional cycle.

## Proof

### Inputs at one tilt

[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Section 1, (4)]]
with both costs one gives $\|\mu_{z,k}\|\ll1/z$ uniformly in
$z,k$. Indeed the row there has weight $z/x$, the factor $r$
equals one and $\kappa_z$ is bounded. This estimate covers even
and periodic terminals before any sparsity assumption on targets.
[[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021, Section 2, (1)]]
gives the weak limit. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]]
and [[theory/g2_divergence/L14040_marked_endpoint_maxima/_proof|L14040, Section 1]],
every component $U$ has positive natural density $p_U$ and
$\sum_{z\in U\cap\mathcal D}\|\mu_z\|=cp_U$. Thus $b_E>0$,
since every path has an odd departure and $D_\infty(z)<1$.

We use three endpoint estimates from
[[theory/g2_divergence/L14040_marked_endpoint_maxima/_proof|L14040, Section 2, the bound before (4), (4) and the limit following (5)]].
Its unrestricted $W_n$ equals $\Delta_n$ for our continuous
$f$ with $0\le f\le1=f(0)$. At nonperiodic $y$ the loss is
uniformly bounded. On any fixed ray $v_j=T^jv_0$ in $E$,
$$
 \Delta_n(v_j)\longrightarrow b_E
            \qquad(j\to\infty,\ n-j\to\infty).
$$
At each fixed $y\in C$, $\Delta_n(y)/n\to cp_C/|C|$.

### Two bounds from the same suffixes

For fixed $n,y$ count pairs of sites and remaining durations,
$$
 \mathcal A_n(y)=\{(z,s):0\le s\le n,\ T^sz=y,
           \ 2^{\sigma i}T^iz\ge z\ (0\le i\le s)\}.
$$
Put $A_n(y)=\sum_{(z,s)\in\mathcal A_n(y)}1/z$.
The sum is finite since each site has at most two parents.
For $T^nx=y$ put $v_i=T^ix$. Cut at the first minimum of
$2^{\sigma i}v_i$ over $0\le i\le n$. The prefix is a strict
arrival at some $z$ of duration $n-s$, and the suffix gives
$(z,s)\in\mathcal A_n(y)$. The strict row bound yields
$\sum_{T^nx=y}1/x\ll A_n(y)$.

On each individual path, for every $i<n$ take $j=j(i)$ minimizing
$2^{\sigma k}v_k$ on $i\le k\le n$. Then
$$
 (v_j,n-j)\in\mathcal A_n(y),\qquad
 \frac1{v_i}\le\frac{2^{-\sigma(j-i)}}{v_j}.
$$
For each $j$ the geometric weights sum to at most
$(1-2^{-\sigma})^{-1}$. Different dates $j$ give different
pairs even on repeated laps. Hence $\sum_{i<n}1/v_i\ll A_n(y)$.
The product loss is at most one and at most the sum of its
individual factor losses, each bounded by $1/(3v_i)$.
Thus $1-D_n(x)\ll\min(1,A_n(y))$ on every path to $y$.
Multiplying by the total reciprocal mass at the endpoint gives
$$
             \Delta_n(y)\ll A_n(y)\min(1,A_n(y)).             \tag{A}
$$

### Tail outside a finite list of paths

For $h\ge1$ restrict to $2^{h-1}<z\le2^h$. Write $B_{n,h}$
and $F_{n,h}$ for the contributions to $A_n$ with $s\ge h$
and $s<h$, respectively. Put $z=1$ in $B_{n,0}$.
For $t=\min(s,h)$, let $i_1<\cdots<i_J$ be the odd departure
dates before $t$, where $J=J_t(z)$. Iterating the map gives
$$
 2^{-\sigma t}z\le T^t z
 =3^J2^{-t}\left(z+\sum_{l=1}^J 2^{i_l}/3^l\right)
 \le 3\cdot3^J2^{-t}z .
$$
Indeed the sum is below $2^t$ and $z>2^{t-1}$. Thus
$J\ge\alpha t-1$ for $\alpha=(1-\sigma)/\log_2 3>1/2$.
Weight each binary word with $J$ ones by $u^J$, where
$u=\alpha/(1-\alpha)>1$. Their total weight is $(1+u)^t$,
so the number of admissible words is at most
$u^{1-\alpha t}(1+u)^t=u2^{bt}$, where
$b=-\alpha\log_2\alpha-(1-\alpha)\log_2(1-\alpha)<1$.
Put $\delta=1-b$.

Length-$t$ parity words correspond bijectively to residues
modulo $2^t$. Indeed adding $2^i$ preserves the first $i$
parities and changes the state at date $i$ by the odd integer
$3^{J_i}$, giving both extensions at each step. For $s\ge h$
the first $h$ parities therefore determine $z$ in $[1,2^h]$.
Each such site contributes at most $n+1$ times. With norms over
positive endpoints we obtain, also for $h=0$,
$$
              \|B_{n,h}\|_1\ll(n+1)2^{-\delta h}.             \tag{B}
$$

For $s<h$ each word of length $s$ determines at most one start
at a given endpoint by the affine formula. It occurs at most
$2^{h-s}$ times in $[1,2^h]$ over all endpoints. Hence
$$
 \|F_{n,h}\|_\infty\ll 2^{-h}\sum_{s<h}2^{bs}\ll2^{-\delta h},
 \qquad
 \|F_{n,h}\|_1\ll\sum_{s<h}2^{-\delta s}\ll1.
$$
For $r>1$ and integers $H\ge0$ the triangle inequality gives
$$
 \left\|\sum_{h>H}F_{n,h}\right\|_r
 \le\sum_{h>H}\|F_{n,h}\|_\infty^{1-1/r}\|F_{n,h}\|_1^{1/r}
 \ll_r 2^{-\delta(1-1/r)H}.                                  \tag{C}
$$

Write $A_n=B_n+F_n$ by summing over all octaves. For
$1/2<p\le1$, (A) gives $\Delta_n^p\ll B_n+F_n^{2p}$.
Where $B_n\ge F_n$, use $\min(A_n,A_n^2)^p\le A_n\le2B_n$.
Elsewhere use $A_n^{2p}\le(2F_n)^{2p}$. Thus (B) and (C)
give $\sum_y\Delta_n(y)^p\ll_p n$ for $n\ge1$. Set
$$
 S_{H,n}=\{T^s z:1\le z\le 2^H,\ 0\le s\le n\}.
$$
Outside this set every pair in $\mathcal A_n(y)$ has $z>2^H$.
Using only $h>H$ in (B) and taking $r=2p$ in (C) gives
$$
 \frac1n\sum_{y\notin S_{H,n}}\Delta_n(y)^p
       \ll_p 2^{-\delta H}+n^{-1}2^{-\delta(2p-1)H}.           \tag{D}
$$

### Taking the limits

Fix $H$. Use the full loss at sites in $S_{H,n}$, retaining
arrivals from arbitrarily large starts. Only components with
minimum at most $2^H$ occur. In each retained escaping component
take the ray from its minimum. Its first $n+1$ sites belong to
$S_{H,n}$. Every other retained path in that component meets
the ray at fixed dates on the two paths, so adds only $O_H(1)$
sites, including any beyond index $n$. The interior ray limit
and uniform nonperiodic bound give contribution $b_E^p+o_H(1)$
to (1) by averaging. For fixed $H$ and $\epsilon>0$, choose
one cutoff on $j$ and $n-j$ giving error below $\epsilon$
on the finite list of rays. Only $O_{H,\epsilon}(1)$ end terms
are discarded. The contribution
to (2) is $O_H(1/n)$.

In each retained cyclic component the union of the retained
paths is finite even as $n$ grows. Eventually it contains
the whole cycle. The off-cycle losses are bounded. At cycle
sites the fixed-site limit gives total contribution
$O_H(n^{p-1})$ to (1) for $p<1$, and limit $(cp_C)^2/|C|$
in (2) for each additional cycle. Removing $1,2$ excludes
the ordinary cycle.

The omitted part of (1) is bounded by (D). The omitted part
of (2) is at most $(n^{-1}\sum_{y\notin S_{H,n}}\Delta_n(y))^2$,
controlled by (D) at $p=1$. The full normalized sums are bounded
by the estimates above, so the increasing finite sums of limit
coefficients are bounded too. Let $n$ tend to infinity first,
then $H$ to infinity. This proves both formulas without uniform
bounds on meeting dates or periods. Positivity gives the stated
vanishing criteria.

Finally fix $n\ge1$. Every odd $x$ contributes at least
$1/(x(3x+1))$ by its first step. Each endpoint has at most
$2^n$ inputs. By concavity, padding with zeros if necessary,
for $0<p\le1/2$ we have
$$
 \sum_y\Delta_n(y)^p\ge
 2^{n(p-1)}\sum_{x\ {\rm odd}}(x(3x+1))^{-p}=\infty .
$$
This threshold concerns the unrestricted sums at finite dates.
The estimates leave open whether either normalized limit vanishes.

## The boundary of the loss moments

Keep the notation of the preceding proof.
For the lower bound also use
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]].
Let $a_n^*(k)$ be the decreasing rearrangement of
$\sqrt{\Delta_n(y)}$ on all positive endpoints, counting multiplicity.
It exists by summability of $\Delta_n$. Then
$L=\sum_E\sqrt{b_E}$ over escaping components is finite.

* If $p_n>1/2$ and $p_n\to1/2$, then
  $n^{-1}\sum_y\Delta_n(y)^{p_n}\to L$ if and only if
  $n(2p_n-1)\to\infty$.
* If $M_n$ are positive integers with $M_n/n\to\infty$, then
  $n^{-1}\sum_{k\le M_n}a_n^*(k)\to L$ if and only if
  $\log M_n=o(n)$.
* For each fixed $s>1$,
  $n^{-s}\sum_{y>2}\Delta_n(y)^s\to
  \sum_{C\ne\{1,2\}}(c p_C)^s |C|^{1-s}$.

These are limits for a given map. The statements allow $L=0$.

### Short durations

Regroup the short part by remaining duration. Write $R_{n,s}$
for the contribution to $F_n$ from pairs $(z,s)$ with $z>2^s$.
Thus $F_n=\sum_{s=0}^n R_{n,s}$. There are $O(2^{bs})$ possible words as in (B), giving
total reciprocal weight $O(2^{-\delta s})$ per input octave.
For $Y\le y<2Y$, we have $2^{-s}Y\le z<2^{s+1}Y$.
There are $O(1+s)$ input octaves in this range. Also a given
word and endpoint determine at most one input. Hence
$$
 \sum_{Y\le y<2Y}R_{n,s}(y)\ll (1+s)2^{-\delta s},\qquad
 R_{n,s}(y)\ll 2^{(1+b)s}/y .
$$
For $t>0$ count $y\le2^{-\delta s}/t$ directly. Above this,
$R_{n,s}>t$ allows only $O(1+s)$ endpoint octaves by the second
estimate. The first estimate bounds the total count by
$O((1+s)^2 2^{-\delta s}/t)$. Apply this with thresholds
$t(1-2^{-\delta/2})2^{-\delta s/2}$ and sum over $s$.
Thus $\#\{F_n>t\}\ll1/t$ uniformly in $n$ and $F_n^*(k)\ll1/k$.

Put $S=S_{H,n}$. The pointwise split following (C) gives
$\Delta_n^{r/2}\ll B_n+F_n^r$ uniformly for $1\le r\le2$.
Apply (B) outside $S$ and sum the rearrangement bound for $F_n$,
truncating at $M$ for $r=1$. For $1<r\le2$ this gives
$$
 n^{-1}\sum_{y\notin S}\Delta_n(y)^{r/2}
 \ll 2^{-\delta H}+\frac1{n(r-1)}.
$$
For $r=1$ it gives
$$
 n^{-1}\sup_{|I|\le M}\sum_{y\in I\setminus S}\sqrt{\Delta_n(y)}
 \ll 2^{-\delta H}+\frac{1+\ln M}{n}.
$$
Take any finite set of $a$ escaping components with minima
above $2^H$. The first $n+1$ sites of each minimum ray lie
outside $S$. Apply the last estimate to their union with
$M=a(n+1)$ and let $n$ tend to infinity. The ray limits bound
the sum of $\sqrt{b_E}$ over this set independently of $a$.
Taking the supremum over finite sets gives
$$
 \sum_{\min E>2^H}\sqrt{b_E}\ll 2^{-\delta H}.
$$
In particular $L$ is finite.

For fixed $H$, the normalized sums over $S$ for exponents
$p_n\to1/2$ and $1/2$ tend to $\sum_{\min E\le 2^H}\sqrt{b_E}$.
Use uniform convergence of
$v^{p_n}$ to $\sqrt v$ on bounded intervals on the escaping rays.
On each retained cycle the moving powers cost $O_H(n^{-1/4})$
after division by $n$ once $p_n\le3/4$. The largest $M_n$ terms
give at least the sum over $S$ once $M_n\ge2^H(n+1)$.
Under either sufficient growth condition, let $n$ tend to
infinity first and then $H$ in the corresponding estimate
outside $S$. This proves both sufficiency claims.

For $s>1$ each retained ray contributes $O_H(n^{1-s})$ and
each retained extra cycle contributes the stated limit by the
same sitewise estimates. Outside $S$ the normalized omitted
sum is bounded by the $s$th power of the normalized omitted
first moment. Apply (D) at $p=1$.

### Why the two conditions on large sites are sharp

For each odd $z$ prime to three write $G_z(k)=z\|\mu_{z,k}\|$.
Every strict odd arrival from an input at most $z2^{N/128}$
takes at most $N$ steps. The uniform reciprocal sum in L13814,
applied at $X=z2^{N/128}$, gives
$\sum_{k=0}^N G_z(k)\ge c_0 N-O(1)$ with absolute $c_0>0$.
By L14006 (4) the errors $G_z(k)-\kappa_z$ have uniformly
bounded absolute sum. Hence $\kappa_z\ge c_0$.
Choose an absolute integer $l$ with $lc_0/2$ larger than the
uniform error sum. Each interval of $l$ consecutive nonnegative
dates contains some $k$ with $G_z(k)\ge c_0/2$. Prepending $d$ halvings
to a strict path preserves strictness and costs a factor $2^{-d}$
in reciprocal weight. Using an interval ending at the required
date, or pure halvings at short dates, gives $G_z(k)\gg1$ for
every $k\ge0$ uniformly in $z$.

Take $z=6j+1$ and append its odd step to the arrivals at $n-1$.
The input mass is $\gg1/z$ and the loss is at least $1/(3z+1)$.
Thus for an absolute $d>0$,
$$
 \sqrt{\Delta_n(9j+2)}\ge d/j \qquad(j,n\ge1).
$$
At most $K=2^H(n+1)$ of these endpoints belong to $S$.
Outside $S$ the normalized moving power at $r=2p_n$ is at least
$d^r(K+1)^{1-r}/(n(r-1))$ by the integral test. If $n(r-1)$
stays bounded on a subsequence, this adds a positive amount
independent of fixed $H$ in the lower limit. If $\ln M_n\ge
\epsilon n$ on a subsequence, one can take all of $S$ and
$M_n-K$ other endpoints, gaining at least
$d n^{-1}\sum_{j=K+1}^{M_n}1/j$ beyond the normalized sum on $S$.
Its lower limit is at least $d\epsilon$. Letting $H$ grow rules
out convergence to $L$ in each case. The condition $M_n/n\to
\infty$ is used for coverage only.
