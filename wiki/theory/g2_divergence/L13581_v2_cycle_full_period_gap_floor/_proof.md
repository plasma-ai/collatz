---
name: theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_proof
desc: |
  Proof of L13581: explicit L328 upper bounds K < 100 m S_m and
  n < 273 m alpha^m for all m >= 1, and full-period gap lower bound across
  all starting phases for N >= max(n, 4).
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-07T08:23:06Z
---

# theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_proof

[[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|..]]

***

Let $\alpha=\log_2 3$ and $S_m=(\alpha^m-1)/(\alpha-1)$. Write the
cycle's parity word as $m\ge1$ maximal odd runs and even gaps
$O^{k_1}E^{l_1}\cdots O^{k_m}E^{l_m}$ ($k_i,l_i\ge1$), with
$K=\sum_{i=1}^m k_i$, period $n=K+\sum_{i=1}^m l_i\ge2$, and
$\Lambda=n\ln 2-K\ln 3>0$.

## 1. Explicit bounds $K<100\,m S_m$ and $n<273\,m\alpha^m$ (clause 1)

As derived from `(V2)` (for example in the proof of
[[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_proof|L13579 Section 1]]),
every `(V2)` positive rational cycle satisfies $0<\Lambda<m/x_{\min}\le m$
and $K\le S_m\log_2(x_{\min}+1)<S_m\log_2(1+m/\Lambda)$. In particular
$n=(K\ln 3+\Lambda)/\ln 2<\alpha K+m/\ln 2$. By
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]],
$\Lambda=(K\ln 2)|n/K-\log_2 3|>(\ln 2/360)K^{-133/10}$, so

$$
K<S_m\log_2\!\left(1+\frac{360}{\ln 2}\,m K^{133/10}\right).
\tag{1}
$$

We prove $K<100\,m S_m$ for every $m\ge1$.

**Case $m=1$.** Here $S_1=1$. Put
$f(K):=K-\log_2(1+(360/\ln 2)K^{133/10})$. For all $K\ge97$,

$$
f'(K)>1-\frac{13.3}{K\ln 2}\ge 1-\frac{13.3}{97\ln 2}>0.8>0,
$$

and direct 100-digit evaluation (`evidence/main.py`) gives $f(97)>0$.
Hence $f(K)>0$ for all $K\ge97$, so (1) forces $K\le96<100=100\cdot 1\cdot S_1$.

**Case $m\ge2$.** Suppose for contradiction that $K\ge K_0:=100\,m S_m$,
and write $K=\lambda K_0$ with $\lambda\ge1$. Since
$1/(\alpha-1)<1.71$, $\log_2(1.71)<0.78$, and $\log_2\alpha<0.665$, we
have

$$
S_m=\frac{\alpha^m-1}{\alpha-1}<\frac{\alpha^m}{\alpha-1}
<1.71\,\alpha^m<2^{0.665 m+0.78}.
$$

Using $360/\ln 2<520$ and $1+520\,m K_0^{133/10}<521\,m K_0^{133/10}$
(as $m K_0^{133/10}>1$),

$$
\begin{aligned}
\log_2\!\left(1+520\,m K_0^{133/10}\right)
&<\log_2 521+\frac{133}{10}\log_2 100+\frac{143}{10}\log_2 m
  +\frac{133}{10}(0.665 m+0.78)\\
&<9.03+88.37+10.38+14.3\log_2 m+8.85 m\\
&=107.78+14.3\log_2 m+8.85 m.
\end{aligned}
$$

Every intermediate inequality ($\log_2 521<9.03$,
$13.3\log_2 100<88.37$, $13.3\cdot 0.78<10.38$, $13.3\cdot 0.665<8.85$)
is checked in 100-digit arithmetic in `evidence/main.py`. At $m=2$,
$107.78+14.3+17.7=139.78<200=100\cdot 2$, and for $m\ge2$ the
derivative of the right side with respect to $m$ is
$14.3/(m\ln 2)+8.85<19.2<100$. Hence
$\log_2(1+520\,m K_0^{133/10})<100\,m=K_0/S_m$ for all $m\ge2$.

Now for $\lambda\ge1$, $1+520\,m(\lambda K_0)^{133/10}\le\lambda^{133/10}(1+520\,m K_0^{133/10})$
and $\log_2\lambda\le(\lambda-1)/\ln 2$, so

$$
\log_2\!\left(1+520\,m K^{133/10}\right)
\le\log_2\!\left(1+520\,m K_0^{133/10}\right)+\frac{13.3}{\ln 2}(\lambda-1)
<\frac{K_0}{S_m}+100\,m(\lambda-1)=\frac{K}{S_m},
$$

using $13.3/\ln 2<19.2<200\le100\,m$. This contradicts (1). Therefore
$K<100\,m S_m$ for every $m\ge1$.

Consequently $K<(100/(\alpha-1))m\alpha^m$, and since
$\alpha^m\ge\alpha$ for $m\ge1$,

$$
n<\alpha K+\frac{m}{\ln 2}
<\left(\frac{100\alpha}{\alpha-1}+\frac{1}{\alpha\ln 2}\right)m\alpha^m
<273\,m\alpha^m,
$$

where the coefficient bound $<273$ is verified in `evidence/main.py`.

## 2. Full-period gap floor (clause 2)

Let $N\ge\max(n,4)$ and fix any starting point on $C$. Put
$k:=\lfloor N/n\rfloor\ge1$. The first $kn\le N$ terms consist of $k$
full periods of $C$: every period contains $m\ge1$ maximal even gaps.
If the starting phase begins inside an even gap (so that the first and
last terms of the $kn$-term prefix are both even), that cyclic gap is
split into two maximal even blocks at the beginning and end of the
prefix, giving $km+1$ gaps; otherwise the first $kn$ terms contain
exactly $km$ gaps. In every case,

$$
\rho_N\ge\rho_{kn}\ge km=\left\lfloor\frac{N}{n}\right\rfloor m.
$$

Because $\lfloor u\rfloor\ge u/2$ for all $u\ge1$ and $m\ge1$, this
gives $\rho_N\ge\max(m,\,N/(2n))$. Note also that since $N\ge4$,
$\log_2 N\ge2$ and $2\log_2\log_2 N+11.1>0$, while
$1/\log_2\alpha<1.506<2$. We split into three exhaustive cases:

- **Case 1: $n\le N/(4\log_2 N)$.** Then
  $\rho_N\ge N/(2n)\ge 2\log_2 N>(\log_2 N)/\log_2\alpha>(\log_2 N-2\log_2\log_2 N-11.1)/\log_2\alpha$.
- **Case 2: $m\ge 2\log_2 N$.** Then
  $\rho_N\ge m\ge 2\log_2 N>(\log_2 N)/\log_2\alpha>(\log_2 N-2\log_2\log_2 N-11.1)/\log_2\alpha$.
- **Case 3: $n>N/(4\log_2 N)$ and $m<2\log_2 N$.** Combining with
  clause (1) ($n<273\,m\alpha^m$) gives

  $$
  \frac{N}{4\log_2 N}<n<273\cdot(2\log_2 N)\,\alpha^m=546\,(\log_2 N)\,\alpha^m,
  $$

  so $\alpha^m>N/(2184\,(\log_2 N)^2)$. Taking $\log_\alpha=\log_2/\log_2\alpha$
  and using $\log_2 2184<11.1$ (`evidence/main.py`) yields

  $$
  \rho_N\ge m>\frac{1}{\log_2\alpha}\bigl(\log_2 N-2\log_2\log_2 N-11.1\bigr).
  \quad\square
  $$
