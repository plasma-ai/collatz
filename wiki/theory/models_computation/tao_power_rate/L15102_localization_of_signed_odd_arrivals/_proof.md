---
name: theory/models_computation/tao_power_rate/L15102_localization_of_signed_odd_arrivals/_proof
desc: |
  Cut at the first tilted minimum. A positive weighted average
  selects one depth which controls the earlier depths.
  Count large cut sites by their first drop or their image,
  then estimate omitted starts in each strict column.
tags: []
sources: []
created: 2026-12-25T02:32:53Z
updated: 2026-12-25T05:17:57Z
---

# theory/models_computation/tao_power_rate/L15102_localization_of_signed_odd_arrivals/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15102_localization_of_signed_odd_arrivals/_index|L15102]].
All logs are binary except $\ln$. We use three uniform estimates from
the chapter on first arrivals, quoted in §1. The two improvements
using image counts enter only in §4.

## 1. Strict columns

Let $H_t(z)$ be the shortcut duration of $t$ odd returns from $z$.
Take $s=1/16$. Call a path of $l$ shortcuts ending at $z$ strict if
its site $b$ steps before the end exceeds $2^{sb}z$ for $1\le b\le l$.
Include the empty path. Put
$$
 \bar G_t=\{z\text{ odd}: 2^{sa}T^az\ge z\ (0\le a\le H_t(z))\},
 \qquad G_t=\{z\in\bar G_t:3\nmid z\}.
$$
The first minimum of $2^{sa}T^au$ through an odd return is odd,
since any even site is followed by a tilted decrease. Cutting there
gives a strict prefix and a suffix starting in $\bar G_t$ for its
remaining $t$ returns. Conversely concatenating these pieces gives
that first minimum, even with repeated visits. For odd starts, only a prefix
of length zero can end at a multiple of three.

For an odd unit $z$ sum $h(u)=1/u$ and $Lh(u)$ respectively over odd
$u$ arriving strictly at $z$ in $r$ odd departures. Denote the two
sums by $J_r(z),K_r(z)$, with $K_{-1}=0$. Write $E_r$ for the
supremum over such $z$ and $X\ge0$ of $z$ times the absolute value
of the sum of $D(u)$ on the same column with $u>X$. We need
$$
 J_r(z)\ll 1/z,\quad K_r(z)\asymp 1/z,\qquad
 e_r:=E_r+\sup_z z|K_r(z)-K_{r-1}(z)|\ll_A(1+r)^{-A}       \tag{1}
$$
for every $A>0$. Here and below absolute value of a signed sum
is taken after addition.

We spell out the use of the paper's strict arrival estimates.
At length $l$ and count $i$ let $\mathcal D_l(i)$ be the measure on
$U=z-3^i2^{-l}u$ giving each strict start, even or odd, mass
$3^i2^{-l}$. Put $R_l=\mathcal D_l-p_1*\mathcal D_{l-1}$, with $p_1$ fair on
$\{0,1\}$ acting on the count and $\mathcal D_{-1}=0$. On strict paths
$0\le U<8$ and $z-U\ge z\exp(-M_s/z)$, where
$M_s=1/(3(2^s-1))<8$. Thus $f_z(U)=1/(z-U)$ extends by a
constant beyond this range with bounded variation norm $O(1/z)$
on $[0,8]$. It changes each mass to $1/u$.

In the paper's chapter on uniform first arrivals, “Summable errors on strict arrivals” gives
$\sum_i|\int f_z\,dR_l(i)|\ll_A(1+l)^{-A}/z$.
All initial doublings preserve strictness. Summing strict rows
over lengths at fixed count therefore gives $2J_r(z)$.
Iterate the recurrence and use
$\sum_{a\ge k}2^{-a}\binom ak=2$ for $k\ge0$ to get
$$
 J_r(z)=\sum_{l\ge0}\sum_{0\le i\le r}\int f_z\,dR_l(i)
       =\int f_z\,dB_z+O_A((1+r)^{-A}/z).
$$
Indeed the absolute bound justifies summation and the omitted
$i>r$ require $l>r$. Summing over all $i$ telescopes in $l$.
By “The offset measure” the row sums tend to $B_z$ with bounded
total mass and $B_z((0,1/4))\gg1$ for units. Thus the integral
is comparable to $1/z$. This is the scalar version of “Strict
columns” in the chapter on odd first visits.

