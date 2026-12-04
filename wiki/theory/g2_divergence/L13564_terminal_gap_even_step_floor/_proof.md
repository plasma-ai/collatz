---
name: theory/g2_divergence/L13564_terminal_gap_even_step_floor/_proof
desc: |
  The proof of L13564. If the window ends inside a block of even
  terms, the orbit is stopped at the start of that block: the term
  there is divisible by a power of 2 as large as the block, so the
  identity of the earlier even steps, less one term, is divisible by
  2^N, and it has at most one negative coefficient. On the grid of
  the starts of the blocks this is data that clause (a) of L13555
  excludes, with the even steps of the last block left out of the
  budget. Clause (b) applies clause (a) to the window that ends with
  the long block. Complete on the page apart from L13555.
tags: []
sources: []
created: 2026-12-03T14:35:04Z
updated: 2026-12-03T14:35:04Z
---

# theory/g2_divergence/L13564_terminal_gap_even_step_floor/_proof

[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|..]]

This page proves
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564]].
It is author-recorded. It uses
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (tier 0)]]:
its clause (a) as stated, and from
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_proof|its proof page]]
Lemma 2.1 (a stride), Lemma 2.2 (weights) and identity (3.1) with
every sign $+1$, which are proved there without its clause (a).

$T$ is the shortcut map, $E_t(n)$ counts the even terms among
$n,T(n),\dots,T^{t-1}(n)$, $b(n)$ is the bit length of $n\ge1$,
$q=2/3$, $\alpha=\log_23<317/200$, $\delta=\alpha-1<3/5$, $Q=2^{20}$,
$\eta=2^{-32}$ and $w=10^{-4}$. Among the first $N$ terms, a **gap**
is a maximal block of consecutive even terms; $\rho$ is the number of
gaps; and $G_{\rm end}$ is the length of the gap that holds the last
term $T^{N-1}(n)$, or 0 if that term is odd.

## 1. Clause (a)

Let $n\ge1$ and let $N\ge2^{1000}$ be an integer with
$N\ge5(1+b(n))$. Put $L=\log_2N$ and $e'=E_N(n)-G_{\rm end}$, and
suppose that

$$
\rho\le\frac L{100}\qquad\text{and}\qquad e'\le2.25\cdot10^{-7}\,N\,2^{-20\rho}.
$$

**The identity.** Let the gaps be numbered $\gamma=1,\dots,\rho$ in
order, the gap $\gamma$ starting at the position $\sigma_\gamma$, of
length $g_\gamma$, with $j_\gamma$ even terms before it. Put
$s=N-G_{\rm end}$; the even terms before the position $s$ number
$e'$, and they are the terms of the gaps $\gamma\le\rho'$, where
$\rho'=\rho-1$ if $G_{\rm end}>0$ and $\rho'=\rho$ otherwise. With
$y_i=T^i(n)+1$, identity (3.1) of the proof of L13555 for the first
$s$ steps, and $3q=2$ inside each gap, give

