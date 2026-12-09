---
name: theory/g2_divergence/L13586_arbitrary_width_band_residence/_proof
desc: |
  Self-contained proof of L13586: run and envelope lemmas, band confinement
  of rising odd transitions, telescoping envelope count for arbitrary real
  width W > 1, and H1 logarithmic-residence corollary.
tags: []
sources: []
created: 2026-12-07T09:24:43Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13586_arbitrary_width_band_residence/_proof

[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|..]]

***

## 1. Run and envelope preliminaries

For an orbit $x_t=T^t(x_0)$ ($x_0\ge1$), write $d_t=d(x_t)=v_2(x_t+1)$
and $G_t=G(x_t)=\max_{j\ge0}(3d_{t+j}-2j)$.

**Lemma 1 (Runs).** If $x$ is even, $d(x)=0$. If $x$ is odd,
$T(x)+1=\frac32(x+1)$, so $d(T(x))=d(x)-1$. Hence for odd $z\ge1$,
$e(z)=1$ if and only if $d(z)\ge2$, in which case
$O(z)=(3z+1)/2>\frac32 z$ and $d(O(z))=d(z)-1$.

*Proof.* When $x$ is even, $x+1$ is odd so $d(x)=0$. When $x$ is odd,
$T(x)+1=(3x+3)/2$, giving $v_2(T(x)+1)=v_2(x+1)-1$. Moreover $T(z)$ is
odd precisely when $e(z)=1$, which is equivalent to $d(T(z))\ge1$, i.e.
$d(z)\ge2$. $\square$

**Lemma 2 (Envelope).** (i) The maximum defining $G(x)$ is attained and
satisfies $0\le 3d(x)\le G(x)\le 3\log_2(x+1)$. (ii)
$G_t=\max(3d_t,G_{t+1}-2)$. (iii) The increment $G_t+2-G_{t+1}$ equals
$0$ when $t$ is not pd, lies in $[0,5]$ when $t$ is pd and $x_t$ is
odd, and lies in $[0,2]$ when $t$ is pd and $x_t$ is even.

*Proof.* (i) For every positive integer $x$, $T(x)+1\le\frac32(x+1)$,
so $x_{t+j}+1\le(3/2)^j(x_t+1)$ and
$d_{t+j}\le\log_2(x_{t+j}+1)\le\log_2(x_t+1)+j(\log_2 3-1)$. Thus
$3d_{t+j}-2j\le 3\log_2(x_t+1)-(5-3\log_2 3)j$. Since $3^3=27<32=2^5$,
we have $5-3\log_2 3>0$, so the terms tend to $-\infty$ as $j\to\infty$;
hence the maximum is attained, bounded above by $3\log_2(x_t+1)$, and
at least its $j=0$ term $3d_t\ge0$. (ii) Separating $j=0$ from
$j\ge1$ gives $G_t=\max(3d_t,G_{t+1}-2)$. (iii) By (ii),
$G_t+2-G_{t+1}\ge0$, with equality when $G_t>3d_t$ ($t$ not pd). If $t$
is pd and $x_t$ is odd, Lemma 1 gives
$G_{t+1}\ge 3d_{t+1}=3d_t-3=G_t-3$, so $G_t+2-G_{t+1}\le5$. If $t$ is
pd and $x_t$ is even, $G_t=3d_t=0$ and $G_{t+1}\ge0$, so
$G_t+2-G_{t+1}\le2$. $\square$

## 2. Proof of clause (a)

Fix a real $W>1$, $m=\lceil\log_{3/2}W\rceil\ge1$, a band system
$1\le L_1<\cdots<L_J$ of width $W$ below $X$ ($L_{j+1}\ge 2WL_j$,
$WL_J\le X$), and a stretch of $N\ge0$ consecutive odd values
$z_1,\dots,z_N$ of an orbit of $O$. Notice $X\ge WL_J\ge WL_1>1$, so
$\log_2(X+1)>1$ and therefore
$3\log_2(X+1)+5m-6>3+5-6=2>0$.

**Step 1 (Rising steps stay in one band).** Suppose $z,O(z)\in U$ and
$O(z)>z$, with $z\in[L_j,WL_j)$. Since $z$ is a positive odd integer,
$O(z)\le(3z+1)/2\le 2z<2WL_j$. If $j<J$, then $2WL_j\le L_{j+1}$, and
if $j=J$, there is no higher band. As $O(z)>z\ge L_j$ and $O(z)\in U$,
$O(z)$ must belong to the same band $[L_j,WL_j)$.

**Step 2 (Trivial cases).**

- If no value of the stretch lies in $U$ (including $N=0$), then
  $D_{\mathrm{in}}=0$ and $D_{\mathrm{out}}=N$, so the right-hand side
  exceeds $2N+2>2N$.
- Otherwise, let $u\le v$ be the $T$-times of the first and last odd
  values of the stretch in $U$. If $u=v$, then $D_{\mathrm{in}}=0$ and
  $D_{\mathrm{out}}=N-1$, so
  $2N=2D_{\mathrm{out}}+2<2D_{\mathrm{out}}+3\log_2(X+1)+5K_m+5m-6$.

