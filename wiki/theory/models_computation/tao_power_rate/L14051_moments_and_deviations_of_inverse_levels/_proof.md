---
name: theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels/_proof
desc: |
  Count first visits by suffixes. Combine a rare suffix and
  a typical prefix for the affine part of the rate.
tags: []
sources: []
created: 2026-12-17T11:34:48Z
updated: 2026-12-17T11:34:48Z
---

# theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels/_proof

[[theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels/_index|..]]

***

## A single word and the first moment

For a length $n$ word $e$ with $j$ ones let $J_i$ count its ones before position $i$, starting at zero. Its affine map is
$$
 2^n y=3^j x+B,\qquad B=\sum_{i<n}e_i2^i3^{j-J_{i+1}}.
$$
There is exactly one source for this word at $y$ if $2^ny\equiv B\bmod3^j$, and none otherwise. In fact a word singles out one class modulo $2^n$ since inputs differing by $2^k$ times an odd number first differ in parity at step $k$. The integer $(2^ny-B)/3^j$ belongs to that class by reduction modulo $2^n$.

For $j>0$ the last one makes $B$ a unit. The congruence selects one unit class modulo $3^j$, of probability $(3/2)3^{-j}$. Of its three lifts to the next trit, exactly two make the source a unit. Thus the probability of a unit source is $3^{-j}$. At $j=0$ it is one. These probabilities hold for arbitrary representatives. In particular
$$
 \mathbb E W_n^P(y,v)=\tfrac32(1+v/3)^n-\tfrac12,\qquad v>0.
$$
Keeping just the unit sources without the first-visit restriction gives mean $(1+v/3)^n$.

An earlier visit pins $y$ to the fixed point of a nonempty suffix. The suffix slope is a power of three divided by a positive power of two and cannot equal one. Hence at most $n$ of the $2\cdot3^n$ representatives are lost per word. This proves
$$
 0\le\binom nj3^{-j}-\mathbb E C^A_{n,j}
 \le\frac{n}{2\cdot3^n}\binom nj,\qquad
 0\le(1+v/3)^n-\mathbb E W_n^A(y,v)
 \le\frac n2\left(\frac{1+v}{3}\right)^n.                       \tag{6}
$$
The second error is exponentially small relative to $(1+v/3)^n$ for every fixed $v>0$. For $j/n\to t<1$ the first error is exponentially small relative to $\binom nj3^{-j}$. By comparison with all arrivals,
$$
 \mathbb E C_{n,j}=2^{nf(t)+o(n)}\qquad(t<1).
$$

## Fixed counts and moments

Let $N_{j,u}$ count words with $j$ ones and $2^{-n}B\equiv u\bmod3^j$. For each fixed $r>1$ the ternary power sums of L14046 give
$$
 \mathbb E C_{n,j}^r\le\tfrac32\,3^{-j}\sum_u N_{j,u}^r
 =2^{n(F_r(j/n)-Lj/n)+o(n)}                                   \tag{7}
$$
uniformly in $j$. The first inequality is exact for all arrivals when $j>0$. At $j=0$ the single residue has probability one. Write $b_r$ for the interior solution of $(1-b)^r+3^{r-1}b^r=1$ and $d_r=1-(1-b_r)^r$. The function $F_r(t)-Lt$ equals $r f(t)$ through $b_r$, equals $f(t)$ from $d_r$ on, and is linear between these values.

For $p>1$, bounding the power of the sum by $(n+1)^{p-1}$ times the sum of powers gives an upper exponent of
$$
 \max_{0\le t\le1}\{F_p(t)-Lt+pt\tau\}.
$$
The middle line has its maximum at an endpoint. The two outer branches have unrestricted maxima $pA$ and $D(p)$. For the reverse bound use (6) and Jensen, then the diagonal inequality
$$
 W_n(y,w)^p\ge W_n^A(y,w^p).
$$
This gives (1), including $p=1$ by (6).

For $0<p<1$, concavity and integrality give
$$
 \mathbb E C_{n,j}^p\le\min\{(\mathbb E C_{n,j})^p,\mathbb E C_{n,j}\}.
$$
The all-arrival upper bound for the mean gives the upper half of (3), even at $t=1$. For $t<1$ interpolate the first moment between $p$ and a fixed $r>1$. Hölder gives
$$
 \log\mathbb E C_{n,j}^p\ge
 \frac{(r-p)\log\mathbb E C_{n,j}-(1-p)\log\mathbb E C_{n,j}^r}{r-1}.
                                                                    \tag{8}
