---
name: theory/models_computation/tao_power_rate/L14325_first_entries_and_losses_on_capped_graphs/_proof
desc: |
  A ternary density determines the mean loss at a small cap
  input. Comparing time with height and removing initial
  charges gives the entry vector. For even insertions, a
  conditional separation of ternary lifts bounds time near
  a common clipping threshold.
tags: []
sources: []
created: 2026-12-23T00:49:20Z
updated: 2026-12-23T00:52:15Z
---

# theory/models_computation/tao_power_rate/L14325_first_entries_and_losses_on_capped_graphs/_proof

***

Use the notation of the [[theory/models_computation/tao_power_rate/L14325_first_entries_and_losses_on_capped_graphs/_index|statement]].
For (1) we use the tail law of L13779, the periodic estimates
of L13901 and the progression law of L13897. For (2) we use
only the pair estimate of L13744(b1).

At any cutoff, start the nonroot values at their caps.
Iteration decreases to a solution by monotonicity and
continuity. It dominates every solution. For first entries,
delete the edges out of $S$. Each site reaching a root has a
unique path to its first root. No cycle can feed such a path.
Thus the entries are calculated in a forest by adding child
values and taking the minimum with the cap, omitting the
minimum at each root. A child here is a predecessor under $T$.

Two facts will be used repeatedly. On any set of disjoint
subtrees a sum of absolute errors at the leaves bounds the sum
at their roots. This also holds for positive parts in either
direction. Also, a word of $j$ shortcut parities specifies one
class modulo $2^j$. Adding $2^j$ to the start preserves those
parities and shifts the endpoint by $3^r$ for $r$ odd steps,
flipping the next bit. Induction proves the assertion.

## 1. Linear estimates for first entries

On $\mathbb Z_3$ with Haar probability $m$ put
$$
 L_0 f(v)=f(2v)/2,\qquad
 L_1 f(v)=\tfrac32[v\equiv2\bmod3] f((2v-1)/3),\qquad
 L=L_0+L_1,\qquad Ff=\min(1,Lf),
$$
omitting the odd term unless integral. Each branch integrates
to half the input integral. Both $L$ and $F$ preserve order and
contract $L^1$ distances, also for one-sided excesses.

For independent gaps of law $\Pr(g_i=j)=2^{-j}$, $j\ge1$, put
$H_i=\sum_{h\le i}g_h$. By L13779(a) the law of
$\sum_{i\ge1}3^{i-1}2^{-H_i}$ has density $R$. Write
$$
 X_j(v)=3\cdot2^{-j}[2^j v\equiv1\bmod3]R((2^j v-1)/3).
$$
Conditioning on the first gap gives $R=\sum_{j\ge1}X_j$.
Since $X_1=L_1R$ and $X_{j+1}(v)=X_j(2v)/2$, we have $LR=R$.
Let $C=\int\sum_{j\ne h}X_jX_h\,dm$ over ordered pairs,
$\gamma=\ln3-\tfrac43\ln2$ and $\mu=3\gamma/4$.
L13779(a) gives $0<C<\infty$ and $A_0=C/(2\gamma)$.
The pairs with both indices at least two contribute $C/4$,
so
$$
 \int(L_0R)(L_1R)\,dm=3C/8=\mu A_0,\qquad
 m\{R>u\}\ll u^{-2}.                                           \tag{3}
$$

Put $K_j=L^j1$. It has period $3^j$ and mean one.
L13901 (4) makes the $K_j$ Cauchy in $L^1$ with tail
$O_D((1+j)^{-D})$ for every $D>0$. The limit is $R$. Indeed
$K_j$ is the density after $j$ independent fair choices of
$v/2,(3v+1)/2$ starting at Haar measure. In reverse order the
positions of the ones are the gap totals $H_i\le j$. The
translation is the sum above through those indices, and the
initial value is multiplied by $3^r2^{-j}$ with $r$ the number
of ones. For every fixed number of trits this agrees with the
infinite sum with probability tending to one.

We need linear mixing uniformly over the starting density.
For an absolute $\eta>0$, any $g\ge0$ depending on at most
the first $e\le\eta l$ trits satisfies
$$
 \left\|L^l g-R\int g\,dm\right\|_1
                  \ll l^{-2}\int g\,dm.                        \tag{4}
$$
Take a uniform positive start through $D=2^l3^{l+e}$.
Its parities through $l$ and its residue modulo $3^{l+e}$
are independent and uniform. This remains true with the
residue restricted to any prescribed class modulo $3^e$.
Consequently the endpoint modulo $3^{l+e}$ has exactly the
law obtained from the fair maps with the corresponding
initial density. L13897 (1), with step one, exponent two,
time $l\ge(\log_2 D)/5$ and modulus $3^e$, changes this law
by $O(l^{-2})$ in summed absolute distance when the class
is imposed. Choose $\eta$ small enough for the modulus
restriction. Both output densities depend on at most $l+e$
trits. Mix the classes and use the estimate for $K_l-R$.
This proves (4).

For positive integers write
$$
 g(v)=K_{\lceil\log_3 v\rceil}(v),\quad U(v)=g(v)/v,\quad
 P u(v)=\sum_{Tx=v}u(x),\quad \delta=PU-U .
$$
By L13901 (4) to (6), $\sum_v|\delta(v)|<\infty$.
Indeed $U$ is the pointwise sum of the cut differences
$B_i$ there, and $PU-U$ is the sum of the absolutely
summable sources $\sigma_i$. On $Y<v\le2Y$ we have
$$
 \sum_v\frac{|g(v)-K_r(v)|}{v}\ll_D r^{-D}
        \quad(1\le r\le\log_3Y),\qquad
 \sum_v\frac{(g(v)-u)_+}{v}
        \ll_D u^{-1}+(1+\ln Y)^{-D}\quad(u\ge1).             \tag{5}
