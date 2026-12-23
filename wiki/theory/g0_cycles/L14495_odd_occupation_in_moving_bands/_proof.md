---
name: theory/g0_cycles/L14495_odd_occupation_in_moving_bands/_proof
desc: |
  Record both upward and downward excursions. A common phase cell
  lets each origin choose its own band. On cycles, compare sums of
  the resulting words with moments on the reduced grid.
tags: []
sources: []
created: 2026-12-23T07:34:29Z
updated: 2026-12-23T07:34:29Z
---

# theory/g0_cycles/L14495_odd_occupation_in_moving_bands/_proof

[[theory/g0_cycles/L14495_odd_occupation_in_moving_bands/_index|..]]

We prove the [claim](_index.md) by adapting the
[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_proof|two counts in L14196]].
Sections 1, 2, 5 and 6 suffice for distinct sites. Sections 3
and 4 use (1) and (2) of the claim for the periodic case.

## 1. One band per exceptional origin

Use binary logarithms. Fix a row $(R,w,u)$. Write
$$
 \lambda=\log 3,\quad c=2-\lambda,\quad D=\log(R/2),\quad
 N=n+m,\quad L=N+m+1
$$
with $d,\zeta,n,m$ as on the card. Call an origin $i$ **bad**
if its $N+1$ sites are available and there is some $X_i\in[M,M^d]$
such that $y_i\in[X_i,RX_i]$ but fewer than $m$ of
$y_i,\ldots,y_{i+N}$ lie outside that band. Fix any one such
witness at each bad origin. The number outside is strictly
less than $un$, even with rounding. Choose $r\in[n,N]$ with
$y_{i+r}$ inside, possible since there are $m+1$ sites in that
range. We will count the union over all witnesses directly.

At a bad origin use a representation
$$
 \log(y_{i+t}/X_i)=z_i+t\omega-H_{it}+\eta_{it}
 \qquad (0\le t\le N).
$$
Here $H_{it}$ is integral with $H_{i,t+1}-H_{it}=g(y_{i+t})$
for $t<N$. The slope $\lambda\le\omega\le\lambda+O(1/M)$
is common and $|\eta_{it}|=o(\delta)$ uniformly for some common
$\delta\to0^+$. The $z_i$ range over one interval of length
$O(\log M)$ whose location is arbitrary. For the first count take
$$
 z_i=\log(y_i/X_i),\quad \omega=\lambda,\quad
 H_{it}=\sum_{j=i}^{i+t-1}g(y_j),\quad \delta=M^{-1/2}.
$$
Indeed $0\le z_i\le\log R$ and
$$
 0\le\eta_{it}=\sum_{j=i}^{i+t-1}\log(1+1/(3y_j))
 \le N/(3M\ln 2)=o(\delta).
$$

Suppress $i$ in the following definitions within a window.
$$
 \begin{aligned}
 p_t&=\lfloor z_i+t\omega+\delta\rfloor,&
 \theta_t&=z_i+t\omega+\delta-p_t,\\
 A_t&=2^{1+H_{it}-p_t},&
 Y_t&=A_t y_{i+t}=X_i2^{1+\theta_t-\delta+\eta_{it}} .
 \end{aligned}
$$
We have $(2-o(1))X_i\le Y_t<4X_i$. At an inside site
$1/2<A_t<4$ since $R<3$. Thus $A_t$ is one or two and $Y_t$
is an integer. Call $t$ eligible if $\theta_t\le D+2\delta$.
An inside site with $A_t=1$ is eligible because $Y_t\le RX_i$.
Put $f_t=p_{t+1}-p_t\in\{1,2\}$. The odd step and the definition
of $n$ give
$$
 2^{f_t}Y_{t+1}=3Y_t+A_t,\qquad
 2^{p_r-p_0}\ge 3^r/2\ge (1024M)^d/2\ge512M^d.               \tag{3}
$$
The last comparison controls all possible witnesses together.

