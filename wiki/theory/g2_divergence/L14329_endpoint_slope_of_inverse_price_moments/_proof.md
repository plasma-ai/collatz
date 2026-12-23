---
name: theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments/_proof
desc: |
  Decode each word to one odd source. Sum the source powers
  near the endpoint. For the reverse bound use one sequence of
  words and bound the accumulated correction at repeated sites.
tags: []
sources: []
created: 2026-12-23T00:38:05Z
updated: 2026-12-23T00:39:16Z
---

# theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments/_proof

***

Use the definitions of
[[theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments/_index|L14329]].
All logarithms are binary. We derive the estimates directly from
the gap law and the positive shortcut map.

## 1. A sum over odd sources

Write $U(x)=(3x+1)/2^{v_2(3x+1)}$ for the next odd site after
an odd $x$. For a word $(g_1,\ldots,g_n)$ start at $a=A_n$.
Undo the gaps in the displayed order by replacing $a$ with
$(2^{g_i}a-1)/3$ at step $i$. The congruence for the remaining
word makes this quotient integral. Indeed multiplying by $2^{g_i}$
and subtracting one removes the first summand, and division by
three leaves the congruence for the suffix modulo $3^{n-i}$.
The quotient is positive and odd. Since the previous value was
odd, the forward return from this quotient has gap exactly $g_i$.

Thus the final decoded integer $x$ has the reversed word as its
first $n$ forward gaps. Conversely, for each positive odd $x$,
list its first $n$ gaps in reverse order as $g_1,\ldots,g_n$.
Iterating the forward formula gives
$$
 U^n x=3^n2^{-G_n}x+\sum_{i=1}^n3^{i-1}2^{-G_i}.
$$
The first term vanishes modulo $3^n$. Hence the words are in
bijection with positive odd $x$ satisfying $U^n x<2\cdot3^n$.
There is one representative of each parity in each class in
$[0,2\cdot3^n)$ since $3^n$ is odd.

For such a source write $a=U^n x$, $f=G_n-n$ and
$$
 D_n(x)=\frac{(3/2)^n2^{-f}x}{a}
       =\prod_{i=0}^{n-1}\left(1+\frac{1}{3U^i x}\right)^{-1}
       \le1.
$$
In the $n+f$ shortcut steps to $a$ there are $n$ odd departures
and $f$ even ones. The word has probability $(2/3)^n3^{-f}$.
Using $R(p)=(2/3)C^p(2/3)^p$ gives the identity
$$
 \frac{B_n(p)}{R(p)^n}
 =\sum_{\substack{x\ge1\ \mathrm{odd}\\U^nx<2\cdot3^n}}
   x^{-p}2^{-(s-p)f}D_n(x)^p .                                 \tag{1}
$$
Here $f$ depends on $x,n$. Only one depth at a time has been
reversed. The bounds $1\le A_n<2\cdot3^n$ ensure that the
logarithmic rates are finite for each fixed $p>0$.

## 2. A lower bound for the rate

Fix any admissible $c$ and a corresponding $H$. Since the orbit
$1,2,1,\ldots$ gives $c\le1/2$, we can set
$k=c/(1-c)$ and $K=H/(1-c)$. Applying the bound at time $n+f$
gives
$$
 f\ge kn-K(1+\log x).                                           \tag{2}
$$
For $p\le s$, (1) is therefore at most
$$
 2^{-(s-p)kn+(s-p)K}\sum_{x\ge1}x^{-p+(s-p)K}.
$$
Since $s>1$, we can choose $p_0\in(1,s)$ with
$p_0-(s-p_0)K>1$. The sum is then bounded uniformly for
$p_0\le p\le s$. Thus $P(p)\ge(s-p)k$ on that interval.
Taking $c=0$ gives $P(s)\ge0$ and covers $c_*=0$. For each
fixed $c<c_*$ with $c\ge0$, admissibility follows by decreasing
an admissible coefficient. Taking the lower limit in $p$ before
the supremum in $c$ gives
$$
 \liminf_{p\uparrow s}\frac{P(p)}{s-p}\ge k_* .                  \tag{3}
$$

If $c_*>1-1/s$, choose $c$ so that $\gamma=k-(s-1)>0$.
By $a\ge1$ and (2),
$$
 D_n(x)\le 2^{-\gamma n+K+(1+K)\log x}.