$$
The first bound sums the cut differences past $r$.
For the second, the possible periods $3^{\lceil\log_3 v\rceil}$
are at most $6Y$ and there are at most two. For each period
bound the positive part on the whole octave by complete
periods, then compare its mean to that for $R$ using (3)
and the $L^1$ tail for $K_j$. This also bounds the mass
of $U$ on an octave uniformly and gives $o(1)$ mass on any
$o(Y)$ of its sites as $Y\to\infty$. Summing (5) gives
$$
 \sum_{v\le Z}\frac{(g(v)-u)_+}{v}
                 \ll (1+\ln Z)/u+o(1)                         \tag{6}
$$
as $u\to\infty$, uniformly in $Z\ge1$. The excess over
the first bound per octave tends to zero on each fixed
octave and has a summable majorant for $D>1$.

## 2. Identifying the clipping constant

In Sections 2 and 3 use $h$ for a scalar function.
Let $M$ be the maximum of products of independent fair factors
$1/2,3/2$, including the empty product. Put
$$
 H_0(t)=\Pr(M\le1/t),\qquad h(t)=\int_0^t H_0(u)\,du,\qquad
 \alpha=\frac{\mathbb E(2-M)_+}{4\mu}.
$$
Set $H_0(0)=1$. The maximum is finite almost surely by the
negative log drift. The product is a nonnegative martingale,
so $1-H_0(t)\le t$ and $\alpha>0$. The function $h$ is
constant from one onwards. Conditioning on the first step
and integrating gives
$$
 h(t)=h(t/2)+\tfrac13 h(3t/2)\quad(0\le t\le1).
$$

We show $1-H_0(t)\sim\alpha t$ at zero. Write
$B(x)=e^x\Pr(M>e^x)$ and let $J$ have the step law defining
$p$. Conditioning on the first fair factor gives
$$
 B(x)-\mathbb E B(x-J)
   =\tfrac12[-\ln2\le x<0]e^x\Pr(M\le2e^x)=D(x).
$$
We have $0\le B\le1$, $B(x)=e^x$ for $x<0$ and
$\int D=\mathbb E(2-M)_+/4$. Convolve with a continuous
probability kernel supported on $[-\epsilon,\epsilon]$.
The smoothed $B$ is bounded and uniformly continuous. Along
any sequence of translates tending to positive infinity a
subsequence converges locally uniformly to some $G$ satisfying
$G(x)=\mathbb E G(x-J)$. After $j$ steps the displacement
is $-j\ln2+Z\ln3$ for $Z$ binomial with parameters $j,3/4$.
The distance in summed absolute mass to its unit count shift
is twice the largest binomial mass, tending to zero. Hence
$\ln3$ is a period of $G$. The equation gives period $\ln2$
as well, so $G$ is constant. Integrate the smoothed equation
up to the translating point $x$. Its left side is the
expected oriented integral of the smoothed $B$ from $x-J$
to $x$, tending to $\mu G(0)$. Thus $G=\alpha$. Monotonicity
of $e^{-x}B(x)$ bounds $B(x)$ below and above by the smoothed
values at $x+\epsilon,x-\epsilon$ times $e^{-2\epsilon}$
and $e^{2\epsilon}$ respectively. Let $\epsilon$ decrease to
zero. This proves the claimed asymptotic.

To identify $\alpha\mu A_0$ with $\beta_0$, give the walk
of steps $J$ the invariant measure $e^x dx$. Indeed
$\mathbb E e^{-J}=1$, and the reversed steps are the negatives
of the fair log increments. Use this measure at time zero and
independent forward and backward walks with these laws. The
resulting measure on two-sided paths is shift invariant.
Both walks drift to positive infinity. On paths visiting
$(-\infty,0]$, the first entrance edge and last exit edge have
equal intensities. Partition by their finite time difference
and shift each event to put the other edge at date zero.
The first intensity, using the past from the positive endpoint,
and the second, using the future from the positive endpoint,
are respectively
$$
 \tfrac14\int_0^{\ln2} e^x\Pr(M\le e^x)\,dx
   =\tfrac14\mathbb E(2-M)_+,\qquad
 \tfrac12\int_0^{\ln(3/2)} e^s p(s)\,ds .
$$
Equality at a barrier has zero integrated mass. Multiplying
by $A_0$ gives the desired identity.

Put $\Delta(a,b)=h(a)+h(b)-h(a+b)$. The expansion
$h(t)=t-\alpha t^2/2+o(t^2)$ and concavity give
$$
 0\le\Delta(a,b)\le2ab,\qquad
 \lambda^{-2}\Delta(\lambda a,\lambda b)\longrightarrow\alpha ab
       \quad(a,b\ge0).
$$
For $a\le b$ the upper bound follows by integrating
$H_0(t)-H_0(t+b)\le t+b$ through $a$. For $0\le u\le1$,
the two branch changes of variable and constancy past one give
$$
 \int h(u)\,dm-\int h(Fu)\,dm
                      =\int\Delta(L_0u,L_1u)\,dm.             \tag{7}
$$

## 3. The capped iteration at a fixed time

Write $w_\lambda=\min(1,\lambda R)$. Fix $D,t>0$.
As $N\to\infty$ take integer times $j$ with $j/N\to t$.
We claim the two $L^1$ limits
$$
 NF^j w_{D/N}\longrightarrow\frac{R}{D^{-1}+\beta_0 t},
 \qquad NF^j1\longrightarrow\frac{R}{\beta_0 t}.              \tag{8}
$$

First take $u_i=F^i w_\lambda$ for $\lambda\downarrow0$ and
$k\asymp\lambda^{-1/2}$. Since $LR=R$, the $u_i$ decrease
pointwise and so do $b_i=(Lu_i-1)_+$. The initial truncation
and each $\int b_i$ are bounded by
$\int(\lambda R-1)_+=O(\lambda^2)$ by (3).
Thus $u_i/\lambda$ tends to $R$ in
$L^1$ uniformly through $k$. In (7) the divided integrand
$\lambda^{-2}\Delta(L_0u_i,L_1u_i)$ tends in measure to
$\alpha(L_0R)(L_1R)$ along every sequence $i<k$ and is
dominated by twice the branch product in (3).
The decrease in (7) is therefore
$(\beta_0+o(1))\lambda^2$ uniformly. At either end of a sum
of such decreases the cost of replacing $h(u_i)$ by $u_i$
in integral is at most
$\int w_\lambda^2/2=O(\lambda^2\ln(2/\lambda))$ by (3).
Consequently
$$
 \sum_{i<s}\int b_i\,dm=(\beta_0+o(1))s\lambda^2
 \quad\text{if }s\le k,\quad s/\ln(2/\lambda)\to\infty .
