---
name: theory/models_computation/tao_power_rate/L14527_longest_delay_on_first_arrivals/_proof
desc: |
  Find binary blocks that force a long path from the least
  ancestor. For the upper bound count the possible tilted
  minima before a visit to the union of the ancestors' paths.
  A bound at each strict arrival duration allows both counts
  to be prescribed.
tags: []
sources: []
created: 2026-12-24T03:51:09Z
updated: 2026-12-24T03:51:09Z
---

# theory/models_computation/tao_power_rate/L14527_longest_delay_on_first_arrivals/_proof

***

Use the [notation of L14527](_index.md). We prove the upper
bound for $D_+$ on all sites and the lower bound for $D_-$ on
odd sites. The first-visit laws of L14199 and L14169 let us
work throughout with a prescribed central duration. L14061
supplies the words for the lower bound. L14423 proof (6) bounds
the mass of strict prefixes for the upper bound.

## 1. Conditioning on the duration

Let $F(h,n)$ sum $1/x$ over all positive starts first visiting
$u$ after $h$ steps with $n$ odd departures. Let $\lambda_u$
be the natural density of visitors to $u$. It is positive by
[[theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers/_proof|L14524, proof (5)]]
since $u$ is prime to six. Put $c=\ln(4/3)/2$. The odd part
of the sum, for $h\ge1$, is
$$
       W(h,n)=F(h,n)-\tfrac12 F(h-1,n)
$$
since an even start first halves and $u$ is odd. For
$s=(h-2n)/\sqrt{2n}$ with $|s|\le K$, uniformly,
$$
       W(h,n)=\frac{c\lambda_u}{\sqrt{4\pi n}}
                         \big(e^{-s^2/2}+o(1)\big).              \tag{2}
$$
Indeed apply
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (2)]]
to the singleton $\{u\}$, with zero quotas outside its octave.
With $\gamma=1-\theta/2$, $\sigma=\theta/(2\gamma)$ and
$B=\log u+h-\theta n$ we have
$$
 B/\gamma=2n+O_{u,K}(\sqrt n),\qquad
 \frac{h-t(u)-B/\gamma}{\sigma\sqrt{B/\gamma}}=-s+o(1).
$$
Replacing $h$ by $h-1$ leaves these estimates unchanged.

The odd departures through first arrival are distinct and
greater than one. Indeed a repeat would put the arrival
at least one lap after a previous visit, and departing from
one would confine the path to the cycle through one.
By [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]],
with $D=\lfloor B\rfloor$,
$$
     2^{D-1}<\frac{20}{29}2^B<x\le2^B<2^{D+1},
     \qquad D=(2-\theta)n+O_{u,K}(\sqrt n).                      \tag{3}
$$
Thus the cap $2^n$ is automatic in this band for large $n$.
At a single duration any negligible fraction in reciprocal
weight is also negligible in counting weight.

By [[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169, whole-line limit]],
the unrestricted mass at depth $n$ tends to $c\lambda_u$.
Summing (2) gives this same constant times the standard
normal mass of $[-K,K]$ in the limit. Thus after proving (1)
uniformly in the band, letting $K$ grow proves the two versions
with unrestricted duration, with and without the cap.

## 2. Long paths forced by a binary block

For a finite parity word write $J_i$ for its number of ones
through the first $i$ bits. Call $\theta J_i-i$ its prefix
height. A word of length $m$ fixes one residue of the start
modulo $2^m$. Shifting a lift by $2^m$ shifts the endpoint by
$3^{J_m}$ and flips its parity, proving the assertion inductively.
Thus the endpoint class modulo $3^{J_m}$ is fixed as well.

Use the following part of
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|L14061, “Many words without a large competing gain” and “Removing high competing gains”]].
There is a fixed $d>0$ such that for all large $m$, with
$r=\lceil am\rceil$, at least
$$
                         c_1 2^{(1-\eta)m}m^{-3/2}              \tag{4}
