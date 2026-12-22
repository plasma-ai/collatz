---
name: theory/g2_divergence/L14040_marked_endpoint_maxima/_proof
desc: |
  Split at the first tilted minimum. A finite list of paths
  suffices at large nonperiodic sites. A binomial comparison
  with a summable error also controls repeated visits to
  a cycle whose period varies.
tags: []
sources: []
created: 2026-12-17T02:43:48Z
updated: 2026-12-17T02:43:48Z
---

# theory/g2_divergence/L14040_marked_endpoint_maxima/_proof

***

Use the notation of the [[theory/g2_divergence/L14040_marked_endpoint_maxima/_index|statement]].
First prove the formulas on all starts. Then restrict
to the interval of ratio three, where each strict
arrival mark selects one odd count.

## 1. Component weights

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]], the first minimum site of the tilted
orbit has a limiting law on $D$, and its probability of
belonging to a component is the component density. This
density is positive for every component. Write $\mu_{z,k}$
for the strict arrival measure in the statement. By
[[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021 Section 2]] these measures converge weakly
to atomless measures $\mu_z$. By [[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006 (4) and (6)]],
for each component $E$,
$$
                 \sum_{z\in E\cap D}\|\mu_z\|=cp_E .
$$
For escaping components this gives $b_E=cp_E$ at $f=1$.
At $f(u)=1-u$ we have $0<b_E<cp_E$ since every such
orbit has an odd departure and the sum of reciprocals
on distinct sites is bounded by [[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006 Section 3]].
Thus $0<D_\infty(z)<1$ there and there is no atom at zero.

For $n\ge3$ write
$$
 M_n=\max_{3\le y\le n}(y/n)W_n(y).
$$
We first prove
$$
               \liminf_n M_n=\max\{R,\liminf_n B_n\}.           \tag{1}
$$
Then use the same estimates at separated dates to show
$$
 \lim_n\max_{3\le y\le2n}\min(1,y/n)
        \min\{W_n(y),W_{n+a_n}(y)\}=\max\{R,b\}.               \tag{2}
$$
In fact $\liminf_n B_n\ge(2/3)b$. On a fixed escaping
ray the first crossing above $n$ occurs by date $n$
as the sites are distinct and avoid one and two.
The site just before the crossing exceeds $(2n-1)/3$.
Thus vanishing in either formula for either of the two
specified marks excludes escape and extra cycles. If all
starts reach one, both right sides are zero.

## 2. Uniform control at moving endpoints

Let $l_z$ be the last time through which the tilt starting at
$z$ has remained at least $z$ without interruption, infinite
on $D$. For $z\notin D$ it is less than $128\log_2 z$.
Use the marked strict row $\mu_{z,k}$ of [[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021 Section 2]].
It puts mass $1/x$ at $D_k(x)$ on arrivals $T^k x=z$
with $T^i x>2^{(k-i)/128}z$ at all $i<k$. Then
$$
 W_n(y)=\sum_z\sum_{\substack{0\le t\le\min(l_z,n)\\T^t z=y}}
                \int f(uD_t(z))\,d\mu_{z,n-t}(u).              \tag{3}
$$
Indeed cut at the first minimum through date $n$. Strictness
is required only before the cut. Products multiply on
concatenating paths.

The rows have mass $O(1/z)$, with
$\sum_{k\ge0}|\|\mu_{z,k}\|-\|\mu_z\||=O(1/z)$ by
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006 (4)]]. Formula (8) there for $A=\{y\}$ gives
$\sum_{z\ge Z}1/z\ll Z^{-\eta}$ over origins hitting $y$
by time $l_z$, uniformly in $y$ with some $\eta>0$.
It also gives $\sum_{z\in D}1/z<\infty$ directly from
the long prefix estimate. The part of (3) off $D$ is
$o(1)$ uniformly as $y\to\infty$ since $y\le z^{129}$
on this part and the factor $1+l_z$ is absorbed by the
power tail.

At nonperiodic $y$ each $z\in D$ contributes at most once.
Thus $W_n(y)$ is uniformly bounded there. For every
$\epsilon>0$ only finitely many $z$ need be retained, with
uniform error at most $\epsilon$ for large $y$. A fixed
retained $z$ either visits only finitely many nonperiodic
sites or eventually lies on a chosen ray. It follows that
away from finitely many chosen rays $W_n(y)\le\epsilon$
for all large nonperiodic $y$, uniformly in $n$. On each
fixed ray,
$$
              W_n(v_{E,j})\longrightarrow b_E
                    \quad(j\to\infty,\ n-j\to\infty).         \tag{4}
$$
For fixed $z\in E\cap D$ the unique visit to $v_{E,j}$
is at time $t=j+a_z$ for all sufficiently large $j$,
where $a_z$ is a fixed signed integer. Then $n-t$ tends
to infinity. Use weak convergence from [[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021 (1)]],
uniform continuity of $f$ and $D_t(z)\to D_\infty(z)$.
Summable domination proves (4).