$$
Put $\eta=\gamma/(2(1+K))$. For $x\le2^{\eta n}$ this bounds
$D_n(x)$ by $2^{K-\gamma n/2}$. The remaining sources have
$\sum_{x>2^{\eta n}} x^{-p_0}\ll_{p_0}2^{-\eta(p_0-1)n}$.
Using $D_n(x)^p\le D_n(x)^{p_0}$ and $2^{-(s-p)f}\le1$ in (1)
gives
$$
 \frac{B_n(p)}{R(p)^n}
 \ll_{p_0,K}2^{-p_0\gamma n/2}+2^{-\eta(p_0-1)n}
 \qquad(p_0\le p\le s).
$$
This proves the uniform positive lower bound for $P$ and the
infinite limit in this case.

## 3. Words approaching the optimal even fraction

For each integer $j\ge1$ the coefficient $c_*+1/j$ fails with
allowance $H=j$. Choose integers $y\ge1,t\ge1$ witnessing
$$
 E_t(y)<(c_*+1/j)t-j(1+\log y).
$$
As $j$ increases, $t\to\infty$ and $(1+\log y)/t\to0$ by
$E_t(y)\ge0$. Every fixed admissible coefficient gives a lower
bound for $\liminf E_t(y)/t$. Hence $E_t(y)/t\to c_*$.

Remove the initial halvings to obtain the first odd input $x$.
Stop just before the last odd departure among these $t$ steps.
The number of complete returns is
$$
 n=t-E_t(y)-1\sim(1-c_*)t.
$$
Thus $n\to\infty$ and $\log x=o(n)$. The even count $f$ on the
retained segment satisfies $f\le E_t(y)$, so $\limsup f/n\le k_*$.
Applying (2) for each fixed admissible $c$ gives the reverse
lower bound, whence $f/n\to k_*$. The source occurs in (1) for
all large $j$ because each odd step at most doubles the current
integer and $U^n x\le2^n x<2\cdot3^n$ eventually.

## 4. The correction at and below the threshold

Assume $c_*\le1-1/s$, so $k_*\le s-1$. Along the sequence
of Section 3 we claim $-\log D_n(x)=o(n)$. Otherwise there is
a subsequence with $-\log D_n(x)\ge\delta n$ for some $\delta>0$.
Then
$$
 \log a=(s-1)n-f+\log x-\log D_n(x)
       \ge \delta n+o(n).
$$
This forces $a\to\infty$ even when $k_*=s-1$.

Fix an integer $L\ge1$. A repeated odd site at most $L$ would
put $a$ on a cycle containing that site. Each of the finitely
many such sites belongs to at most one cycle, so all endpoints
on those cycles are bounded in terms of $L$ alone. Eventually
each odd site at most $L$ therefore occurs at most once in the
product for $D_n(x)$. It follows that
$$
 \frac{-\log D_n(x)}{n}
 \le \frac{L}{n}\log(4/3)+\log\left(1+\frac{1}{3L}\right).
$$
Letting $n$ and then $L$ tend to infinity contradicts $\delta>0$.

For each fixed $0<p\le s$ the term of (1) from this sequence
has logarithm $-(s-p)k_*n+o(n)$. Taking the upper limit of
the logarithm of the whole sum divided by $n$ over all depths
gives $P(p)\le(s-p)k_*$. At $p=s$ this gives $P(s)=0$ by
Section 2. For $p<s$ it combines with (3) to give the claimed
limit.

## 5. Bounded layers

Boundedness of $B_n(p)$ in $n$ implies
$P(p)\ge\log R(p)=(s-1)(sp-1)$. If $c_*\le1-1/s$ and $p=1$,
Section 4 then gives
$$
 (s-1)^2\le (s-1)k_*,
$$
forcing $k_*=s-1$. Thus bounded first moments require
$c_*\ge1-1/s$.

If the layers are bounded at some $p>1$, they are bounded at
any $1<q<\min(p,s)$ by $B_n(q)\le B_n(p)^{q/p}$. Under
$c_*\le1-1/s$ this would give
$$
 (s-1)(sq-1)\le P(q)\le(s-q)(s-1),
$$
which is impossible since $sq-1-(s-q)=(s+1)(q-1)>0$.