$$
length-$m$ words with $r$ ones pass this exclusion, with
$c_1>0$ absolute. For each $1\le j\le r$ their endpoint class
modulo $3^j$ differs from that of every incoming word with
$j$ ones, all prefix heights at least $-1$ and final height
greater than $d$. This uses the retained words before any
choice of integer lifts in that proof.

Choose a fixed integer $l$ with $(3/2)^l>2^{d+2}$. Use $l$
ones followed by a word from (4), and require one more bit
equal to one. The site $y$ at the end of the first $l+m$
steps is then odd. From the beginning $v$ of the block we
have $y>2^{d+2}v$ since $\theta r-m>0$.

Suppose $v\ge2^{n/5}$ and $m=O(\log n)$. We claim $q(y)>r$.
Otherwise, writing $b=b(y)$, we have $b\le v$ and
$$
                 y+1\le (3/2)^r(b+1)
$$
by bounding each odd step on the shifted coordinate $x+1$.
Thus $b$ is exponentially large. Every site before arrival
from $b$ is at least $b$, by its minimality. On any prefix
of this path the actual gain equals $3^{J_i}2^{-i}$ times
the product of $1+1/(3w)$ over its odd departures $w$.
This product is at most $\exp(r/(3b))=1+o(1)$ regardless
of the duration. All prefix heights are therefore at least
$-1$. Since $y/b>2^{d+2}$ the final height exceeds $d$, and
the odd count is positive. The actual endpoint $y$ contradicts
the exclusion at $j=q(y)$, proving the claim.

Fix $0<A<1/\eta$ and set $m=\lfloor A\log n\rfloor$.
In the first $\lfloor n/10\rfloor$ steps every block begins
above $2^{n/5}$ for large $n$ by (3) and $T^i x\ge2^{-i}x$.
In either full octave in (3), before any arrival restrictions,
those initial bits are independent and fair by parity lifting.
Test disjoint blocks of length $l+m+1$. By (4) the fraction
with no success is at most
$$
                 \exp(-c_2 n2^{-\eta m}m^{-5/2})
$$
for some $c_2>0$. This also bounds the reciprocal mass up to
a constant, even on subsequently restricting the starts.
It is $o(n^{-1/2})$. By (2), with probability tending to one
there is an odd $y$ with $\theta q(y)\ge m$.

## 3. Counting ancestors on two clocks

We give an upper bound on the mass of paths containing a site
of either of two types, for an integer $m$ tending to infinity.
$$
 \begin{aligned}
 {\rm I}:&\quad \max(t(y),\theta q(y))\ge m,\\
 {\rm II}:&\quad \theta q(y)\ge m,\quad
                     t(y)\le(1-\delta)m,\qquad 0<\delta<1.
 \end{aligned}
$$
For one type take all possible $b(y)$ in $[2^k,2^{k+1})$
for sites $y$ on paths through first arrival at $u$. Write
$M$ for the number of distinct such ancestors in this octave.
We have $k\le D$ since $b(y)\le x$. The least contributing
$k$ tends to infinity with $m$, uniformly in the observed
path lengths. For a fixed ancestor every such $y$ must
subsequently visit $u$, allowing time zero. These sites lie
before or at the ancestor's first visit to $u$, or on the
cycle containing $u$ if periodic. This gives a finite list.

Put $r=\min(k,m)$. On the first $r$ steps from any such $b$
we have $J_r(b)\ge ar-O(1)$. If $t(y)\ge r$, all sites up
to that date are at least $b$, and the correction through $r$
is bounded by $\exp(r/(3b))$. If $t(y)<r$, then
$J_r(b)\ge q(y)\ge am$. A word satisfying this lower bound
has probability at least a constant times $2^{-H_2(a)r}$
under independent bits of bias $a>1/2$. Each word has $2^{k-r}$
lifts in the octave. Consequently
$$
                  M\ll 2^{k-\lambda r},                         \tag{5}
$$
where $\lambda=\eta$ in type I or when $k<m$.

