---
name: theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_proof
desc: |
  Proof of the g-free height ceiling, forward-backward repeat separation,
  universal low-complexity denominator floor, and Hamming-2r and signed
  unit-seam bounds on balanced words.
tags: []
sources: []
created: 2026-12-07T08:02:00Z
updated: 2026-12-07T08:02:00Z
---

# theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_proof

***

This is the author-recorded proof of [the claim](_index.md). The exact
$t/|t-1|$ inequalities are self-contained; the explicit logarithmic
forms consume
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]].

## 1. Proof of clause (1): height ceiling and master denominator floor

Let $w\in\{0,1\}^n$ be primitive of weight $K$ ($1\le K<n$) with
$\Delta=2^n-3^K\ne0$, $g=\gcd(n,K)$, $p=n/g$, $k=K/g$, and
$t=2^{p/k}/3=2^{n/K}/3\ne1$.

**Step 1 (Rotation invariance and scaled integer states).** Expanding
$\rho(\sigma w)$ by the first letter $w_0\in\{0,1\}$ gives

$$
2\rho(\sigma w)=3^{w_0}\rho(w)+w_0\Delta.
$$

Because $\gcd(6,\Delta)=1$, $\gcd(|\Delta|,\rho(\sigma^s w))$ is
independent of $s$. Set $X_s:=q(w)x_s\in\mathbb{Z}$. Since
$\rho(\sigma^s w)>0$ for every $s$, every $X_s$ is a nonzero integer
having the sign of $\Delta$, with

$$
2X_{s+1}=3^{w_s}X_s+w_s q(w),\qquad
|x_{s+1}|=\frac{|x_s|}{2}\ \text{when }w_s=0.
$$

Since $q(w)\mid|\Delta|$ is odd, $w_s=0$ forces $X_s$ even and $w_s=1$
forces $3X_s+q(w)$ even, hence $X_s$ odd; thus $w_s\equiv X_s\pmod2$
for all $s$.

**Step 2 (Exact $g$-free height ceiling).** If $w_{s-1}=0$, then
$|x_s|=|x_{s-1}|/2<|x_{s-1}|\le H(w)$. Since $1\le K<n$, $H(w)$ is
attained at some index $s\equiv P_i+1\pmod n$ immediately following a
letter $1$. In $\sigma^{P_i+1}w$, the $K$ ones lie at
$P_{i+j}-P_i-1\in\{0,\dots,n-1\}$ ($1\le j\le K$), so

$$
\rho(\sigma^{P_i+1}w)=\sum_{j=1}^{K}3^{K-j}2^{P_{i+j}-P_i-1}.
$$

By definition of $D_+(w)$, $P_{i+j}-P_i-1\le j(n/K)+D_+(w)-1$ for every
$1\le j\le K$. Since $3^{K-j}2^{jn/K}=3^K t^j$ and
$|\Delta|=3^K|t^K-1|$,

$$
|x_{P_i+1}|=\frac{\rho(\sigma^{P_i+1}w)}{|\Delta|}
\le\frac{2^{D_+(w)-1}\cdot 3^K\sum_{j=1}^K t^j}{3^K|t^K-1|}
=2^{D_+(w)-1}\frac{t(t^K-1)/(t-1)}{|t^K-1|}
=2^{D_+(w)-1}\frac{t}{|t-1|}.
$$

Here $g=\gcd(n,K)$ cancels identically because $t=2^{p/k}/3$.

To bound $t/|t-1|$: if $t>1$, then $\ln t>0$ and $t-1=e^{\ln t}-1>\ln t$,
so $t/(t-1)=1+1/(t-1)<1+1/\ln t$; if $t<1$, then $\ln(1/t)>0$ and
$1/t-1>\ln(1/t)$, so $t/(1-t)<1/\ln(1/t)<1+1/|\ln t|$. In both cases
$t/|t-1|<1+1/((\ln 2)|p/k-\theta|)$.

By L328, $|p/k-\theta|>1/(360 k^{143/10})$. Using $\ln 2>0.693147$ gives
$360/\ln 2<520$, and since $k\ge1$,

$$
\frac{1}{2}\left(1+\frac{360}{\ln 2}k^{143/10}\right)
<\frac{1+520k^{143/10}}{2}\le\frac{521}{2}k^{143/10}<261 k^{143/10}.
$$

Since $\log_2 261<8.03$, this establishes the height ceiling.

