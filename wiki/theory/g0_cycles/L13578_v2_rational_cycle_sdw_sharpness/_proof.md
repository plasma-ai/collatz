---
name: theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_proof
desc: |
  Proof of L13578: (V2)-rational Simons-de Weger ceiling, exact head formula
  on single-big-gap words, inductive (V2) criterion for greedy run sequences,
  convergent Weyl-gap lemma, unconditional sharpness for all m >= 1, and
  effective asymptotic exactness >= 1 - 100/m for m >= 650 under L328.
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-09T06:52:00Z
---

# theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_proof

[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|..]]

***

Let $\alpha=\log_2 3$ and $S_m=(\alpha^m-1)/(\alpha-1)$. We first establish
the `(V2)`-rational Simons–de Weger ceiling, and then proceed in six steps:
an exact formula for $y_1$ on single-big-gap words, an inductive `(V2)`
criterion on greedy run sequences, an elementary Weyl-gap lemma for
irrational rotations, a target-interval bound, the unconditional proof of
clause (a), and the `L328` proof of clause (b).

## 0. The `(V2)`-rational Simons–de Weger ceiling

Let a positive rational cycle of $T$ have parity word
$O^{k_1}E^{l_1}\cdots O^{k_m}E^{l_m}$ ($m\ge1$, $k_j,l_j\ge1$), with
heads $x_j$ and $y_j=x_j+1=2^{k_j}a_j$ ($v_2(a_j)=0$). Along each odd run
$x\mapsto(3x+1)/2>x$ strictly increases, while $y=x+1\mapsto\frac32 y$
strictly increases and $v_2(y)$ drops by $1$ per step, so $y/2^{v_2(y)}$
strictly increases. Along each even run $x\mapsto x/2<x$ strictly
decreases, and at every even state $y=x+1>1$ has odd numerator so
$v_2(y)=0$ and $y>2^0$ holds automatically. Hence $x_{\min}=\min_j x_j$
is attained at a head, and `(V2)` ($y\ge 2^{v_2(y)}$ at every cycle
point) holds if and only if $a_j\ge1$ for all $1\le j\le m$.

Assume `(V2)` and relabel cyclically so $x_1=x_{\min}$ (hence
$y_1=x_{\min}+1$). At every head $j$, $a_j\ge1$ gives $2^{k_j}\le y_j$,
so $k_j\le\log_2 y_j$, and $3^{k_j}a_j\ge3>1$. For each $1\le j\le m-1$,
since $l_j\ge1$ ($2^{l_j}\ge2$), $3^{k_j}a_j-1\ge2>0$, $a_j\ge1$, and
$\alpha=\log_2 3>1$,

$$
y_{j+1}=\frac{3^{k_j}a_j-1}{2^{l_j}}+1
\le\frac{3^{k_j}a_j+1}{2}
<3^{k_j}a_j
\le 3^{k_j}a_j^{\alpha}
=(2^{k_j}a_j)^{\alpha}
=y_j^{\alpha}.
$$

By induction, $y_j\le y_1^{\alpha^{j-1}}$ for every $1\le j\le m$ (strict
for $j\ge2$), so $k_j\le\log_2 y_j\le\alpha^{j-1}\log_2 y_1$. Summing
over $1\le j\le m$ gives

$$
K=\sum_{j=1}^m k_j\le\sum_{j=1}^m\alpha^{j-1}\log_2 y_1
=S_m\log_2(x_{\min}+1),
$$

with strict inequality for all $m\ge2$.

## 1. Exact closed form for $y_1$ on single-big-gap words

Fix $m\ge2$, integers $k_1,\dots,k_m\ge1$ with $K=\sum_{j=1}^m k_j$, and
an integer $n$ satisfying $\Delta=2^n-3^K>0$ and
$G:=n-K-(m-1)\ge2$. Set $l_1=\dots=l_{m-1}=1$ and $l_m=G$. Because
$l_m=G\ge2$ is the unique gap of length exceeding $1$, the cyclic
sequence $((k_1,l_1),\dots,(k_m,l_m))$ has no nontrivial cyclic
symmetry, so the unique positive rational cycle following the word
$O^{k_1}E^{l_1}\cdots O^{k_m}E^{l_m}$ is automatically primitive.

At each head $j$ ($y_j=x_j+1=2^{k_j}a_j$), $k_j$ odd steps map $y_j$ to
$3^{k_j}a_j$ and $l_j$ even steps map $y$ via
$y\mapsto(y-1)/2^{l_j}+1$, giving the cycle recurrence