In type II and $k\ge m$ one may take
$\lambda=\eta+\xi$ for some $\xi=\xi(\delta)>0$ with
$\lambda<1$. Indeed $J_t-at\ge a\delta m$ at $t=t(y)\le m$.
Under the same biased bits this event costs exponentially
little. For small fixed $s>0$ the moment of
$\exp(s(J_t-at))$ is at most $\exp(C s^2m)$ by independence
and the centered one-bit Taylor expansion. Take $Cs<a\delta/2$
and sum the exponential bound over $t\le m$. This saves
$2^{-\xi m}$ in the word count after decreasing $\xi$.

## 4. Reaching the union of the ancestors' paths

Let $G$ be the union of the $M$ forward paths for one octave.
At most $M$ sites have two immediate parents in $G$. A newly
adjoined path creates at most one such merger, when it first
meets the existing union or first repeats. Therefore for
every finite $F\subset G$ and $j\ge0$,
$$
                         |F|\le |T^jF|+jM .                     \tag{6}
$$
Each step loses at most one point per merger.

For a site $y$ of the given type cut the sampled path at the
first minimum of $2^{\tau i}T^i x$ through $y$, with a small
fixed $0<\tau\le1/128$. Write $z$ for the site there. It
satisfies $b(y)\le z\le x$ and $2^{\tau i}T^i z\ge z$ until
it reaches $G$, since $y\in G$. Group $z$ by
$2^s\le z<2^{s+1}$, so $k\le s\le D$.

Choose a fixed
$$
        0<\rho<\min(1-H_2(3/5),1-3\theta/5),
        \qquad B=s-k+\lambda r,\qquad
        j=\min(s,\lceil B/\rho\rceil).
$$
There are $O(2^{s-\rho j})$ possible images at date $j$
of the full octave. Indeed $J_j\ge3j/5-O(1)$ costs at most
this many starts by parity lifting and the biased word
count with bias $3/5$. The remaining images satisfy
$$
                  T^j z\le3^{3j/5}(2^{s+1-j}+1)
$$
by the affine formula, bounding the additive part divided by
$3^{J_j}$ by $\sum_{i<j}2^{i-j}<1$. Since $j\le s$, the
image count follows. If the first visit to $G$ is at or
after $j$, the same formula with $J_j$ in place of $3j/5$
and $T^j z\ge2^{-\tau j}z$ forces $J_j\ge3j/5-O(1)$.

For a first visit to $G$ at $i<j$ the possible sites $T^i z$ number
$O(2^{s-\rho j}+jM)$ by (6) at duration $j-i$. Until that
visit all sites are at least $2^{s-\tau j}$. Thus
$$
 0\le 2^i3^{-J_i}T^i z-z
       \le z\left(\exp(j2^{\tau j-s}/3)-1\right)
       \ll j2^{\tau j}.
$$
For fixed $i,J_i,T^i z$ this bounds the number of possible
integers $z$ by $O((1+j)2^{\tau j})$. Summing and using (5)
gives the following reciprocal bound on the distinct cuts in
this octave for the given $k$,
$$
 \sum_z\frac1z
 \ll (1+j)^4 2^{\tau j}\left(2^{-\rho j}+2^{-B}\right)
 \ll_\epsilon 2^{-\rho s/2}+2^{-(1-\epsilon)B}.                \tag{7}
$$
Here $0<\epsilon<1/2$ is arbitrary, with $\tau$ chosen
sufficiently small depending on $\epsilon,\rho$. For $j=s$
use the first bound on the right for the image term.
Otherwise $\rho j\ge B$, and always $j\le B/\rho+1$.

## 5. Cost per cut at a prescribed duration

For fixed $z$ the remaining duration to the first visit to
$u$ is fixed. Thus the prefix through the cut has a prescribed
duration $R$ and odd count $i$. It is strict, meaning that
$T^v x>2^{\tau(R-v)}z$ for $0\le v<R$. By (3),
$R\ge D-s-2$ since $z\ge 2^{-R}x$.