At $y$ on a cycle $\mathcal C$ of length $l$, any $z\in D$
from this component has at most $n/l+1$ visits. Summing the
absolute mass error only once per date and using $f\le1$ gives
$$
 W_n(y)\le cp_{\mathcal C}\,n/l+o(1)\qquad(y\to\infty),         \tag{5}
$$
uniformly in $n$. Indeed both $cp_{\mathcal C}$ and the
sum of $1/z$ over the component in $D$ tend to zero as
the cycle varies past any finite list. At each fixed
cycle site $W_n(y)/n\to cp_{\mathcal C}/l$. For each fixed
$z$ almost all its visits in the sum have both $t$ and
$n-t$ tending to infinity. Here $D_t(z)\to0$ by laps
and $f(0)=1$. Dominate after division by $n$ by $O(1/z)$
on $D$. Off $D$ the total is bounded for this $y$.
Consequently the maximum restricted to cycle sites
converges to $R$, also if $R=\infty$.

## 3. Comparison of dates

Let $M_n^*$ be the same maximum restricted to nonperiodic
sites. Fix $\epsilon>0$. Keep the finite list of rays needed
in Section 2 and enlarge it to include every $E$ with $b_E>\epsilon$.
For this list take $J,K$ large enough for error $\epsilon$
in (4) whenever $j\ge J,\ n-j\ge K$. The first $J$ sites on
each retained ray have bounded height. Thus
$$
           M_n^*\ge (n-K)B_{n-K}/n-O(\epsilon)-o(1).           \tag{6}
$$
To bound from above, remove dates $n$ with a visit at
$K$ or fewer steps before date $n$ or up to a fixed
number of steps afterwards to a site $\le n$ on a retained
ray. The forward allowance accounts for all the finitely
many offsets $a_z$ of either sign from the truncation.
The removed set has density zero. Indeed among the first $N$
dates each fixed ray has $o(N)$ total sites through $N$,
by [[theory/g2_divergence/L14006_first_entry_clocks/_proof|the elementary octave count in L14006 Section 3]].
Any site can remove only a bounded number of dates.
At all remaining dates a large nonperiodic endpoint of
mass above $\epsilon$ must be on a retained ray at
$j\le n-K$. Formula (4), the uniform bound on small
nonperiodic endpoints and the arbitrary truncation error
give
$$
                    M_n^*\le B_n+O(\epsilon)+o(1).             \tag{7}
$$
For any subsequence attaining the liminf of $B_n$, move
each date backwards to the greatest remaining $m\le n$.
Density one gives $m/n\to1$ and nesting gives
$m B_m\le n B_n$. This avoids assuming continuity of the
maximum at a new visit. Combine (6)–(7), then send
$\epsilon$ to zero. Adding the cycle maximum proves (1).

## 4. Two dates or one input cutoff

For the cycle upper in (2) use only $W_n$ and
$\min(1,y/n)\le y/n$ in (5). At each fixed cycle site
use $W_t(y)/t\to cp_{\mathcal C}/|\mathcal C|$ at both
dates $t\ge n$. At a fixed nonperiodic site the weight
kills the bounded sum. Consider growing nonperiodic
sites where $W_n$ is bounded below away from zero.
By the finite truncation of (3) there is a subsequence
on one fixed ray at indices $j\to\infty$ with $j\le n+K$
for fixed $K$. Thus $n+a_n-j\to\infty$ and (4) bounds
the minimum from above by $b_E+o(1)$. This proves the
upper bound also when the maximizing sites vary with $n$.

For any fixed escaping ray take the first site at least
$n$. Its height is at most $2n$, its date tends to
infinity, and its date is $o(n)$ by the elementary octave
count since all previous sites are below $n$. Both rows
there converge to $b_E$ by (4). Taking the supremum over
fixed rays proves (2).

Now use only $W_n(y;(h_n,\infty))$. For fixed retained
$z$, any contribution has $h_n<x\le 2^{n-t}z$. This
forces $n-t\to\infty$ and hence $n-j\to\infty$ at the
growing nonperiodic sites above. Equation (4) gives
the same upper. In the lower bound at the first crossing
no fixed head loses mass eventually, since each strict
arrival has $x\ge2^{(n-t)/128}z$ and $t=o(n)$. On a
fixed cycle only $O(1+\ln h_n)=o(n)$ suffix dates per
fixed head can lose a term. The full row supplies the
cycle upper including varying cycles. This proves the
input cutoff assertion.

## 5. Strict arrivals with a fixed count

Use $X_n=\exp(cn+s\sqrt n)$ and $A_n(y)=W_n(y;(X_n/3,X_n])$.