The odd parents of $u$ are $(2^g u-1)/3$ for $g\ge1$ satisfying
$2^g u\equiv1\bmod3$. Summing the geometric main term gives
$$
 Lh(u)\le6/u,\qquad
 D(u)=\sigma(u)/u+O(u^{-2}),\qquad
 \sigma(u)=(u\bmod3)-1 .
$$
The sum for each column converges absolutely. For the term
$\sigma(u)/u$ in a fixed row with $u>X$ restrict to
$U<z-3^i2^{-l}X$. The BV norm remains $O(1/z)$.
“An interval and a small odd modulus” at modulus three bounds
the difference between each class and one third of the row on
every subinterval of $[0,8]$ by $O_A((1+l)^{-A})$. Its count
range covers the strict support, since $3^i2^{-l}u\le z$ and
$u>2^{sl}z$ for $l>0$. Integration against the test gives
$O_A((1+l)^{-A}/z)$ because $\sigma$ has mean zero.
Bounded lengths cost $O(1/z)$ directly. To remove the even starts,
subtract half the corresponding row at length $l-1$ with threshold
$X/2$ and sign $\sigma(2u)$. The extra initial halving preserves
strictness, and the sign still has mean zero. Treat $l=0$ directly.
Sum over $l\ge r$, increasing $A$. The square error costs at most
$O(2^{-sr}J_r(z)/z)$ since $u\ge 2^{sr}z$. This proves the bound
on $E_r$ and hence on $K_r-J_r$.

For the lower bound at bounded $r$, a unit parent can always be
chosen with $4\le g\le9$, since two generates the units modulo
nine. Each backward step within this gap satisfies strictness,
as the completed gap multiplies the site by at least
$(2^g-1)/3>2^{sg}$. Iterate to obtain a strict unit start
$u\le (2^9/3)^r z$, where $Lh(u)\ge1/u$. This proves (1).

## 2. A positive convolution

Put
$$
 F_t(y)=\sum_{z\in G_t,\ S^tz=y}1/z .
$$
On $2^m\le z<2^{m+1}$ this sum, even using $\bar G_t$, is
$O(2^{-\eta m})$ for some $\eta>0$ uniformly in $y,t$.
Indeed paths of fewer than $l=\lfloor m/2\rfloor$ shortcuts
give at most $2^l$ starts, since each parity word determines
one inverse at most. For longer paths the first $l$ shortcuts
have $i\ge\alpha l-O(1)$ odd departures, with
$\alpha=(1-s)/\log 3>1/2$. This follows from
$2^{-sl}z\le T^lz\le3^i(2^{-l}z+1)$, the upper bound by
iterating the affine steps. The parity words occur once on each
block of $2^l$ starts by the two branches modulo successive
powers of two. The binomial tail gives the saving.

Take $Q_0(v)=1$, $Q_i(v)=Q_{i-1}(v)(1+v/R_i)$ with $R_i\ge2^i$
large enough that $\sum_r e_r(Q_i(r)-Q_{i-1}(r))\le2^{-i}$.
This uses just the finite moments in (1). For $Q=\lim_i Q_i$
and a large fixed $B\ge1$, let $w_r=1/Q(r/B)$. Then $w_0=1$,
$w$ is decreasing and log-convex, $w_{r+d}\ge w_rw_d$, and $w_r$
decays faster than every inverse power. Each assertion follows
from the factors, using any fixed number of them for decay.
Also $\log(1/w_r)=O(\log^2(2+r))$ by comparison with $R_i=2^i$.
We have $\sum_r e_r Q(r)<\infty$, so
$\sum_r e_r(1/w_r-1)\to0$ as $B\to\infty$.

Set $\Delta_0=M_1$, $\Delta_j=M_{j+1}-M_j$ for $j\ge1$, and
$$
 P_n(y)=\sum_{r=0}^n w_r\Delta_{n-r}(y)
 \asymp\sum_{r=0}^n w_r F_{n-r}(y).                           \tag{2}