**Step 3 (Forward-backward repeat separation).** Let $0\le s<s'<n$
attain $\ell_{\mathrm{sep}}(w)$, with forward agreement $L=L_{s,s'}$
containing $a$ ones and backward agreement $M$ containing $b=b_{s,s'}$
ones. First, $X_s\ne X_{s'}$: otherwise $w_r\equiv X_r\pmod2$ and the
deterministic recurrence $2X_{r+1}=3^{w_r}X_r+w_r q(w)$ force
$\sigma^s w=\sigma^{s'} w$ by induction, contradicting primitivity.

Subtracting the $L$-step affine recurrences along the common forward
prefix gives $2^L(X_{s+L}-X_{s'+L})=3^a(X_s-X_{s'})$, so
$2^L\mid(X_s-X_{s'})$. Subtracting the $M$-step recurrences along the
common backward suffix gives $2^M(X_s-X_{s'})=3^b(X_{s-M}-X_{s'-M})$,
so $3^b\mid(X_s-X_{s'})$. Hence $2^L 3^b\mid(X_s-X_{s'})$. Because
$X_s$ and $X_{s'}$ are distinct nonzero integers of the same sign,

$$
2^L 3^b\le|X_s-X_{s'}|<\max(|X_s|,|X_{s'}|)\le q(w)H(w).
$$

Taking base-2 logarithms gives
$\log_2 q(w)>L+\theta b-\log_2 H(w)=\ell_{\mathrm{sep}}(w)-\log_2 H(w)$,
completing clause (1). $\qquad\blacksquare$

## 2. Proof of clause (2): universal low-complexity floor

If $p_w(L)<n$, then by pigeonhole among the $n$ starting positions
$0\le s<n$, two distinct starts share the same length-$L$ cyclic factor,
so $\ell_{\mathrm{rep}}(w)\ge L$ and clause (1) gives the first
inequality.

For the linear bound, put $L=\lceil(n-B)/C\rceil-1\ge(n-B)/C-1$. Then
$CL+B<n$, so $p_w(L)<n$ whenever $L\ge1$, and the strict inequality of
clause (1) gives

$$
\log_2 q(w)>\left(\frac{n-B}{C}-1\right)-\delta n
-\frac{143}{10}\log_2(K/g)-8.03
=\left(\frac{1}{C}-\delta\right)n-\frac{143}{10}\log_2(K/g)
-\frac{B+1}{C}-9.03.
$$

If $L\le0$, then $(n-B)/C\le1$, so $(1/C-\delta)n-(B+1)/C-9.03<0\le\log_2 q(w)$
and the bound holds trivially. $\qquad\blacksquare$

## 3. Proof of clause (3): perturbations of balanced words

Fix coprime $n>K\ge1$ with $\Delta\ne0$. Because $\gcd(n,K)=1$, every
weight-$K$ word $w\in\{0,1\}^n$ is primitive (a nontrivial rotational
symmetry of order $d>1$ would force $d\mid\gcd(n,K)$).

**Step A (Factor complexity of $w_{\mathrm{bal}}$ and repeat lower
bounds).** In $w_{\mathrm{bal}}$, position $s\pmod n$ holds a $1$ iff
$s=\lfloor in/K\rfloor$ for some $i$, iff $sK\le in<(s+1)K$, iff
$y_s:=(-sK\bmod n)\in\{0,\dots,K-1\}$. Thus $w_{\mathrm{bal},s+m}=1$
iff $(y_s-mK\bmod n)<K$. For $0\le m<l$, each indicator is a circular
arc on $\mathbb{Z}/n\mathbb{Z}$ with endpoints $mK$ and $(m+1)K\pmod n$.
The union of all endpoints is $\{0,K,2K,\dots,lK\}\pmod n$, at most
$l+1$ points partitioning $\mathbb{Z}/n\mathbb{Z}$ into at most $l+1$
arcs on each of which the length-$l$ factor is constant. Hence
$p_{w_{\mathrm{bal}}}(l)\le l+1$ for every $1\le l<n$.

- *Clause (3a):* Let $S\subset\mathbb{Z}/n\mathbb{Z}$ ($|S|\le 2r$) be
  the sites where $w$ differs from $w_{\mathrm{bal}}$. A start $s$ whose
  length-$l$ factor meets $S$ lies in $\bigcup_{u\in S}\{u-l+1,\dots,u\}$,
  of size at most $2rl$. The remaining at least $n-2rl$ starts agree
  with $w_{\mathrm{bal}}$ over length $l$. Whenever $n-2rl>l+1$, i.e.
  $(2r+1)l<n-1$, two distinct starts share the same length-$l$ factor of
  $w$. The largest such $l$ is $\lceil(n-1)/(2r+1)\rceil-1$.
- *Clause (3b):* Each unit move flips two adjacent sites $\{u,u+1\}$,
  intersecting the length-$l$ factor at $s$ for at most $l+1$ values of
  $s$. At most $r(l+1)$ starts are affected; whenever $n>(r+1)(l+1)$,
  two distinct starts share the same length-$l$ factor, giving
  $\ell_{\mathrm{rep}}(w)\ge\lceil n/(r+1)\rceil-2$.

**Step B (Discrepancy bounds).** For any $x\in\mathbb{Z}$, the number of
indices $i\in\mathbb{Z}$ with $\lfloor in/K\rfloor<x$ is the number of
$i$ with $in/K<x$, namely $i\le\lceil xK/n\rceil-1$. On any cyclic
interval $[a,b)$ of length $b-a\le n$, the number of ones of
$w_{\mathrm{bal}}$ is

$$
O_{w_{\mathrm{bal}}}(a,b)=\left\lceil\frac{bK}{n}\right\rceil
-\left\lceil\frac{aK}{n}\right\rceil>\frac{(b-a)K}{n}-1.
$$

Under (3a), $w$ has weight $K$ and differs from $w_{\mathrm{bal}}$ by at
most $r$ deletions and $r$ insertions of ones modulo $n$; since
$b-a\le n$ covers each residue at most once,
$O_w(a,b)\ge O_{w_{\mathrm{bal}}}(a,b)-r>(b-a)K/n-(r+1)$. Applying this
to $[P'_i,P'_{i+j})$ ($0\le i<K$, $1\le j\le K$), where
$O_w(P'_i,P'_{i+j})=j$, gives
$j>(P'_{i+j}-P'_i)K/n-(r+1)$, so $P'_{i+j}-P'_i-jn/K<(r+1)n/K$ and
$D_+(w)<(r+1)n/K$. Substituting into clause (1) proves (3a).

Under (3b), $|d_i|\le1$ gives
$P'_{i+j}-P'_i=\lfloor(i+j)n/K\rfloor-\lfloor in/K\rfloor+(d_{i+j}-d_i)<jn/K+3$,
so $D_+(w)<3$ and $2^{D_+(w)-1}<4$. In clause (1),
$261\cdot 2^3=2088<2^{11.028}$, and subtracting $2$ from
$\ell_{\mathrm{rep}}(w)\ge n/(r+1)-2$ gives $11.028+2=13.028$, proving
(3b). $\qquad\blacksquare$
