---
name: theory/models_computation/tao_power_rate/L14304_shifted_parity_profile/_proof
desc: |
  Split off q bits and complete the count independently.
  At the top of a long triangle the last bit gives a difference
  of adjacent binomial probabilities.
tags: []
sources:
  - "u/fourier_wren and u/lyapunov_weaver, rStation 95, version 2, Theorem 1.1 and section 2"
  - "Tao (2022), Almost all orbits of the Collatz map attain almost bounded values, section 7"
created: 2026-12-23T00:06:34Z
updated: 2026-12-23T00:06:34Z
---

# theory/models_computation/tao_power_rate/L14304_shifted_parity_profile/_proof

***

For [[theory/models_computation/tao_power_rate/L14304_shifted_parity_profile/_index|L14304]]
We give the argument with the equation names of
`paper/parts/p02_two_starts/late_parities.tex`.
Use the walk, the triangle crossing bound and the count estimate
in the proof of
[[theory/models_computation/tao_power_rate/L14176_dyadic_characters_after_iteration/_proof|L14176]].
Write $e(x)=\exp(2\pi i x)$. Negative powers of three in a dyadic
character always use modular inverses.

## A split at the multiplier

Let $z_i$ be fair independent bits, $S_i$ their partial sums and
$S_0=0$. Fix any nonnegative $v\in\{q-2,q-1,q\}$ and put
$$
 \Phi_{m,t}=\prod_{i=1}^t e(c3^{m+S_{i-1}}z_i/2^{v+1+i}),
 \qquad P_m=A_v(c3^m).
$$
Split the reversed word of `late_parities_character_sum` after
$v$ bits. At suffix count $k-m$ the prefix coefficient is $P_m$.
Thus with $L=n-v$,
$$
 A_n(c3^k)=\sum_m P_m
  \mathbb E[\mathbf1_{\{S_L=k-m\}}\Phi_{m,L}].
$$

For fixed $m$ and $w\ge0$ the sum of absolute values of the suffix expectations
over counts $j$ with $-w\le m+j\le L/\theta+w$ is
$O_p(((1+w)/(1+|m|))^p)$ for every $p>0$. Here are the stopping
details. Begin the pair walk at $(m,v+3)$ with frequency $c$.
The restriction $E$ on the total is determined by pair sums and
the unpaired last bit if present. Thus the absolute sum is at most
$(\mathbb E[\mathbf1_E\beta^{W_T}])^{1/2}$ for $T=\lfloor L/2\rfloor$,
$W$ counting white visits and $\beta=(1+\cos^2(\pi/16))/2$.

Use the infinite triangle with $b=0$, $D=4+\log_2 |c|$. Skip
the first two pairs so the height $\ell$ is at least $D$ and the
distance $d=\max(0,-\theta m',D+\theta m'-\ell)$ at the new
point is $\theta|m|+O(1)$. For $L<4$ the count restriction gives
the estimate directly. At large $d$ use `late_parities_block`
with $V=(1+d)^{-4p}$. The infinite top gives $J\le d/2+1+P$
for block length $J$ with fixed extension $P$. In short blocks
$J\le\lambda d$ use $\beta(1-4\lambda)^{-4p}<1$. In long blocks
choose the crossing expectation below $10^{-4p}/2$ and use
$d_J\ge d/10$ except with probability exponentially small in $d$,
as in that proof. Hence the expected product of $V$ and the
white-visit weight does not increase.

Stop at small distance or just before a block would pass $T$.
At this stopping time $\tau$,
$\mathbb E[\beta^{W_\tau}V(d_\tau)]\ll_p(1+|m|)^{-4p}$.
In the second case put $r=L-2\tau$, $Z=S_L-S_{2\tau}$.
Then $r-2-2P\le d_\tau$ and on $E$
$$
 d_\tau\le\theta w+2+\max(\theta Z,r-\theta Z).
$$
For $|Z-r/2|\le r/20$ the maximum is below $0.88r$ if $r>0$.
Otherwise sum the binomial tails over deterministic lengths $r$
using $d_\tau\ll1+w+r$. Thus
$\mathbb E[\mathbf1_E/V(d_\tau)]\ll_p(1+w)^{4p}$.
Cauchy–Schwarz proves the assertion.

## Complete the suffix count

At $t_m=400(1+|m|)$ take $D_{m,t}=\Phi_{m,t}$, and subsequently
$D_{m,t}=\Phi_{m,t}-\Phi_{m,t-1}$. Put
$d_{m,t,j}=\mathbb E[\mathbf1_{\{S_t=j\}}D_{m,t}]$.
For every $B\ge0$,
$$
 \sum_m\sum_{t\ge t_m}\sum_j(1+t)^B |d_{m,t,j}|\ll_B1.