Let $\nu_{z,k,j}$ put mass $1/x$ at $u=D_k(x)$ on strict
arrivals at $z$ of duration $k$ with $j$ odd departures.
Its row sum in $j$ is $\mu_{z,k}$. For any interval $I$
in $[0,1]$, uniformly in the terminal, interval and indices,
$$
 \nu_{z,k,j}(I)=K(k,j)\mu_z(I)+O(1/(z(1+k))),\quad
 K(k,j)=2^{-k}\binom{k}{j}.                                    \tag{8}
$$
For $k\ge1$ the error actually has the additional factor
$(1+|j-k/2|/\sqrt k)^{-2}$. This summable weight is useful
for a cycle whose period can vary with the target.

To prove (8), use [[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021 Section 2]] at the two ends of
the interval. In [[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006 Section 1]] let $E_i(h;I)$ be
the strict row at odd count $i$ minus convolution of
the row at count $i-1$ with the fair geometric gap law,
on odd starts with weight $z/x$ and mark in $I$. This
includes the formal empty word at $i=0$, even for even
$z$. The comparison in L14021 before summing in duration
gives $\sum_h|E_i(h;I)|\ll(1+i)^{-9}$. In particular
$
       \sum_{i,h}(1+h)^4|E_i(h;I)|\ll1,\qquad i\le h
                     \quad\text{on its support}.               \tag{9}
$
For $h>10i$ use the bounded strict inverse product. With
independent gaps of law $2^{-g}$ the mass at duration
$\ge H$ is $O(6^i(3/4)^H)$, including the comparison
convolution, by the moment at $4/3$. This proves (9)
also with the finitely many small rows.

Initial halvings leave the mark unchanged. Summing all
independent continuations and initial halvings at fixed
duration and count gives the exact formula
$
 z\nu_{z,k,j}(I)=\sum_{i,h\le k}E_i(h;I) K(k-h,j-i).
$
Indeed the remaining letters are a sequence of initial
zeros and subsequent blocks consisting of a one and
the zeros following it. Their weights multiply to
$2^{-(k-h)}$. Summing over $j$ and letting $k\to\infty$
identifies $\sum E_i(h;I)=z\mu_z(I)$, using atomlessness
in L14021. The first difference in $j$ of $K(k,j)$
is $O(k^{-1}(1+|j-k/2|/\sqrt k)^{-2})$ by binomial
ratios and the Gaussian bound. Removing one fair letter
costs at most this order as well. For $h\le k/2$
telescope $O(h)$ such differences, moving the weight
to the original argument at a cost $O((1+h)^2)$. For
$h>k/2$ use the $O(k^{-4})$ tail from (9), since only
$0\le j\le k$ matters. This proves the strengthened (8).
The same expansion with $I=[0,1]$ gives
$
 z\|\nu_{z,k,j}\|\ll (1+k)^{-1/2}
       \left(1+\frac{|j-k/2|}{\sqrt{1+k}}\right)^{-4}.         \tag{10}
$
Use the Gaussian point bound at $k-h$ when $h\le k/2$,
moving the polynomial weight onto a factor $O((1+h)^4)$,
and (9) otherwise.

## 6. One integer for each value of the mark

For each $z$ and suffix length $t\le\min(n,l_z)$ put
$k=n-t$ and restrict the term of the full decomposition
to the input window. Call it $a_n(z,t)$. At mark $u$
the condition on $j$ becomes
$$
 -L<\ln(zu)-ct-s\sqrt n-L(j-k/2)\le0 .                        \tag{11}
$$
It selects one integer $j$, even if that integer falls
outside the binomial row. On all strict paths $-\ln u$
is bounded by an absolute constant, by summing the
reciprocals of the sites before arrival using strictness.
Thus there are a bounded number of possible $j$ and
their mark intervals partition the common support.

Uniformly for $0\le t\le n$ in the indicated range,
$$
         a_n(z,t)\ll\frac{(1+\ln z)^4}{z\sqrt n}
                           (1+t/\sqrt n)^{-4}.                 \tag{12}
$$
For $k\ge n/2$ this follows from (10) and (11), since
$ct\le L|j-k/2|+\ln z+L$. For smaller $k$ any strict
arrival has $x\le2^k z$. If $\ln z\ge cn/4$ the
right side dominates $1/z$ up to a fixed constant.
Otherwise the window requires $k\gg n$ for large $n$.
This proves (12).

For fixed $z$ and $t=O(\sqrt n)$, uniformly over allowed $t$,
$$
 \sqrt n\,a_n(z,t)=
 \sqrt{2/\pi}\exp\left(-\frac{2(s+ct/\sqrt n)^2}{L^2}\right)
        \int f(uD_t(z))\,d\mu_z(u)+o_z(1).                     \tag{13}
