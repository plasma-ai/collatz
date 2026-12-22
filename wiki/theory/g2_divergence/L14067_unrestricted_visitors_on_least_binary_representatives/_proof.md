---
name: theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives/_proof
desc: |
  Count short inverse branches, intermediate residues and long surviving visitors.
tags: []
sources: []
created: 2026-12-17T17:33:38Z
updated: 2026-12-17T17:33:38Z
---

# theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives/_proof

[[theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives/_index|..]]

***

Use binary logs. Put $h=H_2(\alpha)$, $\eta=1-h$,
$\chi=-\log(1-\alpha)-h$. A specified length $l$ word of
log gain $y$ has probability $2^{-hl+\chi y}$ before conditioning.
We have $\chi>0$ and $h+\chi>1$ since $\alpha>1/2$.

## A simultaneous estimate

A word restriction of probability at most $\varepsilon$ under
the sampling law costs at most $2\cdot3^B\varepsilon$ given
$x=a\bmod3^B$ for large $k$, by
[[theory/models_computation/tao_power_rate/L14066_input_residues_of_biased_parity_words/_index|L14066]]. Thus we may discard
$x<2^{n/2}$ at vanishing cost using its joint limit. All
probability discards below can be made arbitrarily small
for fixed $B$. Work before imposing the trits unless indicated.

Since $H=\log G_k(a)\to\infty$, we have $T^n x>x$.
Given contact at $T^n x$, take the last smaller site $w$ on
the visiting trajectory and its remaining duration $t$.
Then $w<x$, $T^i w\ge x$ for $1\le i\le t$, $w\ge(2x-1)/3$.
Write
$$
 d=t-n,\quad K=k+d,\quad b=J_t(w)-J_n(x),\quad
 \lambda=2^d3^{-b}=G_n(x)/G_t(w).
$$
For $t=O(n)$, $1/2\le\lambda\le 1+O(n/x)$ by
$\lambda=F_t(w)/F_n(x)$ and the product of the odd
corrections $1+1/(3u)$.

Use [[theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals/_proof|the proof of L14065]]
through (2) and the start of the projection argument.
Its suffix test is simultaneous in the visitor and uses no
upper bound on $d$. The count in (3) there uses only sampled
and visitor suffixes of length at most $m$, and the matched
final interval can start at $\max(0,-K)$. No trits are used
until subtracting the translated input. Thus after a common
arbitrarily small discard,
$$
 \begin{aligned}
 F_n(x)&=x-a+F_k(a)+O(2^{-H}),\\
 F_K(w)/\lambda&=x-a+F_k(a)+O(2^{-H}),\\
 \log(\lambda G_K(w))&\ge H-O(1).
 \end{aligned}                                                   \tag{1}
$$
Here $K\to\infty$ since with $j=\max(K,0)$ the same proof
gives $2^j x>T^j w\gg2^H x$. The first line uses only the
sampled reciprocal sum, so applies also to arbitrary arrival
times. Constants may depend on the discard tolerance.

## Cutting the visitor

Assume first $t\le 2n$. When $b\le B$, $\lambda(x-a)$ is
an integer multiple of $2^K$. Translation by it shows that
$p=w-\lambda(x-a)$ has $F_K(p)/\lambda=F_k(a)+O(2^{-H})>0$.
Thus $p>0$ since nonpositive integers stay nonpositive.
If $\lambda>1$, the positive difference $(\lambda-1)(x-a)$
would be divisible by $2^{\min(k,K)}$ yet smaller than $a$.
Consequently $\lambda\le1$ and $d\le\theta B$.

Choose $x'>x$ with the same residue modulo $2^n$ and
$x'=a\bmod 3^{B'}$ at precision $B'$ at least $B$ and the
precision of L14065. Then $w'=w+\lambda(x'-x)$ is integral
and $0<w'<x'$. Its increment is divisible by $2^t$. The
words are preserved and $T^t w'=T^n x'$ by the slopes.
This is a bad event of L14065 since $d\le H/2$ eventually.
Its cost vanishes on our cuts.

If $b>B$, cut after the first $b-B$ odd departures at time $l$.
Indeed $J_K(w)-b\ge J_k(a)-O(1)$ by (1), so $l\le K$.
Write
$$
 s=d-l,\quad Q=2^s3^{-B}=\lambda G_l(w),\qquad
 p=T^l w-Q(x-a).
$$
The subtracted integer is divisible by $2^{k+s}$ with
$k+s=K-l$. Since $F_{K-l}(T^l w)=G_l(w)F_K(w)$, translate
these remaining steps to obtain
$$
        F_{k+s}(p)/Q=F_k(a)+O(2^{-H}),\qquad 0<p\ll Q.       \tag{2}
$$
In particular $s$ is bounded below.

## Fixed lags and fixed trits

