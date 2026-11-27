---
name: theory/models_computation/burst_compression/L4475_periodic_binary_ramp_windows/_proof
title: "A fully paid Gaussian certificate on a periodic window"
desc: "Exact coefficient valuations cancel their scaling price and leave an unbounded ordinary-integer margin."
tags: []
sources: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:40:00Z
---

# A fully paid Gaussian certificate on a periodic window

***

Write $q,z,C_j,F$ as in the [statement](_index.md). Fix a supplied window
with $n\ge2$, put $M=18n$, $d=rn$, and let $s$ be the number of ones
in one period. For $0\le j\le n$ set

$$f_j=-\frac{r(r-1)}2j^2+sj,\quad h_j=f_j+rj(n-j),\quad
\ell=\min_j f_j,\quad u=\max_j h_j,\quad D=2^{-3\ell}3^{2u}.$$

Here $\ell\le0\le u$. Let $G_j={n\brack j}_{q^r}$ be the Gaussian
binomial, and define

$$c_{rj}=D(-1)^jq^{f_j}G_j,\qquad c_k=0\ (r\nmid k),\qquad
Q(X)=\sum_{k=0}^dc_kq^{kM}X^k,\qquad P=[QF]_{\le M}.$$

The recurrence
${m\brack j}_Y={m-1\brack j}_Y+Y^{m-j}{m-1\brack j-1}_Y$
shows that $G_j$ has nonnegative integer coefficients as a polynomial
in $q$, degree $rj(n-j)$, and both constant and leading coefficients one.
Consequently every $c_k$ is integral, and the lowest and highest exponents
give the **exact** valuations

$$v_2(c_{rj})=3(f_j-\ell),\qquad v_3(c_{rj})=2(u-h_j).\tag{1}$$

There is no cancellation at either prime at the unique extreme term. This
retains the scale $D$ and every core away from $2,3$.

For $1\le i\le n$, all relevant indices are in the supplied window, so
$C_{M+i-rj}-C_{M+i}=-sj$. The normalized coefficient of degree $M+i$
in $QF$ is

$$\begin{aligned}
\sum_j c_{rj}q^{-rji+rj(rj+1)/2-sj}
&=D\sum_j(-1)^jq^{rj(j+1)/2}G_j(q^{-ri})^j\\
&=D\prod_{a=1}^n(1-q^{ra-ri})=0.
\end{aligned}\tag{2}$$

The finite Gaussian product identity follows from the same recurrence.
Thus all $n$ consecutive required coefficients vanish.

## The real cone and nonvanishing

Put $t=q^Mz$. The Gaussian product formula gives
$0<G_j\le\prod_{a=1}^j(1-q^{ra})^{-1}\le9^j$. Hence

$$\sum_{j=1}^n\frac{|c_{rj}|t^{rj}}D\le\sum_{j=1}^n\eta^j,
\qquad\eta=9q^{rM-r(r-1)n/2}z^r.$$

For $1\le r\le9$, $r(18-(r-1)/2)\ge18$. At $n\ge2$,
$\eta\le9q^{36}z<1/3$, an exact rational inequality. The last sum is
strictly less than $1/2$. With real partial sums
$S_a=\sum_{j=0}^a q^{\binom j2+C_j}z^j\in[1,243/115]$,

$$P(z)=\sum_{j=0}^nc_{rj}t^{rj}S_{M-rj}.$$

It follows that

$$|Q(z)|>D/2,\quad |P(z)|<4D,\quad |Q(z)|<4D,\quad
|P(z)/Q(z)|<3\cdot243/115<7.\tag{3}$$

This already avoids every positive source $w\ge129$ and reflected source
$w\le-127$. For all ordinary integers, denote the real sum by $S_\infty$.
The elementary tail estimate gives

$$1<S_\infty\le1+z+\frac{qz^2}{1-q^2z}<2.$$

Every endpoint $M-rj$ is at least $(18-r)n\ge9n$. The cone therefore gives

$$\left|P(z)/Q(z)-S_\infty\right|
\le3\max_{j\le n}|S_{M-rj}-S_\infty|\longrightarrow0.\tag{4}$$