$$
For $r=\lfloor\sqrt k\rfloor$, averages through $r,2r$
bound $\int b_r$ above and below by using the first $r$
and the next $r$ terms. Thus $\int b_r\sim\beta_0\lambda^2$.
By pointwise order,
$\sum_{i<k}\|b_i-b_r\|_1=o(k\lambda^2)$. Indeed the first
$r$ terms cost $O(r\lambda^2)$ and on the rest the norm of
the difference equals the difference of the integrals in
the known direction.

Iterating $u_{i+1}=Lu_i-b_i$ now gives
$$
 u_k=\lambda R-\sum_{j<k}L^j b_r+o_{L^1}(k\lambda^2).
$$
Replacing $R$ in the starting datum defining $b_r$ by $K_r$
costs $O_E(\lambda r^{-E})=o(\lambda^2)$ in this one loss
for any fixed $E>4$, by contraction and Section 1. The new loss uses
at most $2r+1$ trits. Terms with $j<(2r+1)/\eta$ cost
$O(r\lambda^2)$ together. For the rest (4) gives
$L^j b_r=\beta_0\lambda^2 R+o_{L^1}(\lambda^2)$ uniformly.
Hence
$$
 F^k w_\lambda=(\lambda-\beta_0 k\lambda^2)R
                                      +o_{L^1}(k\lambda^2).
$$
For $k=\lfloor\sqrt N\rfloor$ update $\lambda$ from $D/N$
by adding $\beta_0 k$ to its reciprocal at every block.
Truncation and the error of the scalar update cost
$O(\lambda^2+k^2\lambda^3)$ per block. The estimates are
uniform as $N\lambda$ stays in a fixed compact positive
interval. Contraction sums the errors to $o(1/N)$ and
the remaining incomplete block costs $O(k/N^2)$.
This proves the first limit in (8).

For the second we need $\int F^l1\,dm\ll1/l$. For large $l$
and $0\le f\le1$ we have
$$
                 \int F^l f\,dm\le\tfrac14\int f\,dm+O(1/l).
                                                                    \tag{9}
$$
Unroll the inverse tree to depth $l$. A word of length $j$
with $r$ odd edges is valid on one class modulo $3^r$,
maps it affinely onto $\mathbb Z_3$ and has weight
$P=3^r2^{-j}$. Its integrated cost for any terminal function
is $2^{-j}$ times that function's integral. This follows
also by the two changes of variable. At every internal
vertex pay its cap if any valid remaining prefix reaches
product at least $B=d l$, with $d>0$ small and fixed. At one vertex
the probability of that event is at most $B^{-2}$. Sum
$3^{-r}=2^{-j}/P$ over first crossings and use the fair
product martingale bound $1/B$. Even counting redundant
payments, summing over depths costs at most $l/B^2$.