Record $r$ and the cell of $z_i$ fixing all the **absolute**
floors $p_t$ and eligibility decisions through date $N$.
Each date contributes $O(1+\log M)$ cuts on the allowed interval.
Include cut points as separate cells. There are $O(N^3)$
choices including $r$, since $N$ has order $\log M$.
Also record the outside positions before $r$ and the exact
factors $A_t$ there.

For a maximal run of $\ell$ consecutive outside sites, the integer
$b_t=1-\log A_t$ can have either sign. Its increase in one
step is $f_{t-1}-g(y_{i+t-1})\le1$. Both neighbors of the run
are inside because dates $0,r$ are inside. Hence the preceding
value is at most one and the last value in the run is at least
$-1$. For coding only, reset the preceding value to one.
The $\ell$ integers $1+b_{t-1}-b_t$ are then nonnegative and
recover the run. They sum to $\ell+1-b_{\rm last}\le\ell+2$.
The number of lists is at most
$$
 \binom{2\ell+2}{\ell}\le4^\ell .
$$
There is equality in the last comparison at $\ell=1$, and
the ratio at successive lengths is
$(2\ell+4)(2\ell+3)/((\ell+1)(\ell+3))\le4$.
This allows a run to visit both sides of the band.

With $H_2(u)=-u\log u-(1-u)\log(1-u)$ put
$$
 a_*=\frac{d(1+u)}{\lambda},\qquad
 b=\zeta+a_*(H_2(u)+2u).
$$
The mask is a subset of $N$ dates of size at most $uN$.
Under independent inclusion with probability $u<1/2$ each
such subset has mass at least $2^{-NH_2(u)}$. Therefore
the record count is at most
$$
 O(N^3)2^{N(H_2(u)+2u)}=M^{b-\zeta+o(1)},                    \tag{4}
$$
using $N=a_*\log M+O(1)$. The record does not include $X_i$.

## 2. Counting distinct starting integers

The number of eligible dates among $0\le t<r$ is $(D+o(1))r$,
uniformly in the phase and $n\le r\le N$, for either use of
Section 1. In fact any arc has frequency equal to its length
up to $o(1)$. For rotation by $\lambda$, choose a reduced
$p/\ell$ with $|\lambda-p/\ell|<1/\ell^2$. Arbitrarily large
such denominators exist by irrationality and the pigeonhole
principle. In each block of $\ell$ dates the phases differ
from a translated $\ell$-grid by at most $1/\ell$ termwise.
The frequency error is $O(1/\ell+\ell/r)$ including the last
partial block. Changing the slope to $\omega$ moves each phase
by $O(N/M)$ on the circle. Enlarge and shrink the arc by that
amount, let $M$ grow and then let $\ell$ grow.

Replace each outside $A_t$ by two. Before $r$ the modified
factor is two on every ineligible date. On eligible dates
record the modified factor minus one as a bit. Together with
the record of Section 1, these bits recover every true $A_t$
before $r$. For two origins with identical data, subtracting
(3) gives
$$
 2^{p_r-p_0}\Delta Y_r=3^r\Delta Y_0 .
$$
Only the two ends need to be integral, and they are. Thus
$2^{p_r-p_0}$ divides $\Delta Y_0$. Both initial values are
positive and below $4M^d$, so (3) forces equality. The odd
part of the common initial value is the starting integer.

By (4) the number of distinct bad starting integers is at most
$$
 M^{B_1-\zeta+o(1)},\qquad B_1=a_*D+b<0.3131 .                \tag{5}
$$
The finite inequalities are in Section 6. This count uses
only the lower bound $M$ throughout each tested window.
It applies to distinct origins even when their later sites
repeat. For $K\ge M^{0.3131}$ it gives $o(KM^{-\zeta})$ bad
dates among origins with distinct starting integers.

## 3. A common grid for periodic origins

Assume (1) and (2). On a cycle of least odd period $P$ with
every site at least $M$, put $G_t=\sum_{j=0}^{t-1}g(y_j)$
using periodic continuation. Write $\omega=G_P/P=a/q$ in
lowest terms. Multiplication around a lap gives
$$
 0<\omega-\lambda
 =P^{-1}\sum_{j<P}\log(1+1/(3y_j))\le1/(3M\ln 2).