For positive $z$ let $K_i(R)$ sum $z/x$ over all such
strict prefixes from odd starts, counting the empty path
by $K_0=\delta_0$. With convolution in duration and
$P(g)=2^{-g}$ for $g\ge1$, zero otherwise, put $E_0=K_0$,
$E_i=K_i-K_{i-1}*P$ for $i\ge1$. We use
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|L14423, proof (6)]]
for this fixed tilt, uniformly for even and odd $z$ including
periodic sites,
$$
     K_i=\sum_{v=0}^i E_v*P^{*(i-v)},\qquad
     \sum_{v\ge0,\ d\ge b}|E_v(d)|\ll_\tau(1+b)^{-8}
                         \quad (b\ge0).
$$
For $j\ge1$ and $w\ge j$,
$P^{*j}(w)=2^{-w}\binom{w-1}{j-1}\ll w^{-1/2}$ by the central
binomial bound. At $w<j$ the mass vanishes. For $R>0$ split
the convolution at $d=R/2$. Smaller $d$ give $O_\tau(R^{-1/2})$
including the zero contribution there from $P^{*0}=\delta_0$.
The tail gives $O_\tau((1+R)^{-8})$. Hence the unnormalized
reciprocal mass for each cut is at most
$$
              \frac{K_i(R)}z\ll_\tau
                     \frac1{z\sqrt{1+D-s}}.                     \tag{8}
$$
Even when several sites $y$ give the same cut, the full prefix
sum in (8) suffices once. The continuation from $z$ is fixed.

Divide by (2). For each $k\le s\le D$ multiply (7) by
$O_{u,K,\tau}(\sqrt{n/(1+D-s)})$ and sum. The first terms
give $o(1)$ since there are at most $s+1$ choices of $k$,
the least contributing $k$ diverges, the multiplier is
bounded for $s\le D/2$, and exponential decay absorbs
$O(\sqrt n)$ above $D/2$. For $k<m$ the same argument
works for the second terms since $B\ge\eta s$. For $k\ge m$
the sum over $k$ at fixed $s$ costs
$O_\epsilon(2^{-(1-\epsilon)\lambda m})$ by a geometric series.
The multipliers sum to $O_{u,K,\tau}(n)$ over $s\le D$.
Thus the probability of even one site of the specified type is
$$
        o(1)+O_{u,K,\epsilon,\delta}(n2^{-(1-\epsilon)\lambda m}),
                                                                    \tag{9}
$$
with $\lambda=\eta$ for type I and $\lambda=\eta+\xi$ for
type II. These estimates are uniform in the prescribed band.

## 6. The simultaneous threshold

In type I take $m=\lfloor A\log n\rfloor$ for any $A>1/\eta$
and then take $\epsilon$ small. Equation (9) gives the upper
bound in (1). For type II fix $\delta>0$ small and take
$A<1/\eta$ arbitrarily close to $1/\eta$ with
$A(\eta+\xi)>1$. Again take $\epsilon$ small. By §2 an odd
site with $\theta q(y)\ge m$ occurs with probability tending
to one. By (9) every such site has $t(y)>(1-\delta)m$ with
probability tending to one. Let $\delta$ decrease to zero.
This proves the lower bound at odd sites and completes (1)
by §1.

Finally take a fixed ordered parent pair in
[[theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers/_index|L14524 (2)]]
whose limiting weight is positive. Its common image escapes
and both parents are prime to six. At each parent $u$ the
incoming paths are first visits at odd depth $n-1$ and
duration $2n-v_2(3u+1)$. The cap $2^n$ holds automatically
for large $n$ by (3). The weights factor over the two paths.
Thus the new restrictions discard a vanishing fraction by
(1) and $\log(n-1)/\log n\to1$. For any pair of limiting
weight zero the lost weight already tends to zero. Absolute
convergence over the pairs in L14524 (2) permits finite
truncation. This proves the assertion for that array and
every indicated restriction of it, including L14524 (3).