$$
Both joins tend to $\alpha$ as $r\downarrow1$. Indeed at fixed $0<b<1$ the derivative in $r$ of $(1-b)^r+3^{r-1}b^r$ at one is $-(\ln2) f(b)$. Testing on both sides of $\alpha$ brackets the interior root by strict convexity in $b$. For $t<\alpha$ choose $r$ close enough to one that $t<b_r$, giving the upper exponent $rf(t)$ in (7). For $\alpha<t<1$ choose $r$ close enough to one that $d_r<t$, giving $f(t)$. Substituting into (8) proves (3) in each case.

At $t=\alpha$, if the point is between the joins, concavity of $h$ bounds the interpolating line by
$$
 F_r(\alpha)\le h(\alpha)+(r-1)|f(b_r)|.
$$
The same bound holds on the two outer branches. Thus $F_r(\alpha)-L\alpha\le o(r-1)$ as $r\downarrow1$. First take the length limit in (8), then let $r$ decrease to one.

For $j/n\to1$, put $d=n-j$ and take just the word $0^d1^j$ with $j>0$. Its unit-source condition admits $2\cdot3^d$ representatives. All nonempty all-odd suffixes have the same fixed point $-1$. The other suffixes number $d$. Hence at least $2\cdot3^d-d-1\ge3^d$ representatives retain this first visit. This gives the lower exponent $-L$ even for $j=n$ and finishes (3).

The bounds hold uniformly by taking subsequences with a limiting count fraction. For $0<p<1$, the $p$th power of a nonnegative sum lies between the largest individual $p$th power and the sum of the powers. Thus
$$
 \psi(p)=\max_{0\le t\le1}\{\min(p f(t),f(t))+pt\tau\}.
$$
On $[0,\alpha]$ the unconstrained maximizer is $w/(3+w)$, and on $[\alpha,1]$ it is $w^p/(3+w^p)$. They cross $\alpha$ at $w_*$ and $w_*^{1/p}$ respectively. If the two restricted maxima both occur at the boundary their value is $p\alpha\tau$. This proves (2).

## The transform and the exposed points

Put $\psi(0)=0$. For $w\le3/2$, $\tau\le A$ and $\psi(p)=pA$ for every $p>0$. Indeed $D(1)=A$ and $D'(p)\le\max(0,\tau)\le A$. For $w>3/2$ write $t_p=w^p/(3+w^p)$. Then $D'(p)=\tau t_p$ and $D(p)-pD'(p)=f(t_p)$.

If $3/2<w<w_*$ then $D'(1)<A$, while $D(p)-pA$ tends to infinity. Strict convexity gives exactly one further intersection $p_c>1$. There $D'(p_c)>A$, so $t_c>\alpha$. For $w\ge w_*$ the curves $p\alpha\tau$ and $D(p)$ are tangent at $p_c=\log w_*/\tau\le1$. Also $D'(1)\ge A$. In both regimes (1) and (2) give
$$
 \psi(p)=\begin{cases}
 p\mu&0\le p\le p_c,\\
 D(p)&p\ge p_c.
 \end{cases}
$$
For $x\ge\mu$ the supremum of $px-\psi(p)$ over $p\ge0$ is exactly $I(x)$. For $w>3/2$, use $p_c$ on the affine interval and solve $D'(p)=x$ for $x_c<x<\tau$. Taking $p\to\infty$ gives $L$ at $\tau$ and infinity above $\tau$. For $w\le3/2$ the supremum is infinite for $x>\mu$. Markov's inequality at each fixed $p>0$ gives
$$
 \limsup_n n^{-1}\log\Pr(X_n\ge x)\le-I(x)\qquad(x\ge\mu).
                                                                    \tag{9}
$$

Suppose $p>0$ is a differentiability point and $x=\psi'(p)$. Tilt the probability by $W_n^p/\mathbb E W_n^p$. For each $\epsilon>0$ the two tails outside $(x-\epsilon,x+\epsilon)$ are exponentially small under this tilt. Indeed apply Markov at $p\pm s$ with $0<s<p$ small. The exponents are bounded by $\psi(p\pm s)-\psi(p)\mp sx-s\epsilon<0$. Undoing the tilt gives
$$
 \liminf_n n^{-1}\log\Pr(|X_n-x|<\epsilon)
 \ge\psi(p)-p(x+\epsilon).
$$
Using smaller intervals proves the local lower bound $-I(x)$ in every neighborhood of $x$. This covers $\mu$ and all slopes strictly between $x_c$ and $\tau$ when present. For $w>3/2$, continuity from the right gives $x_c$ and continuity from the left gives $\tau$.

## The affine interval