$$
2^{l_j+k_{j+1}}a_{j+1}=3^{k_j}a_j+(2^{l_j}-1)\qquad(j\bmod m).
$$

Eliminating $a_2,\dots,a_m$ iteratively yields the exact identity

$$
\Delta\cdot a_1
=\sum_{j=1}^m 2^{\sum_{r=1}^{j-1}(l_r+k_{r+1})}\,
3^{\sum_{r=j+1}^m k_r}\,(2^{l_j}-1).
$$

Since $l_1\ge1$, the $j=1$ summand $3^{K-k_1}(2^{l_1}-1)$ is odd, while
every summand with $j\ge2$ is divisible by $2^{l_1+k_2}$ and hence even.
Thus $\Delta a_1$ is odd; as $\Delta$ is odd, $v_2(a_1)=0$, and by
cyclic symmetry $v_2(a_j)=0$ for every $1\le j\le m$.

Set $\gamma:=n-K\alpha>0$ and $\delta:=1-3^K/2^n=1-2^{-\gamma}\in(0,1)$.
Multiplying the displayed identity by $2^{k_1}/2^n$ and setting
$K_{\le j}:=\sum_{r=1}^j k_r$:

- For $j=m$: $k_1+\sum_{r=1}^{m-1}(l_r+k_{r+1})=n-G$ and the $3$-exponent
  is $0$, contributing $2^{-G}(2^G-1)=1-2^{-G}$.
- For $1\le j\le m-1$: $l_j=1$ and
  $k_1+\sum_{r=1}^{j-1}(l_r+k_{r+1})=K_{\le j}+j-1$, so the $j$-th term
  equals

  $$
  2^{K_{\le j}+j-1-n}\cdot 3^{K-K_{\le j}}
  =2^{K_{\le j}+j-1-(K\alpha+\gamma)+\alpha(K-K_{\le j})}
  =2^{-\gamma}\cdot 2^{j-1-(\alpha-1)K_{\le j}}.
  $$

Hence exactly

$$
\delta\,y_1=(1-2^{-G})+R,\qquad
R:=2^{-\gamma}\sum_{j=1}^{m-1}2^{j-1-(\alpha-1)K_{\le j}}.
$$

If $k_j\ge4$ for all $1\le j\le m-1$, then
$(\alpha-1)k_j>4\cdot 0.5849>2.339$, so consecutive terms of $R$ decay
by at least $2^{1-2.339}<0.396$, and

$$
0<R<\frac{2^{-(\alpha-1)k_1}}{1-0.396}<2\cdot 2^{-(\alpha-1)k_1}.
$$

Therefore, whenever $G\ge2$ and $k_1,\dots,k_{m-1}\ge4$,

$$
\frac{1-2^{-G}}{\delta}<y_1<\frac{1+2\cdot 2^{-(\alpha-1)k_1}}{\delta}.
\tag{1}
$$

## 2. Inductive `(V2)` criterion and greedy run sequence

Suppose $y_1\ge 2^{k_1}$ and $k_{j+1}\le\lfloor\alpha k_j-1\rfloor$ for
every $1\le j\le m-1$. We show by induction that $y_j\ge 2^{k_j}$
(equivalently $a_j\ge1$) for all $1\le j\le m$. The base $j=1$ holds by
assumption. If $y_j\ge 2^{k_j}$ for some $1\le j<m$, then since $l_j=1$,

$$
y_{j+1}=\frac{(3/2)^{k_j}y_j+1}{2}
>\frac{(3/2)^{k_j}2^{k_j}}{2}
=\frac{3^{k_j}}{2}
=2^{\alpha k_j-1}\ge 2^{k_{j+1}}.
$$

Thus $a_j\ge1$ at every head. In particular $y_j=2^{k_j}a_j\ge2$, so
$x_j=y_j-1\ge1>0$; along odd run $j$ the $t$-th state has
$y^{(t)}=3^t 2^{k_j-t}a_j$ with $v_2(y^{(t)})=k_j-t\ge1$ for
$0\le t<k_j$ (so each of the $k_j$ steps is odd), and at $t=k_j$ the
recurrence rearranges to
$x^{(k_j)}=3^{k_j}a_j-1=2^{l_j}(2^{k_{j+1}}a_{j+1}-1)$, where
$2^{k_{j+1}}a_{j+1}-1$ has odd numerator and odd denominator (since
$k_{j+1}\ge1$ and $v_2(a_{j+1})=0$), so $v_2(x^{(k_j)})=l_j$ and the
rational cycle literally realizes $O^{k_1}E^{l_1}\cdots O^{k_m}E^{l_m}$
under $T$. By Section 0, `(V2)` holds at every point of the cycle and
$x_{\min}+1=\min_j y_j\le y_1$.