$$
To prove the comparison cut $M_{n+1}=L^n(Lh)$ at the first
tilted minimum. Only unit starts contribute. For each suffix
of length $n-r$ starting at $z\in G_{n-r}$ the coefficient in
$P_n$ is $\sum_{i=0}^r w_{r-i}(K_i(z)-K_{i-1}(z))$. Dividing
by $w_r$ gives $K_r(z)$ up to $z^{-1}\sum_i e_i(1/w_i-1)$.
Fix $B$ so that this error is less than half the lower bound
in (1). All sums at finite depth are absolutely convergent by
$Lh\le6h$. In particular $P_n$ is uniformly bounded by the
octave bound and summability of $w$.

For a unit $x$ and $y=S^nx$ its own cut at $z$ after $r$ odd
departures satisfies $z\le2^{-sr}x$. Thus $P_n(y)\gg1/x$
because $\inf_r 2^{sr}w_r>0$.

## 3. Selecting one depth

Write the formal reciprocal of $\sum_{i\ge0}w_i v^i$ as
$1-\sum_{i\ge1}c_i v^i$. Then $0\le c_i\le w_i$.
Indeed $c_i=w_i-\sum_{1\le k<i} c_k w_{i-k}$, and induction
bounds the sum by $w_i$ using
$w_{i-k}/w_{i-1-k}\le w_i/w_{i-1}$ and the preceding identity.
At one, $\sum c_i=1-1/\sum w_i<1$. Fix $0<\epsilon<1/2$
with $\lambda=\sum c_i w_i^{-\epsilon}<1$, possible by dominated
convergence.

Maximize $w_d^\epsilon P_{n-d}(y)$ over $0\le d\le n$.
The lower bound at $d=0$ and the uniform upper bound force
$w_d^\epsilon\ge c_0/x$ for a fixed $0<c_0<1$. Take $H(x)$
to be the largest such $d$, increased to at least one.
It is nondecreasing and $x^{o(1)}$ by the decay of $w$.
For $n>H(x)$ write $j=n-d\ge1$. At this same $y$,
$$
 P_{j-r}\le w_r^{-\epsilon} P_j\quad(0\le r\le j),\qquad
 B_j(y;\infty)=\Delta_j=P_j-\sum_{i=1}^j c_iP_{j-i}
       \ge (1-\lambda)P_j\gg1/x.                              \tag{3}
$$
This uses $w_{d+r}\ge w_dw_r$. The zero index is excluded
because $\Delta_0$ includes an initial correction.

## 4. Large cut sites

Use the depth $j$ selected in (3). For each fixed $r_0$,
uniformly for $0\le r\le\min(r_0,j)$ as $R\to\infty$, we claim
$$
 \sum_{\substack{z>R,\ z\in\bar G_{j-r}\\S^{j-r}z=y}}1/z
 \ll_{r_0} R^{-\gamma}+o_{r_0}(1)P_j(y),                      \tag{4}
$$
where $\gamma>1/a$ for each cutoff exponent $a$ on the card
under its corresponding inputs.

On $2^m\le z<2^{m+1}$ run $m$ shortcuts, stopping at
$H_{j-r}(z)$ if earlier. An earlier visit to $y$ does not end
the test. For the two image bounds instead run $K(m+1)$ shortcuts
with the same stopping rule. Use an exponent $\xi<1-1/a$
for which the number of distinct full images from $[1,2^{m+1}]$
is $O(2^{\xi(m+1)})$. For $a=11$ use
[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]]
with $\xi=0.9083$. For $a=10^6/93689$ use
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
with all corrections zero. Its strict inequality for the infimum
allows a fixed $K$ and fixed schedule budget with limiting upper
exponent strictly below some $\xi<0.906311$. These are ordinary
images of an initial interval. Choose $\delta>0$ small enough
that $\xi+\delta<1-1/a$. For the test of length $m$ take
$\delta=1/32768$.

**No early drop.** Suppose the sites during the test stay at least
$z2^{-\delta m}$. At any tested duration $b$ with $i$ odd departures
and endpoint $v$, multiplication at the odd steps gives
$$
 1\le 2^b3^{-i}v/z\le\exp(b2^{\delta m}/(3z)).