$$
For each interval in (11) the Gaussian estimate for $K$
has that leading coefficient. Use (8) first for piecewise
constant marks on a fixed mesh, then uniform continuity of
$f$, with (10) bounding the approximation error. The
partition of marks removes the phase of the lattice.
There is no assertion about the joint law on a shorter
arbitrary interval.

## 7. Uniformity of the maximum

Off $D$, use $t<128\log_2 z$ and [[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006 (8)]] for
the singleton target as in Section 2. The sum after multiplying
by $\sqrt n$ is bounded uniformly in $y,n$ and tends to
zero at growing $y$, since (12) costs only a fixed power of
$1+\ln z$ and $y\le z^{129}$. Thus this part contributes
$o(1)$ to the weighted maximum, including at bounded sites.

For nonperiodic $y$, each $z\in D$ contributes at most once.
Its scaled cost is summable by (12) and the power tail for
$D$ in [[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006 Section 2]]. Keep a finite set of $z$ before
maximization. Only the escaping rays can give growing $y$.
On one such ray every retained $z$ in its component has
$t=j+a_z$ at the $j$th site for large $j$. Pass to a subsequence on which $t/\sqrt n$ has a limit.
If this limit is infinite, the scaled cost vanishes by (12).
Otherwise use
(13), $D_t(z)\to D_\infty(z)$ and $s\ge0$ to get the claimed
upper. Conversely at the first site at least $\lfloor\sqrt n\rfloor$
the preceding site is at most $\lfloor\sqrt n\rfloor-1$.
The new site is at most $(3\lfloor\sqrt n\rfloor-2)/2$,
its weight is $(1+o(1))\sqrt n$, and
$j=o(\sqrt n)$ by the elementary octave argument of L14006 Section 3.
Equation (13) now yields the escape coefficient after
exhaustion of the retained list.

For moving cycles of length $l$ a head contributes on
a progression of step $l$. In the upper bound replace
$f$ by one. Uniformly for $\ln z\le cn/4$,
$
 a_n(z,t)\le
 \frac{\sqrt{2/\pi}}{\sqrt n}
 e^{-2(s+ct/\sqrt n)^2/L^2}\|\mu_z\|+
 O\left(\frac{(1+\ln z)^4}{nz}(1+t/\sqrt n)^{-2}\right).       \tag{14}
$
Indeed a contributing row has $k\gg n$ by the window
and $x\le2^kz$. Sum the strengthened (8) on the bounded
number of intervals in (11). The partition also applies
to the limiting measure. Replace $K(k,j)$ by its Gaussian
with error $O(k^{-1}(1+|j-k/2|/\sqrt k)^{-2})$. This follows
from Stirling through $|j-k/2|\le\sqrt k\ln k$, and outside
by both tail estimates, also when $j$ is outside the row.
Changing $j-k/2$ by $O(1+\ln z)$ to $-(ct+s\sqrt n)/L$
costs the derivative bound $O(n^{-1})$ times the change,
with the same polynomial decay at the point of evaluation.
Moving that weight to $t/\sqrt n$ loses at most
$O((1+\ln z)^2)$. Finally changing the Gaussian variance
from $k$ to $n$ costs
$O(t n^{-3/2}(1+t/\sqrt n)^{-3})$ by differentiation.
This gives (14).

Sum the error in (14) over all $t$ and multiply by at most
$\sqrt n$. The cost per head is $O((1+\ln z)^4/z)$, summable
over $D$, hence negligible on components varying past any
finite list. The heads with $\ln z>cn/4$ cost $o(1)$ even
after multiplication by $n^{3/2}$ by the power tail.
The main term in (14) is nonincreasing in $t$. Its full
sum over the progression costs at most its initial value
plus $1/l$ times its integral. The integral of the
Gaussian factor, including $\sqrt{2/\pi}/\sqrt n$, equals
$(L/c)\overline\Phi(2s/L)$. Summing the initial term over
heads costs $O(p_{\mathcal C})$ after scaling. This tends
to zero for moving cycles. The integral term uses
$\min(y,\sqrt n)\le y$ and $\sum_{z\in D\cap E_{\mathcal C}}
\|\mu_z\|=cp_{\mathcal C}$, as required.

For any fixed cycle we instead use (13) on each fixed
head. Here $D_t(z)\to0$ as $t\to\infty$, so the leading
integrand uses $f(0)=1$. The Riemann sum at step
$l/\sqrt n$ gives exactly the stated integral divided
by $l$. For domination sum (12) over the progression
and then over heads. At fixed $y$ on this cycle the
limit after weighting is
$(L/c)\overline\Phi(2s/L)cp_{\mathcal C} y/l$.
This proves the fixed cycle limits, which suffice also
when $R$ is infinite. Taking the largest member of each
cycle and combining with the nonperiodic maximum proves
the interval formula. Both of its coefficients are
strictly positive at each fixed $s\ge0$.