$$
By irrationality $q\to\infty$ as $M\to\infty$. Eventually
$a\le2q$, so (1) gives
$$
 (2q)^{-4.1263051}\le a\ln 2-q\ln 3\le q/(3M),
 \qquad M\ll q^{5.13}.                                       \tag{6}
$$
In particular $N=o(q)$. The floor $M$ need not be attained.

Suppose along a sequence $M\to\infty$ a block of $q$ sites
contains at least $qM^{-\zeta}$ bad origins. Rotate each
cycle to put this block at $0\le i<q$. The sites are distinct
since $q\mid P$. By (5), $q\le M^{B_1+o(1)}=o(M)$. Pass to
a subsequence with
$$
 s=\lim \frac{\log q}{\log M},\qquad 1/5.13\le s\le B_1.      \tag{7}
$$
The ranks $j_i=ia\bmod q$ in $[0,q)$ form a permutation.
Repeat Section 1 with the common slope $\omega$ and
$$
 \begin{aligned}
 z_i&=\log(y_0/X_i)+j_i/q,&
 H_{it}&=G_{i+t}-\lfloor i\omega\rfloor,\\
 \eta_{it}&=\sum_{j<i+t}\big(\log(1+1/(3y_j))-(\omega-\lambda)\big),&
 \delta&=\sqrt{q/M}.
 \end{aligned}
$$
The error is $O((q+N)/M)=o(\delta)$ even across the end of
the block. The phases $z_i$ lie between $\log(y_0/M^d)$ and
$\log(y_0/M)+1$, an interval of length $1+(d-1)\log M$.
Thus (4) still applies with different $X_i$.

By (4) some record contains $J\ge qM^{-b-o(1)}$ bad origins.
On that record $p_0$ is fixed. The common scale
$V=2^{1-p_0}y_0$ therefore satisfies
$$
 Y_0=V2^{j_i/q+\eta_{i0}}=V2^{j_i/q}+O(Vq/M).                 \tag{8}
$$
In particular $X_i$ has canceled. Recording only the fractional
phase would lose this common scale.

The eligible dates have runs of length at most two. Indeed
$c<D<\lambda-1<2c$ by Section 6. To stay eligible for another
date requires a wrap with $f_t=2$, since $\omega-1>D+2\delta$
eventually. A pair starts exactly for
$\theta_t\in[2-\omega,D+2\delta]$. Its second phase is
$\theta_t-(2-\omega)<2-\omega$, precluding another wrap.
The arc estimate in Section 2 gives $(D-c+o(1))r$ disjoint
pairs and $(2c-D+o(1))r$ remaining singles before $r$, allowing
a bounded error at the ends.

Use the bits of Section 2, keeping singles and replacing each
pair $(x,y)$ by $3x+4y$. Consider two ordered $h$-tuples of
origins in the record, allowing repetitions, with $h=6$ or
$10$. If the two sums of words agree coordinate by coordinate,
so do the corresponding sums of additive terms in the recurrence
taken one single, pair or ineligible date at a time. Indeed
outside factors have identical corrections on each side and
at a pair (3) gives
$$
 2^{f_t+f_{t+1}}Y_{t+2}=9Y_t+3A_t+4A_{t+1}.
$$
The differences of sums satisfy
$2^{p_r-p_0}\Delta Y_r=3^r\Delta Y_0$ with both ends integral
and $|\Delta Y_0|<4hM^d$. Again (3) gives $\Delta Y_0=0$.
Dividing (8) by $V$ shows that the signed sum of the $2^{j_i/q}$
has magnitude at most $C_hq/M$ for a fixed $C_h>0$.

## 4. Comparing the number of equal sums

Choose a uniform origin from the record and let $W$ be its
encoded word. In a coordinate with alphabet of maximum $B$
choose a symmetric probability polynomial
$P(Z)=\sum_x \sigma_x Z^x$ with $\sigma_x=\sigma_{B-x}>0$
on the alphabet. Set
$$
 g_x=[Z^{hB-x}]P^{2h-1},\qquad E=[Z^{hB}]P^{2h},\qquad
 p=\frac{(\min_x g_x)^{2h}}{E^{2h-1}} .