Assume $3/2<w<w_*$, so $\mu=A$ and $x_c>\mu$. Fix $0<\lambda<1$ and put
$$
 x=(1-\lambda)\mu+\lambda x_c,\qquad
 l=\lfloor\lambda n\rfloor,\qquad k=n-l,\qquad j=\lfloor t_c l\rfloor .
$$
We require one suffix of length $l$ with $j$ odd departures and many unit sources at the preceding depth $k$.

First, for every $\delta>0$ and an arbitrary choice of representatives of unit classes modulo $3^{k+1}$,
$$
 \Pr_z\{W_k^A(z,w)\ge2^{k(\mu-\delta)}\}\ge2^{-o(k)}.           \tag{10}
$$
Choose fixed $s>0$ small enough that $\psi(2s)=2\psi(s)=2s\mu$. Apply Paley-Zygmund to $V=(W_k^A)^s$. The probability that $V\ge\mathbb EV/2$ is at least $(\mathbb EV)^2/(4\mathbb EV^2)=2^{-o(k)}$. This event implies (10) for large $k$. Uniformity follows from the moment estimates. The same lower bound holds if each class is represented equally many times with arbitrary lifts, by splitting the sample into lists with one representative per class.

Fix a suffix word $e$ of the indicated length and count. It gives a unit intermediate source $z=(2^l y-B_e)/3^j$ with probability $3^{-j}$. Conditional on this event, $z$ is uniform on unit classes modulo $3^{n+1-j}$. Indeed the map $z\mapsto2^{-l}(B_e+3^jz)$ sends these classes bijectively to the admissible classes of $y$ modulo $3^{n+1}$. Since $j\le l$, projection gives equal multiplicities modulo $3^{k+1}$. Thus (10) applies to the actual lifts.

Remove any representative $y$ for which some length $k$ prefix followed by this suffix reaches $y$ before time $n$ and again at $n$. Each of the $2^k$ prefixes has at most $n$ offending integer targets by the suffix fixed-point argument. The conditional fraction removed is at most
$$
 \frac{n2^k}{2\cdot3^{n-j}}\le \frac n2(2/3)^k.
$$
This is exponentially small compared with (10). For each remaining successful suffix, every prefix counted in $W_k^A(z,w)$ gives a distinct member of $A_n(y)$. Consequently
$$
 W_n(y,w)\ge w^j 2^{k(\mu-\delta)} .
$$

Let $Z$ count the successful suffix words after these exclusions. Summing over words gives
$$
 \mathbb E Z\ge\binom lj3^{-j}2^{-o(n)}
 =2^{l f(t_c)-o(n)}.
$$
For the opposite estimate $Z$ is bounded by the unrestricted suffix count $C^P_{l,j}(y)$. Its law depends only on the residue modulo $3^j$, uniform on units at the shorter precision. Since $t_c>\alpha$, choose fixed $r>1$ sufficiently close to one that $d_r<t_c$. By (7),
$$
 \mathbb E Z^r\le2^{l f(t_c)+o(n)}.
$$
Hölder now gives
$$
 \Pr(Z>0)\ge\frac{(\mathbb E Z)^{r/(r-1)}}{(\mathbb E Z^r)^{1/(r-1)}}
 \ge2^{l f(t_c)-o(n)} .
$$
The identity $D(p_c)=p_c\mu$ implies $\lambda f(t_c)=-p_c(x-\mu)=-I(x)$. For any $\epsilon>0$, choose $\delta$ small enough that success forces $X_n>x-\epsilon$ for large $n$. By (9) the event $X_n\ge x+\epsilon$ has strictly smaller exponential rate. Subtracting it gives the local lower bound $-I(x)$ throughout the affine interval. No independence between the suffix events is needed.

## Completion of the large deviation principle

The preceding arguments give the local lower bounds and (9) without the strict arrival theorem. For the remaining side use only the minimum assertion of L14047, which uses the prescribed-duration theorem under the finite-place rational Subspace Theorem. It gives $X_n\ge\mu-o(1)$ uniformly, including for the smallest allowed source set.

An open set containing a point of finite rate contains a neighborhood to which the local lower bound applies. Taking the best such bound proves the open-set inequality in (5). A closed set containing $\mu$ has the trivial upper bound zero. Otherwise it has positive distance from $\mu$. Its portion below $\mu$ is eventually impossible. If a portion above $\mu$ remains, apply (9) at its least point, since $I$ is nondecreasing there. This proves (5). The rate has compact sublevel sets. All the arguments work along arbitrary sequences of representative choices and intermediate source sets, yielding the stated uniformity.