Now fix an integer $b\ge6$ and define the greedy sequence $k_1:=b$,
$k_{j+1}:=\lfloor\alpha k_j-1\rfloor$ ($j\ge1$). Put
$c_*:=2/(\alpha-1)\approx 3.41902$. Since $k_{j+1}>\alpha k_j-2$, we
have $k_{j+1}-c_*>\alpha(k_j-c_*)$. Because $b\ge6>c_*$, induction
gives

$$
k_j\ge\alpha^{j-1}(b-c_*)+c_*\qquad(j\ge1).
\tag{2}
$$

In particular $k_j\ge6\ge4$ for all $j\ge1$, and
$K_{\max}(m,b):=\sum_{j=1}^m k_j\ge(b-c_*)S_m+m c_*$. For any integer
$K\in[K_{\max}(m,b)-k_m+1,\,K_{\max}(m,b)]$, replacing $k_m$ by
$k'_m:=K-\sum_{j=1}^{m-1}k_j\in[1,k_m]$ preserves
$1\le k'_m\le\lfloor\alpha k_{m-1}-1\rfloor$ and leaves
$k_1,\dots,k_{m-1}\ge6$ unchanged. Setting $n:=\lceil K\alpha\rceil$
yields $\gamma=n-K\alpha=\{-K\alpha\}\in(0,1)$ and $\Delta=2^n-3^K>0$.

## 3. Elementary convergent Weyl-gap lemma

**Lemma.** Let $p_r/q_r$ be any continued-fraction convergent of
$\alpha=\log_2 3$ ($q_r\ge1$). For every integer $K_0$ and every open
interval $J\subset(0,1)$ of length $|J|\ge 3/q_r$, there exists
$K\in\{K_0,K_0+1,\dots,K_0+q_r-1\}$ such that $\{-K\alpha\}\in J$.

*Proof.* Write $\alpha=p_r/q_r+\theta_r$, where
$|\theta_r|<1/(q_r q_{r+1})\le 1/q_r^2$. Since $\gcd(p_r,q_r)=1$, as
$j$ runs through $0,\dots,q_r-1$ the points
$u_j:=\{-(K_0+j)p_r/q_r-K_0\theta_r\}$ form a rigid translate of
$\{0,1/q_r,\dots,(q_r-1)/q_r\}\pmod 1$. Letting $c$ be the midpoint of
$J$, some $j\in\{0,\dots,q_r-1\}$ satisfies
$\|u_j-c\|_{\mathbb R/\mathbb Z}\le 1/(2q_r)$. Then
$v_j:=\{-(K_0+j)\alpha\}$ satisfies

$$
\|v_j-u_j\|_{\mathbb R/\mathbb Z}=\|j\theta_r\|_{\mathbb R/\mathbb Z}
\le(q_r-1)|\theta_r|<\frac{1}{q_r},
$$

so $\|v_j-c\|_{\mathbb R/\mathbb Z}<3/(2q_r)\le|J|/2$, whence $v_j\in J$.
$\square$

## 4. Target-interval bound

For any $b\ge6$ and $\eta\in(2^{-b-2},1/2)$, define

$$
I(b,\eta):=\left(\frac{1-\eta}{2^b\ln 2},\;
\frac{1-2^{-b-2}}{2^b\ln 2}\right)\subset(0,1).
$$

Suppose $K\in[K_{\max}(m,b)-k_m+1,K_{\max}(m,b)]$ satisfies
$\gamma=\{-K\alpha\}\in I(b,\eta)$ and $G=n-K-(m-1)\ge b+2$. Then:

- Using $1-e^{-u}<u$ for $u=\gamma\ln 2>0$, we get
  $\delta=1-e^{-\gamma\ln 2}<\gamma\ln 2<(1-2^{-b-2})2^{-b}\le(1-2^{-G})2^{-b}$,
  so (1) gives $y_1>2^b=2^{k_1}$, ensuring `(V2)` at all heads by
  Section 2.