$$
For fixed $(b,i,v)$ this places the starts in an interval of
length $O(m2^{\delta m})$. An early terminal fixes $v=y$, with
$O(m^2)$ choices of $(b,i)$. At full duration the image estimate
therefore costs $O(m^2 2^{-(1-\xi-\delta)m})$ in reciprocal mass.
For the elementary test at full duration $m$ the endpoint lower
bound forces $i\ge (1-\delta)m/\log 3-o(1)$. Take
$q=6309/10000<(1-\delta)/\log 3$ with binary entropy $H_2(q)<19/20$.
The two inequalities follow from $3^{63090}<2^{99996}$ and
$10000^{10000}<2^{9500}6309^{6309}3691^{3691}$.
The parity bijection and binomial tail now bound the number of
starts by $2^{mH_2(q)}$ for all large $m$. Each case gives a
reciprocal bound $O(2^{-\gamma m})$ with $\gamma>1/a$.

**Early drop.** At the first drop below $z2^{-\delta m}$ choose
the earliest tilted minimum from there through the full terminal,
with site $u$ at shortcut time $b$ and $i$ odd departures.
Then $b\ge\delta m$, since no step decreases a site by more
than a factor of two. Also $b=O(m)$ by comparing the tilted
minimum with the tilted value at the drop and using $u\ge1$.
We have $u<z2^{-\delta m}$ and $u\in G_{j-r-i}$ with
$S^{j-r-i}u=y$. All earlier sites are at least $u$, by the first
drop rule before the drop and tilted minimality thereafter.

At fixed $(b,i,u)$ the same product is at most $\exp(b/(3u))$.
If $u\ge b$ the starts therefore lie in an interval of length
$O(m2^m/u)$. For $u<b$ the entire octave satisfies this length
bound. Since $u<2^{m+1-\delta m}$ the interval can be covered
by blocks of $2^l$ consecutive starts of total length
$O(m2^m/u)$, with $l=\lfloor\delta m\rfloor$. As in §2 at least
$\alpha l-O(1)$ odd departures are required through $l$ steps.
The binomial tail bounds the reciprocal contribution by
$O(m2^{-c_1m}/u)$ for some $c_1>0$. Sum over $u$ using
$$
 F_{j-r-i}(y)\ll P_{j-r-i}(y)
 \le w_{r+i}^{-\epsilon}P_j(y)\le 2^{o(m)}P_j(y).
$$
There are $O(m^2)$ choices of $(b,i)$. This case costs an
exponentially small multiple of $P_j$ per octave, proving (4)
on summation.

## 5. Removing the omitted starts

For any $r\ge1$ and $z\le X$, even without strictness, the sum
of $|D(u)|$ over $u>X$ with $S^r u=z$ is bounded by
$$
 \frac7z\sqrt{\frac zX}
 \left(\frac{4(1+\sqrt2)}{\sqrt3}\right)^r.                   \tag{5}
$$
Indeed for a gap word of duration $l$ there is at most one start
and $3^ru\le2^lz\le4^ru$. Use $1/u\le4^r2^{-l}/z$,
$2^{-l}\le2^{-l/2}\sqrt{z/(3^rX)}$ and sum over all positive
gaps. For $r=0$ the omitted sum is zero if $z\le X$.

Cut the omitted terms of $B_j(y;\infty)$ at the first tilted
minimum. For $r>r_0$ sum each strict column before taking absolute
values. The cost is bounded by
$$
 \sum_{r_0<r\le j} E_r F_{j-r}(y)
 \ll P_j(y)\sum_{r>r_0} E_rw_r^{-\epsilon}
$$
by (2) and (3). Fix $r_0$ so the last bound is a sufficiently
small fraction of $(1-\lambda)P_j$. For $r\le r_0$ and $z>R$
use (1) and (4), allowing $D(z)=-1/z$ for nonunits at $r=0$.
Take $R=C_1x^{1/\gamma}$ with $C_1$ sufficiently large. This
costs another small fraction since $P_j\gg1/x$. For $z\le R$
take $X\ge C_2R$ with $C_2$ sufficiently large. Now (5), (2)
and (3) bound the remainder by $O_{r_0}(\sqrt{R/X}\,P_j)$.
Thus (3) gives the desired lower bound simultaneously for all
these cutoffs, with $1/\gamma<a$.