$$
For independent draws with replacement, two $h$-tuples have
equal word sums with probability at least the product of
these $p$ over the coordinates.

To prove it, put $e(t)=\exp(2\pi\mathrm i t)$ and index
coordinates by $j$, with alphabet maxima $B^{(j)}$.
On the unit cube set
$$
 F(\theta)=\mathbb E\,e\left(\sum_j\theta_j(W_j-B^{(j)}/2)\right),
 \qquad \psi_j(t)=\sum_x\sigma_{j,x} e(t(x-B^{(j)}/2)).
$$
Symmetry makes each $\psi_j$ real. Expanding the integral
below selects the coefficient at $hB^{(j)}$ in each coordinate,
since the $2h$ centers sum to an integer. Hölder gives
$$
 \prod_j\min_x g_{j,x}\le
 \mathbb E\prod_j g_{j,W_j}=\int F\prod_j\psi_j^{2h-1}
 \le \left(\int |F|^{2h}\right)^{1/(2h)}
        \prod_j E_j^{(2h-1)/(2h)} .
$$
Here $\int_0^1|\psi_j|^{2h}=E_j$. The integral of $|F|^{2h}$
is the collision probability by orthogonality, proving the
bound without any independence among coordinates of $W$.

Take the fair law on a single bit, giving $p=\binom{2h}h/4^h$.
For a pair use probabilities $(v,1/2-v,1/2-v,v)$ in order on
$0,3,4,7$. Section 6 gives strict upper bounds $d_h,\ell_h$
on $-\log p$ for a single and a pair. With
$K_h=(2c-D)d_h+(D-c)\ell_h$ the count of ordered collisions
is at least $J^{2h}2^{-r(K_h+o(1))}$.

For $(k,h)=(3,6),(4,10)$ put $T=\min(q^k,M/(2C_hq))$.
At a signed grid sum $x$ the weight
$$
 \left(\frac{\sin(\pi Tx)}{\pi Tx}\right)^2
 =\frac1T\int_{-T}^T(1-|t|/T)e(tx)\,dt
$$
is nonnegative, equals one at zero and is at least $4/\pi^2$
when $|x|\le1/(2T)$. Every collision counted above has this
property. Distinct ordered tuples of origins give distinct
ordered tuples of ranks. Summing over the full $q^{2h}$ tuples
and applying (2) gives
$$
 J^{2h}2^{-r(K_h+o(1))}
 \ll \frac{q^{2h}}{T}\int_{-T}^T(1-|t|/T)|\Phi_q(t)|^{2h}\,dt
 \ll_\epsilon q^{2h+\epsilon}/T .
$$
Use $J\ge qM^{-b-o(1)}$, $r\le a_*\log M+O(1)$ and (7).
Take logarithms divided by $\log M$, then the limit at fixed
$\epsilon$, then $\epsilon\downarrow0$. We obtain
$$
 \min(ks,1-s)\le B_h,\qquad B_h=a_*K_h+2hb .
$$
Section 6 gives $B_1+B_6<1$, so $1-s>B_6$ and $3s\le B_6$.
Then $B_6/3+B_{10}<1$ forces $4s\le B_{10}<4/5.13$,
contradicting (7). Thus each circular $q$-block has
$O(qM^{-\zeta})$ bad origins, uniformly.

## 5. From origins to windows and whole segments

For a finite segment with a repeat, split it at the first entry
into its cycle. The part before entry has distinct sites, so
(5) applies even to origins whose windows cross the split.
The repeat ensures that a whole lap lies in the segment. Thus
every site in the periodic continuation is at least $M$ and
$q\le P\le K$. Cover the periodic part by at most $\lceil K/q\rceil$
blocks of $q$ dates, extending the last block if necessary.
Section 4 charges $O(qM^{-\zeta})$ bad origins even for that
last partial block. Since $\lceil K/q\rceil q\le2K$, at most
$O(KM^{-\zeta})$ origins are bad overall. Count only windows
contained in the segment. For distinct sites (5) alone gives
this conclusion. In the circular case it holds for $K=q$ by
Section 4, and for the next block as well.