- Using $1-e^{-u}>u-\frac12 u^2$ for $u=\gamma\ln 2\in(0,2^{-b})$, we
  get
  $\delta>(1-\eta)2^{-b}-\frac12(2^{-b})^2=(1-\eta-2^{-b-1})2^{-b}$,
  so (1) yields

  $$
  \log_2(x_{\min}+1)\le\log_2 y_1
  <b+\log_2\!\left(\frac{1+2\cdot 2^{-(\alpha-1)b}}{1-\eta-2^{-b-1}}\right).
  \tag{3}
  $$

## 5. Proof of clause (a) (unconditional for all $m\ge1$)

**Case $m\ge14$.** Fix $b=6$, $\eta=1/3$, and the single convergent
$p_8/q_8=1054/665$ of $\alpha=\log_2 3$. Certified 1500-bit
outward-rounded ball-arithmetic verification (`evidence/main.py`)
confirms:

1. $|I(6,1/3)|=(1/3-2^{-8})/(64\ln 2)>0.00742>0.00452>3/665$.
2. For $b=6$, the greedy sequence satisfies $k_{14}=1373\ge665=q_8$ and
   is strictly increasing ($k_{j+1}>k_j$ for $j\ge1$), so the block
   $[K_{\max}(m,6)-q_8+1,\,K_{\max}(m,6)]$ lies inside
   $[K_{\max}(m,6)-k_m+1,\,K_{\max}(m,6)]$ for every $m\ge14$.
3. Every $K$ in this block satisfies $K\ge\sum_{j=1}^{13}k_j+1=2371$,
   and for $m\ge14$,
   $K_{\max}(m,6)-q_8+1>(6-c_*)S_m+m c_*-664>2 S_m+3 m-664$. Since
   $3(\alpha-1)-1>0.754>0$, we have
   $G=n-K-(m-1)>(\alpha-1)K-m>(\alpha-1)(2S_m-664)$ for every $m\ge14$.
   At $m=14$, $S_{14}>1077.57$ gives
   $(\alpha-1)(2S_{14}-664)>872>22=14+8$, and stepping $m\to m+1$ adds
   $2(\alpha-1)\alpha^m>738$ to the left-hand side against $1$ on the
   right-hand side, so $G>m+8>8=b+2$ for all $m\ge14$.
4. By Sections 3 and 4, some $K$ in the block has
   $\{-K\alpha\}\in I(6,1/3)$, giving a primitive $m$-run `(V2)` cycle
   with $\log_2(x_{\min}+1)\le\log_2 y_1<6.8354$ from (3) and
   $K\ge(6-c_*)S_m-664$. Since $S_m\ge S_{14}>1077.57$,

   $$
   \frac{K}{S_m\log_2(x_{\min}+1)}
   >\frac{(6-c_*)-664/S_{14}}{6.8354}>0.287>0.28.
   $$

**Case $1\le m\le 13$.** For each $m\in\{1,\dots,13\}$, `evidence/main.py`
constructs an explicit primitive $m$-run cycle and checks in exact
integer arithmetic that $\Delta>0$, every head numerator $\Delta a_j$ is
odd and satisfies $\Delta a_j\ge\Delta$, the recurrence closes exactly,
the cycle is primitive, `{1, 2}` attains ratio $1$ exactly at $m=1$, and
the certified ball-arithmetic lower bound on the minimum ratio over
$1\le m\le 13$ exceeds $0.399>0.28$. This proves clause (a).

## 6. Proof of clause (b) (asymptotic exactness under `L328`)

Let $L\ge360$ be an integer, and let $q_r$ be the largest convergent
denominator of $\alpha$ with $q_r\le L$. Then $q_{r+1}>L$, and the
CF-denominator control form of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
gives $q_{r+1}<360 q_r^{133/10}$, hence $q_r>(L/360)^{10/133}$. By
Section 3, every block of $L$ consecutive integers $K$ contains an
element with $\{-K\alpha\}\in J$ for every open interval
$J\subset(0,1)$ of length $|J|\ge 3(360/L)^{10/133}$.

Now let $m\ge650$, and set $b:=\lfloor m/25\rfloor\ge26$, $\eta:=1/b$,
and $L:=\lfloor((b-c_*)/b)\alpha^{m-1}\rfloor$.