**Step 3 (Envelope telescope for $u<v$).** Assume $u<v$. Let $[u,v)$
contain $n_1$ odd $T$-values (of which $n_{\mathrm{pd}}$ are pd) and
$n_0$ even $T$-values. Because $x_u$ and $x_v$ are the first and last
odd values of the stretch in $U$, the odd values in $[u,v)$ are
precisely the $N-D_{\mathrm{out}}-1$ odd values from $x_u$ up to the
odd value immediately preceding $x_v$, so $n_1=N-D_{\mathrm{out}}-1$.

Summing Lemma 2(iii) over $u\le t<v$ yields

$$
2(n_1+n_0)+G_u-G_v=\sum_{t=u}^{v-1}(G_t+2-G_{t+1})\le 5n_{\mathrm{pd}}+2n_0.
$$

Because $x_u$ is odd, $d(x_u)\ge1$ and $G_u\ge 3d(x_u)\ge3$. Because
$x_v\in U$ satisfies $x_v<X$, Lemma 2(i) gives
$G_v\le 3\log_2(x_v+1)\le 3\log_2(X+1)$. Cancelling $2n_0$ yields

$$
5n_{\mathrm{pd}}\ge 2n_1+3-3\log_2(X+1).
$$

**Step 4 (Bounding deep odd values in $[u,v)$).** Let $x_t$ ($u\le t<v$)
be odd with $d(x_t)\ge m+1$. Iterating Lemma 1 $m$ times shows that
$z^{(0)}=x_t, z^{(1)}=O(z^{(0)}),\dots,z^{(m)}=O^m(z^{(0)})$ all
satisfy $e(z^{(r)})=1$ and $z^{(r+1)}>\frac32 z^{(r)}$ for $0\le r<m$.
Hence

$$
z^{(m)}>\left(\frac32\right)^m z^{(0)}\ge W z^{(0)}.
$$

If all $m+1$ odd values $z^{(0)},\dots,z^{(m)}$ belonged to $U$, Step 1
would confine all of them to the single band $[L_j,WL_j)$ containing
$z^{(0)}$, giving $z^{(m)}<WL_j\le W z^{(0)}$, a contradiction. Thus
every odd $x_t$ in $[u,v)$ with $d(x_t)\ge m+1$ falls into one of two
cases:

1. $z^{(m)}$ occurs at a $T$-time at most $v$. Then $z^{(0)},\dots,z^{(m)}$
   all lie in $[u,v]$, and since $x_u,x_v\in U$, at least one of these
   $m+1$ consecutive odd values lies strictly between $u$ and $v$ and
   outside $U$ (one of the $D_{\mathrm{in}}$ interior outside values).
2. $z^{(m)}$ occurs at a $T$-time strictly after $v$.

Each of the $D_{\mathrm{in}}$ interior outside values can appear among
$\{z^{(0)},\dots,z^{(m)}\}$ for at most $m+1$ odd starts $x_t$. An odd
start $x_t$ in $[u,v)$ has $z^{(m)}$ strictly after $v$ only if it is
among the last $m-1$ odd values strictly before $v$ (when $m=1$, the
odd value immediately before $v$ has $z^{(1)}=x_v$, so $0=m-1$ starts
exceed $v$). Therefore at most $(m+1)D_{\mathrm{in}}+(m-1)$ odd values
in $[u,v)$ have depth at least $m+1$.

**Step 5 (Combination).** Every odd pd value in $[u,v)$ with depth at
most $m$ is counted in $K_m$, so

$$
K_m\ge n_{\mathrm{pd}}-(m+1)D_{\mathrm{in}}-(m-1).
$$

Multiplying by $5$ and substituting Step 3 with $n_1=N-D_{\mathrm{out}}-1$
gives

$$
5K_m\ge 2(N-D_{\mathrm{out}}-1)+3-3\log_2(X+1)-5(m+1)D_{\mathrm{in}}-5(m-1).
$$

Rearranging yields

$$
2N\le 5(m+1)D_{\mathrm{in}}+2D_{\mathrm{out}}+3\log_2(X+1)+5K_m+5m-6.
$$

Since $D_{\mathrm{in}}+D_{\mathrm{out}}=D_0$ and $5(m+1)>2$, replacing
$2D_{\mathrm{out}}$ by $5(m+1)D_{\mathrm{out}}$ gives the second
inequality of clause (a).

## 3. Proof of clause (b)

Under `H1`, the set of odd pd times of the orbit with depth at most $m$
is finite, of cardinality $K_0(m)$, so $K_m\le K_0(m)$ on every stretch.
When $D_0\le\frac{2-\varepsilon}{5(m+1)}N$, clause (a) yields

$$
2N\le(2-\varepsilon)N+3\log_2(X+1)+5K_0(m)+5m-6,
$$

and subtracting $(2-\varepsilon)N$ and dividing by $\varepsilon$ gives
clause (b). $\square$