Fix a large integer $D$ and take $d\le D$ with $b>B$.
Then $d$ is positive and $b$ bounded since $\lambda\ge1/2$.
There are finitely many possible $(p,s)$ in (2).
Every recurring pair has $p$ escaping and $F(p)=QF(a)$ since a periodic tail has
diverging normalized value. For each such pair invert the initial
$l$ bits up to the first crossing of $Q2^i3^{-j}<1+\delta$,
including an empty crossing if it already holds. Here $j$
counts the odd steps undone. A crossing exists since the final
ratio is $\lambda$. The prefix-free inverse words require one class
each of $(x-a)/3^B\bmod3^j$. Indeed $i$ reversed steps with
$j$ odd departures fix $T^l w$ modulo $3^j$ by the affine formula,
and $2^s$ is a unit at three. Take the union over all possible
crossing words before sampling. This fixes a set of allowed
residues independently of the appended word. Conditional on
$x=a\bmod3^B$ these trits are asymptotically uniform. By the
product law with odd probability $3/4$ their total cost for this
pair is at most
$$
       \sum 3^{-j}\le(1+\delta)^2 Q^{-2}\sum 3^j4^{-i}
                  \le(1+\delta)^2 Q^{-2}.
$$

## Growing lags

Take $D<d\le\delta_0 n$, with $\delta_0$ to be chosen. Let
$v=\log Q$. The initial $l$ letters of the visitor have
log gain $v-\log\lambda$. There are at most
$O(2^{hl-\chi v})$ such prefixes by their product probabilities.
For each, the affine numerator fixes $T^l w\bmod 3^{b-B}$.
By the formula for $p$ this gives just one class of $x\bmod3^b$
for each $p$ once $x=a\bmod3^B$ is imposed. Indeed $2^s$
is a unit at three. Summing over $p$ and $s$ bounds the size
of a fixed covering set for the input by
$$
 O_B(2^{hd})\sum_{v\ge-O(1)}2^{-(h+\chi-1)v}=O_B(2^{hd}),
$$
where the sum has unit spacing. The set is independent of
the sampled continuation.

Here $\theta b=d+O(1)$ with boundedly many $b$ per $d$.
Apply L14066 with entropy gap $\eta/2$ and $m\ge n/2$.
Its exponential bound holds uniformly for some fixed
$0<\delta_0<1/2$ and all sufficiently large $d\le\delta_0 n$.
Otherwise one could choose violating examples with $d\ge i$,
$d/n\le1/i$ and probability above $2^{-d/i}$ as $i\to\infty$.
Use the smaller range of the pinned and unpinned laws.
After trit conditioning the total cost is
$O_B(\sum_{d>D}2^{-c d})$ for some $c>0$.
No truncation of the unpinned endpoint is needed here.

## Long durations

For $t>n+\delta_0 n$, use [[theory/models_computation/tao_power_rate/L13842_high_binary_digits_and_survival/_index|L13842]] on $w<2^n$, costing at most
$2^{(h-\sigma)n}$ possible $w$. Apply [[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_index|L13841 (2)]] at length $m$ to
$T^k x=T^k a+3^{J_k(a)}V$ with $V=(x-a)/2^k$ and $0\le V<2^m$.
We have $a<2^k$ eventually. Use the bridge or meander law before
conditioning on trits. Its parity relative entropy is $O_C(\log m)$.
At the further date $\lfloor(n+H)/(1-\theta/2)\rfloor$ after
$T^n x$ the log height is $o_{\Pr}(n)$ since
$T^k a/(3^{J_k(a)}2^m)=F_k(a)/2^n$.
Outside a vanishing exceptional probability the trajectory thus
goes below $2^{n/2}$ within $O(n)$ steps of the endpoint.
Each reset $w$ has only $O(n)$ assigned dates from the first
such endpoint. At each date and fixed $z$ at most one retained
$x$ works by (1), since $G_n(x)=2^{H+z}$ and $x$ is integral. For the meander
restrict to $z\le C'\sqrt m$, with $O(\sqrt m)$ choices.
The truncation costs $O(1/C')$ before trit conditioning by
stopping the centered walk on going negative or at $m$ and
using the survival lower bound. The mean on survival before
normalizing is at most one. By critical weighting and the
ballot lower bounds in the proof of L14066 the maximum retained
word mass before trit conditioning is $2^{-hm+o(n)}$. The long arrivals
therefore cost $2^{hk-\sigma n+o(n)}=o(1)$ upon taking
$\kappa<\min(1/2,\sigma/(2h))$. The meander truncation cost
can be made arbitrarily small independently of $\kappa$.

First take the upper limit on good cuts, then send $D$ and the
meander envelope to infinity and the crossing slack and discard
tolerances to zero, keeping $B$ fixed. Finally the series bounds
are summable in $B$ by unique factorization and $F(p)\ge p$.
No averaging over the high binary digits of a lift is required.