- **Block containment.** By (2), $k_m>(b-c_*)\alpha^{m-1}$, so
  $L<k_m/b<k_m$, and $[K_{\max}(m,b)-L+1,K_{\max}(m,b)]$ lies inside
  $[K_{\max}(m,b)-k_m+1,K_{\max}(m,b)]$. Also $L>(22/26)\alpha^{649}>10^{120}>360$.
- **Lower bound on $K$ and $G$.** Since
  $\alpha^{m-1}/S_m=(\alpha-1)/(\alpha-\alpha^{1-m})<0.37$, we have
  $L<\alpha^{m-1}<0.37 S_m$. Hence every $K$ in the block satisfies
  $K\ge K_{\max}(m,b)-L>(b-c_*-0.37)S_m>(b-3.79)S_m>22 S_m$. Since
  $S_m>m$ for all $m\ge2$, $(\alpha-1)K>12 m$, so
  $G=n-K-(m-1)>(\alpha-1)K-m+1>11 m>b+2$.
- **Interval width beats the `L328` gap.** Within each block
  $m\in[25b,25b+24]$, $b$ is fixed and $L$ increases with $m$, so
  $W(m):=|I(b,1/b)|/(3(360/L)^{10/133})$ is minimized at the block
  start $m=25b$. Writing $x_b:=((b-c_*)/b)\alpha^{25b-1}$, for $b\ge26$
  we have $x_{b+1}>\alpha^{25}x_b\ge\alpha^{25}L(25b)$ and
  $L(25b)>10^{120}$, so
  $L(25(b+1))=\lfloor x_{b+1}\rfloor>(1-10^{-100})\alpha^{25}L(25b)$.
  Thus $L^{10/133}$ multiplies by at least
  $(1-10^{-100})^{10/133}\alpha^{250/133}>2.3767$, while
  $|I(b,1/b)|=(1-b\cdot 2^{-b-2})/(b 2^b\ln 2)$ multiplies by at least
  $b/(2(b+1))\ge 26/54>0.4814$ (as $1-b\cdot 2^{-b-2}$ increases in $b$
  for $b\ge26$). Since $0.4814\cdot 2.3767=1.14414338>1.144>1$, the
  sequence $W(25b)$ is strictly increasing for $b\ge26$. At $b=26$,
  $m=650$, certified 1500-bit ball-arithmetic verification
  (`evidence/main.py`) confirms $L(650)>10^{120}$,
  $(1-10^{-100})^{10/133}\alpha^{250/133}>2.3767$, block step factor
  $>1.144>1$, and $W(650)>1.008>1$. Hence $W(m)>1$ for every $m\ge650$.
- **Ratio bound.** By Sections 3 and 4, a primitive $m$-run `(V2)` cycle
  exists for every $m\ge650$ and satisfies by (3):

  $$
  \frac{K}{S_m\log_2(x_{\min}+1)}
  \ge\frac{b-3.79}{b+\Delta_b},\qquad
  \Delta_b:=\log_2\!\left(\frac{1+2\cdot 2^{-(\alpha-1)b}}{1-1/b-2^{-b-1}}\right).
  $$

  Using $\ln(1+u)\le u$ and $-\ln(1-v)\le v/(1-v)$ for $b\ge26$, where
  $2b\cdot 2^{-(\alpha-1)b}\le 52\cdot 2^{-26(\alpha-1)}<0.0014$,
  $b\cdot 2^{-b-1}<2\cdot 10^{-7}$, and
  $1-1/b-2^{-b-1}\ge 25/26-2^{-27}>0.96153$, we obtain

  $$
  b\,\Delta_b
  \le\frac{1}{\ln 2}\left(0.0014+\frac{1.000001}{0.96153}\right)
  <1.503<1.55.
  $$

  Therefore, for every $b\ge26$ and $m\in[25b,25b+24]$,

  $$
  \left(1-\frac{b-3.79}{b+\Delta_b}\right)m
  =\frac{3.79+\Delta_b}{b+\Delta_b}\,m
  <\frac{3.79+1.55/b}{b}\,(25b+24)
  \le\left(3.79+\frac{1.55}{26}\right)\left(25+\frac{24}{26}\right)
  <99.8<100.
  $$

  Hence $K/(S_m\log_2(x_{\min}+1))\ge 1-100/m$ for all $m\ge650$.
  Combined with the `(V2)`-rational Simons–de Weger ceiling
  $K/(S_m\log_2(x_{\min}+1))\le 1$ proved in Section 0, the limit as
  $m\to\infty$ equals $1$. $\square$