For fixed $x$ each of the finitely many scores
$w_d^\epsilon P_{n-d}(S^nx)$ for $d\le H(x)$ converges.
In the cut expansion in §2 the coefficient for each $(r,z)$
is fixed. The condition $z\in G_{n-d-r}$ decreases and equality
$S^{n-d-r}z=S^nx$ persists after it first holds. Use the octave
bound and summability of $w$ for uniform tails. Choose a maximizer
of the limiting scores. The limiting maximum is positive, so
for all sufficiently large $n$ this score is within a factor
$1+\eta$ of the maximum, with $(1+\eta)\lambda<1$. The proof
from (3) onward works with $1+\eta$ multiplying the earlier
depth bounds and $\lambda$. This proves the common lag assertion.

## 6. One finite row

Discarding gaps $g>G$ in $D$ costs at most $6\cdot2^{-G}/u$
at each site, hence $6(1+\ln X)2^{-G}$ over starts through $X$.
After each odd return the total positive part above one cannot
increase. Indeed the positive part of a sum is at most the sum
of positive parts and site one maps to itself.

Take $X=B^a$ and $G=4\lceil\log B\rceil$. For all sufficiently
large integers $B$ the exponent slack in §5 gives $C_1 C_2
x^{1/\gamma}\le X$ for every unit $x\le B$. If $S^{N+H(B)}x>1$,
apply the result at $n=N+H(B)$ with $N\ge1$. The selected
$j=n-d$ is at least $N$, so the total positive part at date
$N$ is at least $c/B-O(B^{-4}\log B)>B^{-2}$. Conversely all
entries above one vanish once all the odd starts through $X$
reach one. Every positive integer has an odd part and its next
odd return is a unit. Thus passing the test for unbounded $B$
is equivalent to full convergence.

## 7. Uniform approximation in higher norms

For fixed $j$ group the starts in $X<u\le Y$ with $X\le Y\le2X$
at their targets $y=S^ju$. Allow the phases of
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]].
Write $b_j(u)=3^j u/(2^{H_j(u)}S^ju)$ and
$$
 D_t(u)=\sum_{Sv=u}b_1(v)^{it}/v-1/u .
$$
For $|t|\le T_0$ this equals
$\sigma(u)/u+O((1+T_0)/u^2)$ by $b_1(v)=(1+1/(3v))^{-1}$
and the gap formula. At a cut after $r$ odd steps,
$b_j(u)=b_r(u)b_{j-r}(z)$ and $b_r(u)=1-U/z$.
The signed strict column estimate for $E_r$ in §1 therefore
still holds with a factor $O(1+T_0)$ for weights
$b_r(u)^{it}D_t(u)$. The test $f_z(U)(1-U/z)^{it}$ on the
strict support admits the same constant extension with BV
norm $O((1+T_0)/z)$. For (5) absolute values suffice unchanged.

For each target take the supremum of the absolute grouped sum over
these $Y,t$. Its first norm is $O(1)$ by $|D_t(u)|\le7/u$.
Its supremum norm is $O_A((1+T_0)(1+\log X)^{-A})$ for
every $A>0$. In fact for $r>(\log X)/16$ use two strict tail
bounds and the bounded $F_{j-r}$ from §2. For smaller $r$
and $z>\sqrt X$ use the octave tail from §2, including nonunits
at $r=0$. For $z\le\sqrt X$ use (5) twice. The base there is
less than eight, so summation over $r\le(\log X)/16$ costs
$O(X^{-1/16})$ by the bound on $F_{j-r}$.

Interpolate the first and supremum norms for any $1<p\le\infty$,
increasing $A$, and sum on the octaves starting at $2^i X$
for $i\ge0$. Any omitted tail $u>Y\ge X$ uses at most one
partial octave and all subsequent full octaves. The partial
octave is a difference of two intervals of the form used above. The series at
each target is absolutely convergent by $Lh\le6h$. This proves
the maximal bound, uniformly even in $j$. At infinite cutoff the
twisted sum is the difference in L14170 by multiplicativity of
$b_j$. Thus the same limiting norms above one hold for every
cutoff tending to infinity, locally uniformly in $t$.