A leaf still needed has no consecutive subword with product
at least $B$. Its integrated contribution is bounded using
only this word restriction. Under fair choices, restart
the product at one after each first strict drop below one.
The duration has exponential tail by the square-root moment
$\rho=(1+\sqrt3)/(2\sqrt2)<1$. Each excursion crosses $B$
with probability at least $1/(6B)$. Stop at the drop or
crossing. The stopped product is bounded by $3B/2$, and
the initial halving alone gives expected deficit $1/4$,
which the upper exit must cover. For some $d'>0$ the
first $\lfloor d'l\rfloor$ independent excursions finish by
$l$ except with probability $o(1)$ by the law of large numbers.
Their chance of all missing $B$ is at most
$\exp(-\lfloor d'l\rfloor/(6B))$. Choose $d$ small enough
that the total bound is at most $1/4$ eventually. This proves
(9). Take $f=F^l1$ and iterate on powers of two, using
monotonicity between them.

The first limit in (8) gives the lower comparison for the
second on sending $D$ to infinity. For the upper, use
$l=\lfloor\epsilon N\rfloor$ with $0<\epsilon<t$ and
$b=\lfloor\eta' l\rfloor$ with $0<\eta'<\eta/(1+\eta)$.
Since $F^b1$ uses at most $b$ trits, (4) and (9) give
$$
 F^l1\le L^{l-b}F^b1,\qquad
 \left\|L^{l-b}F^b1-R\int F^b1\,dm\right\|_1
                                      \ll_\epsilon N^{-3}.
$$
Thus for fixed sufficiently large $D_\epsilon$ the positive
excess of $F^l1$ over $w_{D_\epsilon/N}$ costs
$O_\epsilon(N^{-3})$ in first norm. Contract through the
remaining steps and apply the first limit. The scaled
upper comparison is at most $R/(\beta_0(t-\epsilon))$ in
the limit. Let $\epsilon$ tend to zero. This proves (8).

## 4. Passing from time to a height cutoff

For $H\le V\le X$ let $\Gamma_V$ consist of the first inverse
sites above $V$ from the roots. These sites lie in $(V,2V]$.
Forward from any of them, every subsequent site through first
entry is at most $V$. In particular the inverse subtrees of
$\Gamma_V$ are disjoint even when an earlier forward excursion
takes a path above $V$ more than once. This remains true when
extending the forest beyond $X$ with root departures removed.
On such extensions use $b_x=1/x$ for $x>X$.

Let $p_X(y)$ be the value at $y$ in the graph for $Q_X(1)$.
We will prove
$$
 \sum_{y\in\Gamma_H}\left|p_X(y)-\frac{A}{N}U(y)\right|
                                                =o(1/N).       \tag{10}
$$
The proof also works at $\Gamma_{2H}$. For an integer $J$
fixed for now, remove the subtrees of $\Gamma_H$ containing
any site at most $J$ before the first inverse crossing of $X$.
There are at most $J$ such trees. Their values at $\Gamma_H$
sum to at most $J/H=o(1/N)$ and their $U$ mass is $o(1)$
by (5). On the retained part write
$\Delta_J=\sum_{x>J}|\delta(x)|$.

Fix $0<\epsilon<1/2$. Subdivide $[\epsilon,1]$ into finitely
many intervals $[u,u+v]$ so short that for
$0<\xi<1/2$ and all large $N$ the times
$$
 l_-=\lfloor(1-\xi)vN/c\rfloor,\qquad
 l_+=\lceil(1+\xi)vN/c\rceil
 \quad\text{satisfy}\quad l_+\ln3<uN/4 .
$$
Consider one interval, with $V=e^{uN}$ and $W=e^{(u+v)N}$.
At $\Gamma_W$ give either the full price $1/x$ or
$q(x)=\min(b_x,\lambda U(x))$ for $\lambda=D/N$ with
$0<D<\infty$ fixed. For the full price use $D^{-1}=0$ in
formulas for the output. Propagating to the retained
$\Gamma_V$ gives, in summed absolute error
$o(1/N)+O_{u,v,D}(\Delta_J/N)$, the profile
$$
                   \frac{U(y)}{N(D^{-1}+\beta_0 v/c)}.         \tag{11}
$$

First compare fixed depths $l=l_\pm$ from $y\in\Gamma_V$
using the corresponding terminal prescription at depth $l$.
Along every such inverse path through $l_+$, the site $x_j$
at depth $j$ satisfies $x_j+1\ge(2/3)^j(y+1)$, so it exceeds
$e^{uN/2}$ for large $N$. No root or altered cap is met.
Writing $r_j$ for the odd inverse count and
$P_j=3^{r_j}2^{-j}$, we have
$$
 \frac1{x_j}=\frac{P_j}{y}(1+O(e^{-uN/3})),\qquad
 \ln(x_j/y)=-\ln P_j+o(1).
$$
Indeed each odd inverse contributes the extra factor
$1+1/(3x_j)$ at its child. A valid inverse in the ternary
calculation on a positive integer gives a positive integer
child. Replacing reciprocal prices by $P_j/y$ changes every
sum of prices by at most the same relative error. The
recursion minimizes such sums, stopping at an internal cap
or using all children. Its cost is at most $1/y$.

At the leaves in the finite $D$ case replace $g$ by
$K_r$, $r=\lfloor\sqrt N\rfloor$. The leaves at this depth
are distinct over the forest and range over $O(N)$ octaves,
so (5) costs $o(1/N)$ after multiplying by $\lambda$.
With linear prices the result times $y$ is
$F^l\min(1,\lambda K_r)(y)$ or $F^l1(y)$. Compare it with
$K_r(y)/(N/D+\beta_0 l)$. The mean absolute error on Haar
space is $o(1/N)$ by (8), contraction and the estimate on
$K_r-R$. This error has period dividing $3^{l+r}=o(V)$.
For any nonnegative function of period $P$ its sum with
weights $1/y$ on *any* subset of $(V,2V]$ is at most
$(1+P/V)$ times its period mean. Thus the comparison
transfers to the selected roots. Use (5) once more there
to replace $K_r$ by $g$.

For a specified inverse word of length $j\le l_+$ with $r_j$
odd inverses, summing its linear price on the octave costs
at most $(1+3^{r_j}/V)2^{-j}$. Consequently first crossings
above $W$ by $l_-$ have exponentially small total price.
Under fair bits the sum $-\ln P_j$ has mean $cj$ and such a
crossing requires an upward deviation at least $\xi vN-O(1)$.
Sum the exponential binomial bounds over $j\le l_-$. Likewise
paths still below or at $W$ throughout $l_+$ have exponentially
small total terminal price by the opposite deviation.

For the upper comparison, pay for the early crossings in
full. On continuations of the remaining $l_-$ leaves to
$\Gamma_W$, their values never exceed their caps. For finite
$D$ we also need to compare to $q$ there. For any retained
subset of children,
$$
 \left(\min\left(b_x,\sum_{\rm children}q\right)-q(x)\right)_+
                                  \le\lambda\delta(x)_+.       \tag{12}
$$
This follows from $q\le\lambda U$, separating the case
$q(x)=b_x$. Iterating (12) to the leaves costs at most
$\lambda\Delta_J$ in total since vertices are distinct.
This allows arbitrarily long returns to low sites.
For the lower comparison, truncate the $l_+$ time tree at
its first $W$ crossings. At each crossing the continuation
of the time calculation is bounded by the cap, or by $q$
up to (12) applied *after* the crossing. These latter
continuations stay exponentially high and are disjoint,
so the total excess is again at most $\lambda\Delta_J$.
Charge the noncrossing $l_+$ leaves in full. The two time
profiles differ from (11) by $O_{u,v,D}(\xi/N)$ in summed
norm by (5). Send $\xi$ to zero to obtain (11).

Starting with full price at $X$, apply (11) in descending
order. At each intermediate crossing the profile can be
clipped at $1/y$ at cost $o(1/N)$ by (5), and the errors
add by contraction. Each interval adds $\beta_0 v/c$ to
$D^{-1}$. Thus at $\Gamma_Y$ for $Y=X^\epsilon$ the
reference is $\lambda U$ with
$\lambda=A/((1-\epsilon)N)$, at cost
$o_\epsilon(1/N)+O_\epsilon(\Delta_J/N)$.

For propagation from there to $\Gamma_H$, (12) again gives
the upper bound. For a lower bound stop the inverse trees
additionally at the first site at most
$B=\max(\lfloor KN\rfloor,\lfloor\sqrt H\rfloor)$, assigning
zero there. Include any missing root children as zero
leaves. All internal vertices now have all their actual
children and the unchanged caps. The deficit compared to
$\lambda U$ is bounded by the child deficits plus
$$
           \lambda|\delta(x)|+(\lambda U(x)-1/x)_+.
$$
The first terms sum to at most $\lambda\Delta_J$, the
second to $O(\epsilon/N)+o(1/N)$ through $Y$ by (6).

New zero leaves lie in $(B/2,B]$. Each follows a forward
path above $B$ until it reaches above $H$. For any fixed
$l$ this requires the multiplier through $l$ steps to
exceed $1/2$ eventually, since $H/B\to\infty$ and the
affine error is bounded at fixed $l$. Hence the fraction
of these sites is $O(\rho^l)+o_l(1)$ by the parity bijection
and the fair square-root moment. Letting $l$ grow, (5)
shows their total $U$ mass tends to zero. Each leaf is
counted only once by determinism. Finally change $\lambda$
to $A/N$ at $\Gamma_H$ at cost $O(\epsilon/N)$ by (5).
Take $X$ and then $J$ to infinity, then $\epsilon$ to zero.
This gives (10) uniformly in the targets and reductions.
All estimates hold with $2H$ replacing $H$ as claimed.

## 5. Removing the ternary weights

By (10) and forest contraction we can use the exterior
offers $AU(x)/N$ at $H$. The common caps below $H$ are now
applied to the same first-entry forest. By (5) the numerator
$g$ on the exterior can be replaced by $K_d$ at summed cost
$O_D(d^{-D}/N)$ for fixed large $d$. Compare the two
numerators $w=K_d$ and $w=1$.

For each exterior site whose path stays in the box from step
one to its first root, choose a flow in $[0,Aw(x)/(Nx)]$.
Other exterior sites contribute zero. At each interior nonroot the sum
of chosen amounts passing through it must respect its cap.
Tree induction shows these constraints attain the recursion
at every root simultaneously, by trimming the child flows
when needed.

For fixed $l$ exempt the first $l-1$ positive steps of
each path from its charges. None of those sites is at most
$KN$ for large $X$, since $T^j x\ge x/2^j$. At each such
site the exempt contribution is $O_{d,l}(1/(NH))$ by
indegree at most two. The ordinary cap is at least $1/H$.
Multiplying the relaxed flows by $(1+C_{d,l}/N)^{-1}$ for
sufficiently large $C_{d,l}$ restores feasibility. The total
supply is $O_d(1/N)$, so the sum of increases in the relaxed
entries is $O_{d,l}(N^{-2})$.

The relaxed comparison needs only the two input measures
at time $l$, retaining $T^j x\le H$ through $1\le j\le l$.
At and after $l$ all paths with the same endpoint face
identical constraints. Removing excess supply decreases
the entry totals by at most the amount removed. To compare
these measures, first ignore the height tests after step
$j<l$. For fixed $l$ and large $X$, a later exit by step
$l$ requires a multiplier of at least $1/3$ at its date.
The omitted tests therefore cost $O_d(\rho^j/N)+o_{d,l}(1/N)$
by summing the fair square-root bounds.

In each binary class modulo $2^j$ the remaining restrictions
cut out an interval by affine iteration. Break its progression
indices into groups of $2^l$ consecutive integers, dropping
a last incomplete group. At fixed $j,l$ the discarded mass
is $o(1/N)$ and replacing $1/x$ by its first value per group
has relative cost $O(2^{j+l}/H)$. Apply L13897 (2) with
step $2^j$, modulus $3^d$, time $l$ and length $2^l$.
At fixed $j,d$ its hypothesis holds for large $l$. The
joint law of the index residue and endpoint approaches
uniform times the endpoint law in summed absolute distance.
Since $2^j$ permutes residues modulo $3^d$ and $K_d$ has
mean one, the difference of the two pushed measures times
$N$ tends to zero as $X$ then $l$ tend to infinity, apart
from the omitted-test bound. Let $j$ and then $d$ grow.
This proves (1).

## 6. A cap reduction outside the allowed range

Take $S=[1,\lfloor N\rfloor]$ and compare the original
caps with zero caps on all $x\le H<Tx$. The reduced graph
through $H$ has unchanged entries, since such edges leave
the box. In the graph through $X$ consider
$4H/5<x\le9H/10$ with first three bits $100$. Then
$y=Tx$ is even and above $H$, $T^2x<H$ and
$T^3x=3x/8+O(1)$. Through date $l=\lfloor\sqrt{\ln H}\rfloor$
require all products starting at date three to be below two
and the last to be at most $1/\ln H$. Conditional on the
three bits this retains at least $1/2-o(1)$ of the fair
words. Use the martingale bound for reaching two and the
square-root moment for the last product. The affine errors
through $l$ are $H^{o(1)}$. Thus the sites from date two
through $l$ are below $H$, and the last is below $N$ for
large $X$. Hence $y\in\Gamma_H$ and $2y\in\Gamma_{2H}$.

These $x$ have total $U$ mass at least
$\ln(9/8)/16-o(1)$. Indeed replace $g$ by fixed $K_d$
using (5). The period $2^l3^d=o(H)$ gives the product
of the fair word frequency and the mean one of $K_d$
in reciprocal weights by partial summation. Then let $d$
grow. At each distinct $y$ the changed flow is at most
the original one at $2y$. Since
$U(y)-U(2y)=U(x)-\delta(y)$, (10) on the two boundaries
and summability of $\delta$ give a loss at $\Gamma_H$ of
at least $(A\ln(9/8)/16-o(1))/N$. No other boundary value
increases.

With unchanged caps all but $o(1/N)$ of the original mass
at $\Gamma_H$ can reach the targets. Replace the boundary
by $AU/N$ using (10), then trim each interior nonroot to
the lesser of $AU(v)/N$ and $1/v$. The loss at $v$ is at most
$A\delta(v)_+/N+(AU(v)/N-1/v)_+$. All such vertices exceed
$\lfloor N\rfloor$, so summability and (6) through $H$
give the claim. The changed entries cannot exceed their
boundary sum. Apply (1) to the unchanged caps to obtain
the stated positive lower limit.

## 7. The digit process for even insertions

We now prove (2). Write $\theta=\log_2 3$. Take
$w=(x,z)$ with independent Haar coordinates on
$\mathbb Z_2\times\mathbb Z_3$, and set
$\sigma w=(x+1,z+1)$. Use the same shortcut rule on
$\mathbb Z_2$, with $J_j(x)$ the number of odd departures
through $j$ steps. Define
$$
 G(x)=[3^{J_j(x)}2^{-j}<2\text{ for all }j\ge1].
$$
From $2z$ use inverse steps $v\mapsto2v$ and
$v\mapsto(2v-1)/3$ when integral in $\mathbb Z_3$.
For a word of length $d\ge1$ put $r_j$ equal to the
number of odd inverses among its first $j$ steps. Keep
the word if all steps are integral and
$$
 2^j<3^{r_j}\quad(1\le j\le d),\qquad
 2^d>3^{r_d}/2.
$$
Set
$$
 D(z)=-1+\sum_{\rm kept}3^{r_d}2^{-d},\quad
 f(w)=G(x)D(z),\quad A_j(w)=\sum_{h=0}^{j-1}f(\sigma^h w).
$$
Write $G_l,D_l$ for the tests through $l$ steps, summing
only words of length at most $l$. The chance that $G_l$
differs from $G$ is $O(\rho^l)$ by the square-root moment.
Each inverse word is integral on one class modulo $3^{r_d}$
by successive inversion. The expected contribution of
length $d$ in the positive sum is at most
$\Pr(\operatorname{Bin}(d,1/2)>d/\theta)$, exponentially
small in $d$. Each summand exceeds one. Hence the sum is
finite almost surely, and truncating either by length or
by odd count at $l$ changes it with probability $O(e^{-c'l})$
for an absolute $c'>0$.

The key estimate allows the location of the interval to
depend on the entire observed sample. For $n\ge16$, $L\ge0$,
$$
 \mathbb E\sup_{a\in\mathbb R}\frac1n
    \#\{0\le j<n:A_j(w)\in[a,a+L]\}
             \ll\frac{1+L}{\sqrt{\ln\ln n}}.                  \tag{13}
$$

### Conditional separation

Fix a length $s$ and condition on $\mathcal F_b$, the
entire binary coordinate and the first $b$ trits. Say the
prefix is live if for some $0\le j<s$ with $G(x+j)=1$
there is a kept word at $2(z+j)$ with $b$ odd inverses.
For $b=0$ use the empty word. At level $b>0$ the only
possible length is $d_b=\lfloor b\theta\rfloor$. Every
longer word with more odd inverses can be cut after its
$b$th odd inverse and padded with doublings to $d_b$.
The ratios remain below one and the last is above $1/2$.
Thus a prefix which is not live stays so on every extension.

Conversely, at a live prefix choose one witness. Its
terminal site has the form $(2^{d_b+1}(z+j)-B)/3^b$
for a fixed integer $B$. The three choices of the next trit give all
residues of that site modulo three. One permits an odd
inverse followed by at most one doubling to reach $d_{b+1}$.
The new ratios meet the same tests. Every live prefix
therefore has a live child.

Starting at a live prefix, stop at the first node having
a child which is not live. This occurs almost surely by the
exponential odd-count tail, since the chance of any word
above level $B$ among the $s$ dates is $O(se^{-c'B})$.
At this node the next trit is still uniform. On a child
which is not live the entire sum $A_s$ is fixed at its
value through the parent level. On every live child it
increases by more than one. Hence, on a live prefix,
$$
 \sup_{|I|=1}\Pr(A_s\in I\mid\mathcal F_b)\le2/3.              \tag{14}
$$

For $s=3^{2b}$, $b\ge1$, the chance the prefix at $b$ is
not live is $O(e^{-c''b})$ for some $c''>0$. Given the
trits choose $0\le j_0<3^b$ with
$2(z+j_0)\equiv-1\bmod3^b$. Each $j=j_0+i3^b$ with
$0\le i<3^b$ permits $b$ odd inverses, since $-1$ is fixed
by the odd inverse, followed by doublings to $d_b$.
The first $2^{d_b}$ choices give a complete binary period
through $d_b$ steps. At least half satisfy $G_{d_b}=1$
by the fair martingale bound. The expected fraction failing
later is $O(\rho^{d_b})$ by independence of the two coordinates.
Markov's inequality proves the assertion.

### Translates of a common density

Choose $a(w)$ as the least sample value attaining the
maximum in (13), a measurable choice. For $\tau_t g(u)=g(u-t)$
and $\phi={\bf1}_{[-1/2,1/2]}$ put
$$
 p_w=\frac1n\sum_{j=0}^{n-1}
       \tau_{A_j(\sigma^{-j}w)-a(\sigma^{-j}w)}\phi,\qquad
 I=[-1/2,L+1/2].
$$
By invariance, $\mathbb E\int_I p_w$ dominates the left side
of (13). Each density has $L^2$ norm at most one. The two
lists of translates below agree after shifting the indices,
except for at most $s$ terms on either end. Thus
$$
 \|p_{\sigma^s w}-\tau_{A_s(w)}p_w\|_2\le2s/n
                                      \quad(0\le s\le n).
$$
Put $p^{(b)}=\mathbb E(p\mid\mathcal F_b)$ and
$X_b=\mathbb E\|p^{(b)}\|_2^2$. For $B>b$,
$$
 \mathbb E\|p^{(b)}_{\sigma^s w}
               -\tau_{A_s(w)}p^{(b)}_w\|_2^2
      \ll X_B-X_b+(s/n)^2+se^{-c'B}.                          \tag{15}
$$
Indeed truncate the shifts through $B$ odd inverses,
paying norm at most two on an exceptional set of measure
$O(se^{-c'B})$. Project onto $\mathcal F_B$. The truncated
translation is now known, and $\sigma^s$ preserves this
field in both directions. Replacing the projected densities
by those at $b$ costs mean square $X_B-X_b$ each by
orthogonality. Restore the true shifts at the same tail cost.

For a mixture $g$ of translates of $\phi$ and $|d|\ge1/2$,
write $u=\int_Ig$. We have
$$
 \|\tau_d g-g\|_2^2\gg u^3/(1+L)^3+\|g\|_2^6.                 \tag{16}
$$
For the first term take $q=\lceil2(1+L)\rceil+1$. The
intervals $I+jqd$ are disjoint. Their masses $u_j$ start
at $u$ and, if $u>0$, reach at most $u/2$ within
$\lceil2/u\rceil$ steps. Cauchy's inequality gives
$\sum_{j\ge0}(u_j-u_{j+1})^2\gg u^3$. This sum is at most
$(1+L)\|\tau_{qd}g-g\|_2^2\le(1+L)q^2\|\tau_dg-g\|_2^2$.
For the second term average the first $m$ translates by
multiples of $d$. The supremum is at most $3/m$ by the
spacing for each translate of $\phi$, and the norm at most
$\sqrt{3/m}$. With $m=\lceil12/\|g\|_2^2\rceil$ the average
differs from $g$ in norm by at least $\|g\|_2/2$ and at
most $m\|\tau_dg-g\|_2$. This proves (16).

Use $s=3^{2b}\le n$. Take two independent extensions
conditional on $\mathcal F_b$. Both projected densities
in (15) before real translation agree across the extensions.
By (14), on a live prefix the two translations differ by
more than $1/2$ with probability at least $1/3$. Apply
(16) with $g=p_w^{(b)}$, which is still a mixture. The
squared triangle inequality bounds the expected separation
by a constant times the right side of (15). The terms in
(16) are bounded by one each on nonlive prefixes. Jensen's
inequality now gives, for $m_*=(1+L)^{-1}\mathbb E\int_I p_w$,
$$
 m_*^3+X_b^3\ll
   X_B-X_b+(s/n)^2+se^{-c'B}+e^{-c''b}.                        \tag{17}
$$
Take an integer $C>1$ with $c'C>2\ln3$ and $B=Cb$.
Use the successive powers $b$ of $C$ from $\sqrt{\ln n}$
to $(\log_3 n)/4$. There are order $\ln\ln n$ comparisons.
All three errors are $O(e^{-c'''\sqrt{\ln n}})$ for some
$c'''>0$. If $m_*\le1/\sqrt{\ln\ln n}$ we are done.
Otherwise absorb these errors for large $n$ and put
$Y_b=X_b+m_*$. Then $Y_{Cb}-Y_b\gg Y_b^3$ and
$m_*\le Y_b\le2$. Substitution gives
$Y_b^{-2}-Y_{Cb}^{-2}\gg1$. Summing gives
$m_*^{-2}\gg\ln\ln n$, proving (13).

## 8. Exceptional blocks for the finite graph

Use $K,T_0,k,n$ as in (2), $l=\lfloor k/100\rfloor$ and
average over all sliding blocks $i=a,\ldots,a+n-1$ with
$U_0=2a-1\ge K$, $U_1=2(a+n-1)\le2K$.
We discard a fraction $O(k^{-\epsilon})$ of these blocks
for some absolute $\epsilon>0$, independently of the caps
and the chosen supply.

First require the full forward paths from the $i$ to agree
at step $l$. By L13744(b1) on complete binary periods
and one remainder, failure costs
$O(n\sqrt{\ln(2n)/l}+n2^l/K)$ by comparing each shift with
$a$. Here the full paths continue after any exit.

Next exclude every inserted site $U_0<y\le U_1$, odd or even,
having an inverse word of length $l$ staying in $[1,y]$.
An inverse word of length $j\le l$ with $r$ odd steps ends
at $2^j y/3^r+O(l2^l)$ by iteration. Its pure ratio differs
from one by at least $3^{-l}$ for $j\ge1$, and
$K3^{-l}\gg l2^l$ with diverging ratio. Thus $3^r>2^l$
is necessary at length $l$. Each word requires one class
of $y$ modulo $3^r$, hence one class of $a$ for each
fixed offset of $y$ from $2a$. The discarded fraction is
$$
 \ll n\left(\sum_{3^r>2^l}{l\choose r}3^{-r}+2^l/K\right)
 \ll n\left(e^{-c_1 l}+2^l/K\right)
$$
for some $c_1>0$, by the fair binomial tail above $l/\theta$.
This rules out any new cycle through $y$, since repeated
traversals supply an inverse path of length $l$.

Finally mark the set $V$ of sites with an inverse path of
length $k$ inside $[1,2K]$, allowing repeats. Within this box
a site outside $V$ has fewer than $2^k$ distinct ancestors
including itself, and no circulation can feed it. At cutoff $D$ from $U_0$
to $U_1$ each site $D/2<u\le D$ gets one exterior offer
$t/(2Ku)$, and there are no other exterior inputs. Indeed
an odd exterior site maps above $D$. Thus the input at an
unmarked site is at most
$$
            2^kT_0/K^2=o(1/K)<c_0/(2K)
$$
eventually, below its cap away from one.

Exclude any $i$ visiting a mark through date $l$. Only
$v\ge K2^{-l-1}$ need be counted. For such $v$ an inverse
word of length $k$ staying inside $[1,2K]$ requires
$2^k v/3^r\le2K+O(k2^k)$ for its odd count $r$.
Hence $2^k/3^r\le2^{l+3}$ and
$r\ge(k-l-3)/\theta\ge31k/50$ eventually, since
$3^{17}<2^{27}$. Counting classes as before, the number
of these marks divided by $K$ is
$$
 \ll 2^{l+3}\Pr(\operatorname{Bin}(k,1/2)\ge31k/50)+2^k/K
 \ll 2^{l-k/25}+2^k/K.
$$
The fair tail is at most $\exp(-2(3/25)^2 k)\le2^{-k/25}$
by the exponential moment bound for fair bits and $\ln2<7/10$.
Pulling back through at most $l$ steps costs at most a
factor $n2^{l+1}$ by indegree. Since $K\ge2^{10k}$, all
the exclusions together have the claimed bound.

## 9. One threshold for a block

Extend a single choice of $t$ and caps across a retained
sliding block. Use units $t/K$ for all amounts here.
The sites visited from $i$ through step $l$ exceed one
and are either at most $U_0$ or above $U_1$. Indeed
$|3^{J_j(i)}2^{-j}-2|\ge2^{-l}$ through that time and
the additive error is $O((3/2)^l)$, much smaller than
$i2^{-l}$, as is $2n$. Thus $G_l(i)$ decides whether
the path stays inside through date $l$ at every cutoff
in the block. A failing path exits above $U_1$ without
clipping. Passing paths reach the same old site
$w=T^l a$ without clipping.

If any path passes, follow the suffix from $w$ in the old
graph until one, exit or repetition. Its first exit cannot
be a newly inserted site $y$. Otherwise a passing prefix
followed by this suffix gives a path of length at least
$l+1$ inside $[1,y]$ to $y$, excluded in Section 8.
Thus the stopped suffix stays the same across the block.

At insertion of $y$ the entire inverse tree of $y$ through
$y$ contains fewer than $2^l$ sites. It is unclipped, since
each vertex has at most that many donor ancestors, with the
same bound valid before insertion. There is no new cycle.
An odd insertion removes no donor and sends its new output
outside. At $y=2i$, the input at $i$ loses $1/y$ from
the former exterior site $y$. In return $y$ sends $1/(2y)$
from its doubling parent plus the inputs of old donors
which previously exited at $y$. The net change is
$$
 \delta_i=\frac1{2y}\left(-1+
   \sum_{\substack{i<u<y\\u\ {\rm reaches}\ y\ {\rm in}\ [1,y]}}
                                \frac{y}{u}\right).            \tag{18}
$$
None of those donors could previously pass $i$, since
this would close a cycle through $y$. At an eligible $i$
the sum is empty, since an odd parent of $y$ would require
$2i\equiv2\bmod3$. Thus $\delta_i=-1/(2y)$ exactly.
After eliminating $y$, changes in the old flows propagate
only along the stopped path of $i$.

If $i$ fails, the change affects no loss. If passing changes
feed a contained cycle avoiding one, conservation assigns the whole
change to loss outside one, by summing inputs minus outputs
in the closed component. This holds also when the cycle
has a circulating flow. Otherwise stop the common suffix
before one or exit. If it contains no marked site, no loss
changes. In the remaining case retain the segment
$v_0=w,\ldots,v_d$ through its last marked site. No failing
path can affect this segment, since it would have to visit
that mark before exiting. No passing prefix can meet the
segment strictly before reaching $w$, as that would put
$w$ on a cycle. All side inputs $s_j$ at $v_j$, $j\ge1$,
are therefore fixed. They may already reflect upstream
clipping.

Let $m$ be the actual input at $w$ before its cap at
cutoff $U_0$. Immediately before insertion $2i$ this input
is $X_i=m+\sum_{a\le h<i}G_l(h)\delta_h$. The sum includes
the ineligible insertions. Iterating minima down the segment
gives outgoing amount $\sum_{j=1}^d s_j+\min(X_i,\tau)$,
where
$$
          \tau=\min_{0\le h\le d}
          \left(\frac{K b_{v_h}}t-\sum_{j=1}^h s_j\right).
$$
Thus the variable part of the loss is $(X_i-\tau)_+$.
A strictly partial decrease at an eligible insertion requires
$$
        0<m+\sum_{a\le h<i}G_l(h)\delta_h-\tau<1/(2y).         \tag{19}
$$
At equality on the left the decrease is zero, and at
equality on the right it is full.

## 10. Counting the partial decreases

The donors in (18) correspond exactly to the words in
$D_l(i)$ contributing to its positive sum. All paths into
$y$ are shorter than $l$ in its box. The gap from one in
the inverse ratio test is at least $3^{-l}$, and the gap
from $1/2$ at the final site at least $3^{-l}/2$. Both
dominate the relative affine errors. The sites are positive
since even the smallest pure site is at least $K(2/3)^l$.
The ternary integrality test suffices for an odd inverse,
as $(2v-1)/3$ is odd whenever integral. Different retained
words cannot give the same donor by determinism and absence
of a cycle at $y$. At each donor the ratio $y/u$ differs
from $3^{r_j}/2^j$ at its word length $j$ by $O(l2^l/K)$.

Multiplication of (18) by $4a$ gives the extra factor
$a/i=1+O(n/K)$. Hence uniformly over partial sums,
$$
 \left|\sum_{a\le h<i}G_l(h)\big(4a\delta_h-D_l(h)\big)\right|
        \ll n2^{l+1}(n+l2^l)/K=o(1).
$$
By (19) the corresponding partial sums of $G_lD_l$ lie
in a single interval of length at most two for all
sufficiently large $K$. Its position can depend on the
entire graph and all the choices made on the block.

Take the maximum count in such an interval before averaging
over *all* sliding starts. The truncated tests on the
whole block depend only on $a\bmod6^l$. A full period
has the joint law of the truncated tests under the translation
$\sigma$ in Section 7 by the Chinese remainder theorem.
The remainder costs $O(6^l/K)$ in mean fraction. Restoring
the infinite tests anywhere on the block costs $O(ne^{-c_2 l})$
for some $c_2>0$ by the two tails. Thus (13) gives a mean
fraction $O(1/\sqrt{\ln\ln n})$ including the exceptional
blocks. This argument never conditions the digit law on
a block having passed the tests.

Each sliding block meets at most two of the partition
blocks in (2). Extend each choice separately across the
sliding block and use two fitted intervals. Every interior
index is counted by $n$ sliding blocks, and the ends cost
$O(n)$ indices. Since $\ln\ln n=\ln\ln k+O(1)$, this proves
(2) uniformly over the allowed choices.