Now consider a length $L$ window with at most $wL$ sites
outside **some** allowed band. In its first $m+1$ positions
there are at least
$$
 m+1-wL=\big(u-w(1+2u)\big)n+O(1)\gg n
$$
inside sites by Section 6. Each begins a full $N+1$ window
within the given window, with at most $wL<un$ sites outside.
All these origins are bad for the same witness. Each bad
origin can occur in the first $m+1$ positions of at most
$m+1=O(n)$ windows, irrespective of their witnesses. In the
circular case two consecutive blocks cover all these origins
since $m=o(q)$. Counting the incidences in both directions
leaves $O(KM^{-\zeta})$ failing windows. Taking the union over
the six rows preserves the bound.

Finally fix a band and scan the $K$ sites from the left.
While at least $N+1$ sites remain, take $N+1$ sites if the
current site is inside and its origin is not bad. Otherwise
take a single site. Each long piece has at least $m$ outside
sites and each outside singleton contributes fully. The bad
singletons and the final remainder cost $O(KM^{-\zeta})+N$
sites. The outside fraction is therefore at least
$$
 \frac m{N+1}\left(1-O(M^{-\zeta})-\frac NK\right)
 \longrightarrow \frac{u}{1+u}>w .
$$
Here $N=o(K)$ in both the finite and circular cases. This
proves the strict bound for all sufficiently large $M$.

## 6. Finite inequalities

The rows on the card have $c<D<\lambda-1<2c$. In row order
the integers $10^{14}(u-w(1+2u))$ are
$$
 1999796,\quad 99490000,\quad 497900000,\quad
 491800000,\quad 467600000,\quad 49900000 .
$$

Use the following pair laws and cost bounds.

| $h$ | $v$ | $\lfloor10^{16}p\rfloor$ for pairs | $d_h$ | $\ell_h$ |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 0.273878913122 | 522877515808180 | 2.148251 | 4.257384 |
| 10 | 0.316544728232 | 346526932046784 | 2.504739 | 4.850889 |

Here is a rational way to reproduce all the comparisons.
For pairs raise $10^{12}P$ to powers $2h-1$ and $2h$ and
extract the four coefficients at $7h-x$ and the one at $7h$,
respectively. The scaling cancels in $p$. Divide $10^{16}$
by the displayed floors to bound $1/p$ above. For logarithms
remove powers of two until $1\le x\le2$, set $t=(x-1)/(x+1)$
and use
$$
 0\le\ln x-2\sum_{j=0}^{19}\frac{t^{2j+1}}{2j+1}
 \le\frac{2t^{41}}{41(1-t^2)} .
$$
This follows by summing the geometric majorant of the tail.
Divide outwards by the bounds for $\ln 2$ and use
$H_2(u)\le u(\log(1/u)+1/\ln 2)$. With $d$ temporarily set
to one the resulting strict upper bounds in millionths are

| $R$ | $10^6 B_1$ | $10^6 B_6$ | $10^6 B_{10}$ |
| ---: | ---: | ---: | ---: |
| 2.821 | 313089 | 670747 | 776364 |
| 2.800 | 306858 | 663091 | 771537 |
| 2.780 | 300883 | 655772 | 766951 |
| 2.760 | 295266 | 653091 | 770135 |
| 2.720 | 283761 | 645946 | 773703 |
| 2.680 | 271091 | 627085 | 758013 |

The [[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence/_index|arithmetic check for L14196]]
replays these unscaled bounds and the coefficient floors.
For the present $d=50001/50000$, all terms scale by $d$
except the fixed positive multiples of $\zeta$. Therefore
componentwise
$$
 10^6(B_1,B_6,B_{10})
 <d(313089,670747,776364)<(313096,670761,776380).
$$
Calling the last three integers $U_1,U_6,U_{10}$, we have
$U_1<313100$, $U_1+U_6=983857<10^6$,
$U_6+3U_{10}=2999901<3\cdot10^6$ and
$400\cdot10^6-513U_{10}=1717060>0$. These give (5) and
all three strict comparisons in Section 4.