Thus $P(z)-wQ(z)\ne0$ for every fixed integer $w$ at all sufficiently
large supplied orders. This does not identify real and two-adic infinite sums.

## Full denominator and precision

Before including $c_k$, the denominator exponent of the last term of
$c_kt^kS_{M-k}$ is $M^2+4M+k^2+k+2C_{M-k}$. Earlier terms have smaller
exponents. At $k=rj$, use (1) and $C_{M-rj}=C_M-sj$ to obtain

$$M^2+4M+2C_M-2u+rj(2n+1-j).$$

Its maximum is at $j=n$. Thus

$$E=M^2+4M+2C_M-2u+rn(n+1)\tag{5}$$

clears all denominators of $P(z)$ and $Q(z)$. It is nonnegative: for
example $u\le rn+rn^2/4$ suffices in this parameter range. Therefore

$$A=3^EP(z),\quad B=3^EQ(z)\in\mathbb Z,
\qquad H=\max(|A|,|B|)<4D3^E.\tag{6}$$

After (2), the infinite remainder starts at degree $L=M+n+1$.
A term at degree $a\ge L$ and index $k=rj$ has valuation at least

$$3\left(f_j-\ell+rjM+\binom{a-rj}{2}\right)+7a.\tag{7}$$

The omitted $3C_{a-rj}$ is nonnegative. For each $j$, this increases with
$a$. At $a=L$ its dependence on $j$ is a convex quadratic with real
minimum $n+1/2-s/r$, so among $0\le j\le n$ an integer minimum is at
$j=n$, possibly tied. It follows that

$$V=3\left(\binom{M+n+1}{2}-r\binom{n+1}{2}+sn-\ell\right)
+7(M+n+1),\qquad v_2(BF(z)-A)\ge V.\tag{8}$$

All later terms tend to zero two-adically, so this bound covers the infinite
remainder. Infinite valuation is allowed until nonvanishing is proved.

## The paid margin and the integer contradiction

Let $\lambda=\log_2 3$. Combining (5), (6) and (8) gives the exact identity

$$\begin{aligned}
V-\log_2(4D3^E)
={}&3\left(\binom{M+n+1}{2}-r\binom{n+1}{2}+sn\right)+7(M+n+1)\\
&-\lambda\left(M^2+4M+2C_M+rn(n+1)\right)-2.
\end{aligned}\tag{9}$$

Both $u$ and $\ell$ cancel; neither of their costs was discarded. Since
$M=18n$, $C_M\le M$, $s\ge0$, and $r\le9$, (9) is at least

$$(528-333\lambda)n^2+(148-117\lambda)n+5.
$$

The integer inequality $3^{306}<2^{485}$ makes this strictly greater than
$(7n^2-1273n)/34+5$, which is greater than $n^2/10$ for $n\ge364$.
The bound is uniform in the prefix, the period word and the allowed $r$.

If $F(z)=w$ in $\mathbb Q_2$ for one ordinary integer $w$, choose a supplied
order large enough for (4) to give $Bw-A\ne0$ and for
$n^2/10>\log_2(|w|+1)$. Then

$$0<|Bw-A|<4D3^E(|w|+1)<2^V\le2^{v_2(Bw-A)},$$

contradicting ordinary integer divisibility. This proves the statement.
Dividing the full evaluated gcd $g=\gcd(A,B)$ changes the guaranteed
margin by $\log_2g-v_2(g)\ge0$; no unpriced core is removed.

## Controls

For multiplier five the same identities use $q=8/25$, $z=128/3125$ and
$\log_2 5$ in the denominator price. At the chosen $M=18n$ the sufficient
leading margin is negative already at period one. Reflection to $3x-1$
changes the accelerated source to $1-b_0$ and preserves this restricted
argument. Native cycles have bounded periodic run lengths, whereas this
statement concerns $m_j=j+1+\epsilon_j$. They therefore fail its hypothesis.
The precise ordinary-integer step is the last displayed contradiction;
formal two-adic series satisfy no such real size restriction.
