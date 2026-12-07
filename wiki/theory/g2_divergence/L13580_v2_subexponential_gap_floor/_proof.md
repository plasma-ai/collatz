---
name: theory/g2_divergence/L13580_v2_subexponential_gap_floor/_proof
desc: |
  Proof of L13580: exclusion of y_0 < 2 and m = 0 under (V2), exact -g_j
  cancellation recursion, analytic supremum of (S_(m+1) + m)/alpha^m at
  m = 4, and solution for m.
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-07T08:23:06Z
---

# theory/g2_divergence/L13580_v2_subexponential_gap_floor/_proof

[[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|..]]

***

Let $\alpha=\log_2 3$ and $S_{m+1}=(\alpha^{m+1}-1)/(\alpha-1)$. Write
$y_t=P_t/q>1$ ($q\ge1$ odd, $\gcd(P_0,q)=1$) and $a_t=P_t-q\ge1$, so
$P_{t+1}=3P_t/2$ at an odd term $x_t$ (even $P_t$) and
$P_{t+1}=(P_t+q)/2$, $a_{t+1}=a_t/2$ at an even term $x_t$ (odd $P_t$,
even $a_t$). Write the parity word of the first $N$ terms as

$$
O^{u_0}E^{g_1}O^{u_1}\cdots E^{g_m}O^{u_m},
$$

where $u_0,u_m\ge0$, $u_1,\dots,u_{m-1}\ge1$, $g_1,\dots,g_m\ge1$, and
$N=u_0+\sum_{j=1}^m(u_j+g_j)$.

## 1. Proof of clause (1): $y_0\ge2$ and $m\ge1$

Suppose for contradiction that $1<y_0<2$. Since `(V2)` at $t=0$ requires
$y_0\ge 2^{v_2(y_0)}$, we must have $v_2(y_0)=0$, so $u_0=0$ and step
$0$ is even (`E`). After an even step,
$y_1=(y_0+1)/2\in(1,y_0)\subset(1,2)$, so again `(V2)` forces
$v_2(y_1)=0$ and step $1$ is even. By induction all $N$ steps are even
(`E^N`), so $2^N\mid a_0=P_0-q$. Because $a_0\ge1$, this gives
$2^N\le a_0<P_0$, contradicting $N\ge 10(1+\log_2 P_0)>\log_2 P_0$.
Hence $y_0=P_0/q\ge2$ and $L_0:=\log_2(P_0/q)\ge1$.

If $m=0$, then all $N$ steps are odd (`O^N`), so $2^N\mid P_0$ and
$2^N\le P_0$, again contradicting $N>\log_2 P_0$. Therefore $m\ge1$.

## 2. Exact $-g_j$ cancellation recursion

For $0\le j\le m$, let $Y_j$ be the value of $y$ at the start of odd
run $j$, set $L_j:=\log_2 Y_j>0$, and let $Y'_j:=(3/2)^{u_j}Y_j$ be the
value of $y$ at the end of odd run $j$. Because odd run $j$ takes $u_j$
consecutive odd steps starting from $Y_j$, we have $v_2(Y_j)\ge u_j$,
so `(V2)` at the start of run $j$ gives $Y_j\ge 2^{v_2(Y_j)}\ge 2^{u_j}$
(and trivially $u_j=0<L_j$ if $u_j=0$). Therefore

$$
u_j\le L_j,\qquad
\log_2 Y'_j=L_j+(\alpha-1)u_j\le\alpha L_j\qquad(0\le j\le m).
$$

Now examine gap $j$ ($1\le j\le m$), of length $g_j\ge1$, mapping
$Y'_{j-1}$ to $Y_j=1+(Y'_{j-1}-1)/2^{g_j}$:

- **Case A: interior gap ($1\le j\le m-1$) or final gap with $u_m\ge1$.**
  Here $u_j\ge1$, so `(V2)` at $Y_j$ gives $Y_j\ge 2^{u_j}\ge2$, whence
  $(Y'_{j-1}-1)/2^{g_j}=Y_j-1\ge1$. Consequently,

  $$
  Y_j=1+\frac{Y'_{j-1}-1}{2^{g_j}}
  \le\frac{2(Y'_{j-1}-1)}{2^{g_j}}
  <\frac{2 Y'_{j-1}}{2^{g_j}},
  $$

  and taking $\log_2$ yields

  $$
  L_j<\log_2 Y'_{j-1}-g_j+1\le\alpha L_{j-1}-g_j+1.
  $$

  Two bounds follow immediately:
  1. Since $g_j\ge1$, $-g_j+1\le0$, so $L_j<\alpha L_{j-1}$. By
     induction, $L_j\le\alpha^j L_0$ for every $0\le j\le m-1$ (and for
     $j=m$ when $u_m\ge1$).
  2. Adding $g_j$ to $u_j\le L_j$ cancels $g_j$ identically:

     $$
     u_j+g_j\le L_j+g_j<\alpha L_{j-1}+1\le\alpha^j L_0+1.
     $$

- **Case B: terminal gap ($j=m$) with $u_m=0$.**
  Write $a'_{m-1}:=q(Y'_{m-1}-1)\in\mathbb Z_{\ge1}$. Since gap $m$
  performs $g_m$ consecutive even steps starting from
  $x'_{m-1}=a'_{m-1}/q$ with odd $q$, we have $2^{g_m}\mid a'_{m-1}$,
  hence $2^{g_m}\le a'_{m-1}<q Y'_{m-1}$. Taking $\log_2$ gives

  $$
  u_m+g_m=g_m<\log_2 q+\log_2 Y'_{m-1}\le\log_2 q+\alpha L_{m-1}
  \le\log_2 q+\alpha^m L_0.
  $$

## 3. Summing and solving for $m$ (clauses 2 and 3)

Summing $u_0\le L_0$ together with the bounds on $u_j+g_j$ for
$1\le j\le m$ gives, in both cases ($u_m\ge1$ using $\log_2 q\ge0$, and
$u_m=0$ using $m-1<m$),

$$
N=u_0+\sum_{j=1}^m(u_j+g_j)
\le\log_2 q+m+\left(\sum_{j=0}^m\alpha^j\right)L_0
=\log_2 q+m+S_{m+1}L_0.
$$

Since $L_0\ge1$ by Section 1, $m+S_{m+1}L_0\le(S_{m+1}+m)L_0$. Put
$c'_0:=1/(\alpha-1)\approx 1.70951$ and write

$$
\frac{S_{m+1}+m}{\alpha^m}=\frac{\alpha}{\alpha-1}+\frac{m-c'_0}{\alpha^m}.
$$

For every integer $m\ge4$, we have $m>2/(\alpha-1)\approx 3.41902$, which
is equivalent to $m+1-c'_0<\alpha(m-c'_0)$, so
$(m+1-c'_0)/\alpha^{m+1}<(m-c'_0)/\alpha^m$. Hence $(S_{m+1}+m)/\alpha^m$
is strictly decreasing for $m\ge4$. Evaluating $m=1,2,3,4$ in 100-digit
arithmetic (`evidence/main.py`) shows the maximum occurs at $m=4$ and
satisfies

$$
\sup_{m\ge1}\frac{S_{m+1}+m}{\alpha^m}=\frac{S_5+4}{\alpha^4}<3.073.
$$

On the other hand, $q<P_0$ and $N\ge 10(1+\log_2 P_0)>10\log_2 P_0$ give
$\log_2 q<N/10$, so $N-\log_2 q>\frac{9}{10}N$. Combining these
inequalities yields

$$
\frac{9}{10}N<3.073\,\alpha^m L_0
\implies
\alpha^m>\frac{9}{30.73}\cdot\frac{N}{L_0}.
$$

Taking $\log_\alpha=\log_2/\log_2\alpha$ and using
$\log_2(9/30.73)/\log_2\alpha>-2.67>-3$ (`evidence/main.py`) gives

$$
m>\frac{1}{\log_2\alpha}\log_2\!\left(\frac{N}{\log_2(P_0/q)}\right)-3,
$$

proving clause (2). Substituting $\log_2(P_0/q)\le N^{1-\varepsilon}$
gives $N/\log_2(P_0/q)\ge N^\varepsilon$ and immediately yields clause
(3). $\square$