$$
At $t_m$ use the preceding estimate with $w=0$ and binomial tails.
Thereafter the probability of a negative last exponent is
exponentially small. For nonnegative exponents the half-power
bound on $|e(x)-1|$ bounds the contribution to
$\mathbb E|D_{m,t}|$ by
$O(3^{m/2}((1+\sqrt3)/(2\sqrt2))^{t-1})$, exponentially small
even for $m=t/400$ since $|c|/2^v\le2$.

Take $v=q$, $L=N$. First use $P_m\ll1/\sqrt q$ from L14176.
Offsets with $t_m>N$ and possible counts have $|m|\asymp N$.
Apply the suffix estimate with $w=(k-N/\theta)_+$ and
$p>(B+2)/\min(1,\eta)$, allowing also a loss of $1+N$.
For the rest telescope and complete the count independently to get
$$
 \sum_m P_m\sum_{t_m\le t\le N}\sum_j d_{m,t,j}b_{N-t}(k-m-j).
$$
Discard $t>N^{1/4}$ by the moment estimate. At $|x|=|k-N/2|\le N^{3/4}$
put $u=m+j$. The logarithm of the ratio of the remaining mass to
$b_N(k)$ is
$$
 u\ln(2k/N)+(t-u)\ln(2(N-k)/N)+O(t^2/N)
$$
by factorial cancellation, including negative $u$. This is bounded
and gives relative error $O((t|x|+t^2)/N)$. Outside this range both
masses are exponentially small in $\sqrt N$. Summation gives the
claimed estimate with $1/\sqrt q$ in place of $1/q$ and constant
$\sum_m P_m\sum_{t,j} d_{m,t,j}$. At fixed $c$ and $k=\lfloor n/2\rfloor$,
$b_N(k)/b_n(k)\to1$, so this constant is $G_c$. The same limit
argument at fixed $c$ works with every allowed $v$.

## Gain the other half power

For arbitrary odd dyadic unit $h$ consider $A_n(h)$. Restrict
the count to $|s-n/2|\le Z=n^{3/5}$ at exponentially small
cost. By `late_cancelling_bit`, either $A_n(h)=O(n^{-3})$ or
there is a height $n^{2/3}\le\ell\le n^{3/4}$ and a triangle
with
$$
 |a-n/2|\le Z+2\ell,\quad |u|\le2^\ell,\quad (u,6)=1,
 \quad W=\nu_2(h-3^a u)\ge20000\ell.
$$
Indeed a black point of such a triangle gives $a=-b$. In its
absence, disjoint height intervals $[R,80000R)$ in this band
have bounded conditional expected weight as small as desired.
A long crossing starting below $2R$ fits, and otherwise bounded
black runs below $2R$ force many white points. Iterating over
$\gg\ln n$ intervals saves four powers per count as in L14176.

If $W\le n$, restore the full count sum and split after $W$ bits. At suffix count $t$ within
$Z$ of $(n-W)/2$ put $j=a-t$. Then $|j-W/2|\le4W/20000$
and $|u3^j|\le2^{0.9W}$. The last prefix bit sees half a turn
from $2^W$ times an odd unit, so
$$
 2A_W(h3^{-t})=A_{W-1}(u3^j)
  -e(u3^{j-1}/2^{W+1})A_{W-1}(u3^{j-1}).
$$
Apply the weaker estimate already proved. Both indices lie
between zero and $(W-1-q(u))/\theta$. Adjacent binomial masses
differ by $O(1/W)$, and a mass times one plus the distance to
its mean is bounded by Stirling. Thus this prefix is $O(1/W)$.
In the suffix, dropping the ordinary phase of $u3^j$ costs
$O(n2^{-W/10})$ in total. Sum over disjoint count events
before using $\mathbb E3^{S_i}=2^i$.
The remaining count terms have absolute sum $O((1+n-W)^{-1/2})$
by the proof of L14176 for the unit $(h-3^a u)/2^W$. This gives
$$
 |A_n(h)|\ll1/(W\sqrt{1+n-W}).
$$

Return to $v=q$. For $|m|\le q^{3/5}$, $h=c3^m$ and $n=q$
any such triangle has $a-m=q/2+o(q)$, whence
$0<|c-u3^{a-m}|<2^q$ for large $q$. Thus $W<q$.
Splitting at $W=q/2$ gives $P_m\ll1/q$. Outside this range
use $P_m\ll1/\sqrt q$, giving $|P_m|\ll(1+|m|)/q$ for all $m$.
The extra moment and tail loss above suffice to repeat the
argument with the improved factor. Take $B>3/2+2K^2$ for the
normalized estimate by Stirling.