$$
2^s3^{-(s-e')}\,y_s=y_0+\Sigma,\qquad
\Sigma=\sum_{\gamma\le\rho'}3^{j_\gamma}q^{\sigma_\gamma}\,(2^{g_\gamma}-1)\ \ge0 .   \tag{1.1}
$$

If $G_{\rm end}=0$, put $C=y_0+\Sigma$. Then $s=N$ and
$C=2^N3^{-(N-e')}y_N\in2^N\mathbb Z_{(2)}$, and $C\ge y_0$.

If $G_{\rm end}>0$, the term $p=T^s(n)=y_s-1$ starts the last gap,
so $\sigma_\rho=s$ and $j_\rho=e'$. The next $G_{\rm end}$ terms are
$p,p/2,\dots$, all even, so $2^{G_{\rm end}}$ divides $p$, and
$p\ge2$. Subtract $2^s3^{-(s-e')}=3^{e'}q^s$ from (1.1) and put

$$
C=y_0+\Sigma-3^{e'}q^s=2^s3^{-(s-e')}\,p\ \in\ 2^{s+G_{\rm end}}\mathbb Z_{(2)}=2^N\mathbb Z_{(2)} .   \tag{1.2}
$$

As $C=\tfrac p{p+1}\,(y_0+\Sigma)$ and $p\ge2$,
$C\ge\tfrac23\,y_0$.

**The grid.** Apply Lemma 2.1 of that proof with $h=\rho$ to the
positions $\sigma_1,\dots,\sigma_\rho$, which lie in $[0,N]$. It
gives $m=100g$ with $g\le Q^\rho$, $d=\lfloor N/m\rfloor\ge N/(2m)$,
and $\sigma_\gamma=dl_\gamma+u_\gamma$ with $0\le l_\gamma\le m$ and
$|u_\gamma|\le2d/Q$. Let $R$ be the largest $|u_\gamma|$, $B=6^R$,
$Z=B\,(n+1)$,

$$
S(X)=\sum_{\gamma\le\rho'}B\,3^{j_\gamma}\,(2^{g_\gamma}-1)\,q^{u_\gamma}X^{l_\gamma}
\;-\;[G_{\rm end}>0]\;B\,3^{e'}q^{u_\rho}X^{l_\rho},
$$

and $\beta=\lceil4R+2e'+\log_2(\rho+1)\rceil$. By Lemma 2.2 each
$B\,3^jq^u$ here is a positive integer at most $9^R3^j$. So the
coefficients are integers; those of the sum are below
$9^R3^{j_\gamma}2^{g_\gamma}\le9^R3^{e'}$, because
$j_\gamma+g_\gamma\le e'$ for $\gamma\le\rho'$, and the last one is
at most $9^R3^{e'}$ in absolute value. Terms with one exponent add
up to at most $\rho\,9^R3^{e'}\le2^\beta$ in absolute value. The
degree is at most $m$, and at $x=q^d$, by (1.1) and (1.2),

$$
Z+S(x)=B\,C\in2^{dm}\mathbb Z_{(2)},\qquad Z+S(x)\ge\tfrac23\,Z .
$$

**The conditions of L13555 (a).** Take its $s=1$ and $\kappa=1$, so
that (i) and (ii) hold.

*The height.* As in the proof of L13557 (a): $n+1\le2^{b(n)}$,
$b(n)<N/5<m(d+1)/5$ and $\log_2B=(1+\alpha)R$ give

$$
\frac{\log_2Z}{md}\le\frac{1+\eta}5+\frac{2(1+\alpha)}{100\,Q}<0.2001 ,
$$

and $\kappa/d=1/d\le0.001\,m$, because $m\ge100$ and
$d\ge N^{4/5}/200\ge10$. This is (iv).

*The budget.* $m\le100\,Q^\rho$ gives $d\ge N\,2^{-20\rho}/200$, so
$e'/d\le200\cdot2.25\cdot10^{-7}=0.000045$. With
$\log_2(\rho+1)+1\le L+10$ and $(L+10)/d<\eta$,
$\beta/d\le8/Q+0.00009+\eta$. With
$K=\lceil m(\beta+\log_2(2m+2))+1\rceil$, and $\log_2(2m+2)$,
$\log_2(4(m+1))+4$ at most $L+10$,

$$
\frac{K+\beta+\log_2(4(m+1))+2}{md}
\le1.01\,\frac\beta d+2\eta
\le1.01\Bigl(\frac8Q+0.00009+\eta\Bigr)+2\eta<0.0000987<w .
$$

This is (iii).

So $m\ge100$ is divisible by 100, $d\ge2$, $Z\ge1$ is an integer,
$S$ has integer coefficients of absolute value at most $2^\beta$ and
degree at most $m$, and (i) to (iv) hold. Clause (a) of L13555 says
that there are no such data. $\square$

For $G_{\rm end}=0$ this is the proof of
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|clause (a) of L13557 (tier 0)]].
The one new point is (1.2): stopping at the start of the last gap
turns its $G_{\rm end}$ even steps into divisibility, at the price of
one negative coefficient of size $3^{e'}$ and a factor $2/3$ in the
real size.

## 2. Clause (b)

Let $n\ge1$, let $N\ge2^{1002}$ be an integer with
$N\ge10(1+b(n))$, and let a gap of the first $N$ terms start at the
position $P$ and have length $G$; put $t=P+G\le N$. Let $E_-$ be the
number of even terms before the position $P$, and suppose that

$$
E_-\le\frac{N^{4/5}}{10^7},\qquad t\ge\frac N4,\qquad t\ge5(1+b(n)).
$$

Among the first $t$ terms the gap that holds the last term is the
given one, since the term at $P-1$ is odd or $P=0$. So for the
window of length $t$, the number of gaps is some
$\rho_t\le\rho$, $G_{\rm end}=G$ and $E_t(n)-G_{\rm end}=E_-$. As
$t\ge N/4\ge2^{1000}$ and $t\ge5(1+b(n))$, clause (a) gives

$$
\rho_t>\frac{\log_2t}{100}\qquad\text{or}\qquad E_->2.25\cdot10^{-7}\,t\,2^{-20\rho_t}.
$$

Suppose $\rho_t\le(\log_2N)/101$. Then
$\log_2t\ge\log_2N-2\ge\tfrac{100}{101}\log_2N$, because
$\log_2N\ge202$; so the first alternative fails. And
$2^{-20\rho_t}\ge N^{-20/101}$, so

$$
2.25\cdot10^{-7}\,t\,2^{-20\rho_t}\ \ge\ \frac{2.25}4\cdot10^{-7}\,N^{81/101}
\ \ge\ 10^{-7}N^{4/5}\ \ge\ E_- ,
$$

where the middle step is $N^{1/505}\ge16/9$, which holds because
$2^{1600}<3^{1010}$ gives $(16/9)^{505}<2^{420}\le N$. So the second
alternative fails as well. Hence $\rho_t>(\log_2N)/101$. $\square$

**A gap of length at least $N/4$.** Let $G\ge N/4$. The term
$T^P(n)$ is divisible by $2^G$, so $2^G\le T^P(n)$; and $x+1$ is
multiplied by $3/2$ at an odd step and by less than 1 at an even
step, so $T^P(n)+1\le(3/2)^P(n+1)\le(3/2)^P2^{b(n)}$. Hence
$G<\delta P+b(n)$, and with $b(n)<N/10$ and $\delta<3/5$,

$$
t=P+G>G+\frac{G-b(n)}\delta>\frac N4+\frac53\Bigl(\frac N4-\frac N{10}\Bigr)=\frac N2 .
$$

So $t\ge N/4$, and $t>N/2\ge5(1+b(n))$. $\square$
