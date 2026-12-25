---
name: theory/g1_tower/L15003_linear_loss_implies_linear_floor/_proof
desc: |
  Proof that a linear loss on chains of consecutive anchors gives a
  linear floor for the even steps. The loss A per hop is compared with
  the even gap of the hop, and the height of the chain with the odd
  steps. The cycle 1, 2 bounds the slope from below. For small slopes
  the floor and the height identity force a descent.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/g1_tower/L15003_linear_loss_implies_linear_floor/_proof

***

This page proves [the claim](_index.md). It takes from
[[theory/g1_tower/L1452_fixed_term_run_concentration/_proof|the proof of L1452 the notation of its displays (2) and (4)]],
and from the statement of
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 the hypothesis that the constant of (4) is linear in the number of hops]].
The identities needed are derived here.

## 1. Setting

$T$ is the shortcut map, $\alpha=\log_23$, and $x_t=T^t(n)$ with
$y_t=x_t+1\ge2$. An odd step takes $y$ to $\tfrac32y$. An even step
takes $y$ to $\tfrac12(y+1)=\tfrac12y(1+\tfrac1y)$, and there $x\ge2$,
so $y\ge3$. For $t\ge0$ put
$$
 J_t=\sum_{\substack{s<t\\x_s\text{ even}}}\log_2\Bigl(1+\frac1{y_s}\Bigr),
 \qquad 0\le J_t\le(2-\alpha)E_t, \tag{1}
$$
by $\log_2\tfrac43=2-\alpha$. Multiplying the steps gives
$$
 \log_2y_t=\log_2(n+1)+(\alpha-1)O_t-E_t+J_t. \tag{2}
$$

**The hypothesis on consecutive anchors.** Display (4) of L1452 reads
$K\le\log_2m_0+\sum_l\log_2w_l+\varepsilon\log_2(2^Km_k)+c(k,\varepsilon)$
in the letters of the claim, and $U(\varepsilon,A,B)$ puts $Ak+B$ for
the last term. Let $r_0<\dots<r_k$ be consecutive anchors, with depths
$d_l$ and odd parts $m_l$, and let $g_l\ge1$ be the number of even
steps between the runs of $r_l$ and $r_{l+1}$. In display (2) of L1452,
$A_u=2^G-3^o+C_u$, where $G$ is the length of the stretch, $o$ its
number of odd steps and $C_u$ its carry. Here the stretch has only even
steps, so $G=g_l$, $o=0$, $C_u=0$, and the toll is $w_l=2^{g_l}-1$. Put
$$
 F=\sum_{l=1}^kd_l,\qquad E'=\sum_{l<k}g_l,\qquad
 \delta(g)=g-\log_2(2^g-1)>0 .
$$
The time from $e(r_0)$ to $e(r_k)$ is made of the $k$ gaps and the runs
of $r_1,\dots,r_k$, so $K=F+E'$.

**The height.** Between $r_0$ and $r_k$ there are
$D=d_0+F-d_k$ odd steps and $E'$ even ones. Let $J'$ be the sum of
$\log_2(1+1/y_s)$ over those even steps. Since
$y_{r_k}=2^{d_k}m_k$, $y_{r_0}=2^{d_0}m_0$ and
$D+E'=K+d_0-d_k$, the product of the steps gives
$2^Km_k=3^Dm_0\,2^{J'}$, that is
$$
 \log_2X=\alpha(d_0+F-d_k)+\log_2m_0+J'. \tag{3}
$$

## 2. The loss of one hop against its gap

**Lemma 2.1.** *Let $A^*=\max(A,\alpha)$. For every integer $g\ge1$,*
$$
 A-\delta(g)\le(A^*-1)\,g . \tag{4}
$$

*Proof.* First, $2^g-1\le3^{g-1}$ for $g\ge1$. This is an equality at
$g=1$, and if it holds at $g$, then
$2^{g+1}-1=2(2^g-1)+1\le2\cdot3^{g-1}+3^{g-1}=3^g$. Hence
$\log_2(2^g-1)\le\alpha(g-1)\le A^*(g-1)$. Adding $A^*-g$ to both sides
gives $A^*-\delta(g)\le A^*g-g$, and $A\le A^*$. $\blacksquare$

At $g=2$ the inequality $A-\delta(2)\le2(A-1)$ is $A\ge\log_23$. So
$A^*$ cannot be replaced by $A$ in (4) when $A<\alpha$.

**The chain.** Insert $K=F+E'$, $\log_2w_l=g_l-\delta(g_l)$ and (3) in
the hypothesis, and drop $-\varepsilon\alpha d_k$:
$$
 (1-\varepsilon\alpha)F\le\sum_{l<k}\bigl(A-\delta(g_l)\bigr)
 +\varepsilon J'+(1+\varepsilon)\log_2m_0+\varepsilon\alpha d_0+B .
 \tag{5}
$$
By (4) the sum is at most $(A^*-1)E'$. Since $\delta>0$, it is also at
most $Ak$.

## 3. The floor

Let $n\ge1$ and $t\ge0$, and suppose that some $x_s$ with $s<t$ is odd.
Let $r_0$ be the least such $s$; it is an anchor. Let
$r_0<\dots<r_k$ be all the anchors before $t$. Then:

- The steps before $r_0$ are even, and an even step does not raise
  $y$, because $\tfrac12(y+1)\le y$. So
  $d_0+\log_2m_0=\log_2y_{r_0}\le\log_2(n+1)\le b(n)$.
- The odd steps before $t$ lie in the runs of $r_0,\dots,r_k$, so
  $O_t\le d_0+F$.
- The $k$ gaps end before $t$, so $E'\le E_t$ and $J'\le J_t$.

For $k\ge1$ multiply $O_t\le d_0+F$ by $1-\varepsilon\alpha>0$ and use
(5). The terms at the first anchor add up to
$d_0+(1+\varepsilon)\log_2m_0\le(1+\varepsilon)b(n)\le2b(n)$, since
$\varepsilon<1/\alpha<1$. So
$$
 (1-\varepsilon\alpha)O_t\le\sum_{l<k}\bigl(A-\delta(g_l)\bigr)
 +\varepsilon J_t+2b(n)+B, \tag{6}
$$
and with (4) and $A^*\ge1$
$$
 (1-\varepsilon\alpha)O_t\le(A^*-1)E_t+\varepsilon J_t+2b(n)+B.
 \tag{7}
$$
For $k=0$ both hold with an empty sum, by $O_t\le d_0\le b(n)$. If no
term before $t$ is odd, (7) holds because its left side is 0.

**Proof of (a).** By (1), $\varepsilon J_t\le\varepsilon(2-\alpha)E_t$.
Add $(1-\varepsilon\alpha)E_t$ to both sides of (7). The coefficient of
$E_t$ becomes
$A^*-1+\varepsilon(2-\alpha)+1-\varepsilon\alpha
=A^*-2(\alpha-1)\varepsilon$, so
$$
 (1-\varepsilon\alpha)\,t\le
 \bigl(A^*-2(\alpha-1)\varepsilon\bigr)E_t+2b(n)+B. \tag{8}
$$
The coefficient is positive. Indeed $\varepsilon<1/\alpha$ and
$A^*\ge\alpha$, and $\alpha-2(\alpha-1)/\alpha>0$ because
$\alpha^2-2\alpha+2=(\alpha-1)^2+1>0$. Dividing by it gives (LF$_c$)
with the constant $c$ of (a) and
$B'=\max(2,B)/(A^*-2(\alpha-1)\varepsilon)$. $\blacksquare$

## 4. The cycle of 1 and 2

**Proof of (b).** On the orbit of 1 the anchors are the times 0, 2, 4
and so on. Each has $d=1$, $m=1$, and each gap is 1, so each toll is 1. For
$k+1$ consecutive anchors $K=2k$ and $X=2^{2k}$. The hypothesis reads
$2k\le2\varepsilon k+Ak+B$ for every $k\ge1$, which forces
$A\ge2(1-\varepsilon)$.

Now let $A=2(1-\varepsilon)$ and $\varepsilon\le1-\alpha/2$. Then
$A\ge\alpha$, so $A^*=A$, and the denominator in (a) is
$2-2\varepsilon-2\alpha\varepsilon+2\varepsilon
=2(1-\varepsilon\alpha)$. So $c=\tfrac12$. $\blacksquare$

## 5. Small slopes

Let $\theta=\alpha(1-\varepsilon)-(\alpha-1)A^*>0$. Expanding,
$$
 \theta=(1-\varepsilon\alpha)-(\alpha-1)(A^*-1). \tag{9}
$$
Since $A^*\ge\alpha$, also $\theta<\alpha-(\alpha-1)\alpha
=\alpha(2-\alpha)<1$.

**5.1. Descent.** Fix $Y\ge2$ with
$\eta=\log_2(1+1/Y)\le\theta/2$. Let $n$ and $t$ be such that
$y_s\ge Y$ for every $s<t$. Then $J_t\le\eta E_t$, and (2) with
$y_t\ge1$ and $\log_2(n+1)\le b(n)$ gives
$$
 (1-\eta)E_t\le b(n)+(\alpha-1)O_t. \tag{10}
$$
Multiply (7) by $1-\eta$, which is in $(0,1)$, and use (10):
$$
 (1-\varepsilon\alpha)(1-\eta)O_t\le
 (A^*-1+\varepsilon\eta)\bigl(b(n)+(\alpha-1)O_t\bigr)+2b(n)+B .
$$
By (9) the coefficient of $O_t$, moved to the left, is
$$
 (1-\varepsilon\alpha)(1-\eta)-(\alpha-1)(A^*-1)
 -\varepsilon\eta(\alpha-1)=\theta-\eta(1-\varepsilon)\ge\frac\theta2 .
$$
So $\tfrac\theta2O_t\le(A^*+2)b(n)+B$, where $\varepsilon\eta<1$ was
used. With (10) and $\eta\le\tfrac12$ this bounds $E_t$ too. Hence
there is $C_1$, which depends on $\varepsilon,A,B$ and $Y$, with
$$
 t\le C_1(1+b(n)). \tag{11}
$$

**5.2. No divergent orbit, and a floor above $c_0$.** By (11) at the
start $x_s$ in place of $n$, no orbit has $y_t\ge Y$ from some time $s$
on. So no positive orbit tends to infinity. An orbit that does not tend
to infinity takes values below some bound infinitely often, so it
repeats a value and enters a cycle. By (11) every orbit has a first
time $t^*\le C_1(1+b(n))$ with $y_{t^*}<Y$. The finitely many starts
below $Y$ enter their cycles within some number $P$ of steps. So the
orbit of $n$ is in a cycle from the time
$s^*=t^*+P\le C_2(1+b(n))$ on.

Every cycle has an element with $y<Y$, so there are finitely many. For
a cycle of $N$ elements, $U$ of them odd, the product of $T(x)/x$ over
the cycle is 1. The factor is $\tfrac12$ at an even $x$ and
$\tfrac12(3+\tfrac1x)$ at an odd one, and a cycle has an odd element,
so
$$
 N=\alpha U+\sum_{x\text{ odd}}\log_2\Bigl(1+\frac1{3x}\Bigr)>\alpha U .
 \tag{12}
$$
Its share of even elements, $1-U/N$, therefore exceeds
$1-1/\alpha=c_0$. Let $c>c_0$ be the least of these finitely many
shares and $N_1$ the largest number of elements. For $t\ge s^*$ the
orbit makes at least $(t-s^*)/N-1$ full turns after $s^*$, each with
at least $cN$ even steps, so $E_t\ge c(t-s^*-N_1)$. For $t<s^*$ the
right side is negative. This is (LF$_c$).

**5.3. The least element of a cycle.** Take a cycle as in (12). Its
least element $z$ is odd, since an even element is halved. Let $J_c$ be
the sum of $\log_2(1+1/y)$ over its even elements. By (2) over one
turn, $N-U=(\alpha-1)U+J_c$, so $J_c$ is the sum in (12), and
$$
 J_c\le U\log_2\Bigl(1+\frac1{3z}\Bigr)<\frac{U}{3z\ln2} . \tag{13}
$$
Apply (7) to $n=z$ and $t=jN$, where $O_t=jU$, $E_t=j(N-U)$ and
$J_t=jJ_c$. Divide by $j$ and let $j\to\infty$:
$(1-\varepsilon\alpha)U\le(A^*-1)(N-U)+\varepsilon J_c$. Put in the
value of $N-U$ and use (9):
$$
 \theta U\le(A^*-1+\varepsilon)J_c. \tag{14}
$$
By (9) and $\theta>0$, $A^*-1<(1-\varepsilon\alpha)/(\alpha-1)$. So
$A^*-1+\varepsilon<(1-\varepsilon)/(\alpha-1)$. With (13) and
$(\alpha-1)\ln2=\ln\tfrac32$,
$$
 z<\frac{1-\varepsilon}{3\ln(3/2)\,\theta}<\frac1\theta ,
$$
because $3\ln\tfrac32>3\cdot\tfrac25>1$, by
$\ln\frac{1+w}{1-w}>2w$ at $w=\tfrac15$.

On the cycle $\{1,2\}$ with $A=2(1-\varepsilon)$ and
$\varepsilon\le1-\alpha/2$, display (14) is an equality: there
$\theta=(2-\alpha)(1-\varepsilon)$, $U=1$, $J_c=2-\alpha$ and
$A^*-1+\varepsilon=1-\varepsilon$.

**5.4. The conjecture.** Suppose every positive integer below
$1/\theta$ reaches 1. By 5.2 a positive orbit enters a cycle, and by
5.3 this cycle has an element below $1/\theta$, which reaches 1. So the
cycle is $\{1,2\}$ and the orbit reaches 1. If $\theta\ge2^{-20}$, the
integers in question are below $2^{20}$. The
[[theory/g1_tower/L15003_linear_loss_implies_linear_floor/evidence/_index|evidence checks that each start from 2 to $2^{20}$ reaches a smaller value]],
so by induction each reaches 1. This proves (c). $\blacksquare$

## 6. Admissible slopes

In L13523, $N_t(n)$ is the number of maximal odd runs that start before
$t$, and $\rho(n)$ is the least $t\ge1$ at which $x_t$ is among the
earlier terms, or $\infty$. A real $a\ge0$ is admissible when there are
real $\Lambda,B_0$ with
$O_t(n)\le aN_t(n)+\Lambda\log_2(n+1)+B_0$ for every $n\ge1$ and every
finite $t\le\rho(n)$.

**Proof of (d).** By (b), $A>0$. In (6) the sum is at most
$Ak\le AN_t$. So for every $n$ and $t$
$$
 (1-\varepsilon\alpha)O_t\le AN_t+\varepsilon J_t+2b(n)+B; \tag{15}
$$
when no term before $t$ is odd, the left side is 0. Let $t\le\rho(n)$.
The even terms before $t$ are distinct, so their values of $y$ are
distinct odd numbers from 3 on, and
$$
 J_t\le\frac1{\ln2}\sum_{i=1}^{E_t}\frac1{2i+1}
 \le\frac1{2\ln2}\ln(2E_t+1)=\tfrac12\log_2(2E_t+1). \tag{16}
$$
By (2) with $y_t\ge1$ and (1),
$(\alpha-1)E_t\le\log_2(n+1)+(\alpha-1)O_t$. Since
$1/(\alpha-1)<2$, which is $3^2>2^3$, this gives $E_t\le v$ with
$v=O_t+2\log_2(n+1)$.

Let $\kappa>0$ be so small that $\varepsilon\kappa<1-\varepsilon\alpha$.
There is $C_\kappa$ with $\tfrac12\log_2(2v+1)\le\kappa v+C_\kappa$ for
all $v\ge0$. With (15), (16) and $b(n)\le\log_2(n+1)+1$,
$$
 (1-\varepsilon\alpha-\varepsilon\kappa)O_t\le AN_t
 +(2+2\varepsilon\kappa)\log_2(n+1)+2+B+\varepsilon C_\kappa .
$$
So $A/(1-\varepsilon\alpha-\varepsilon\kappa)$ is admissible, and so is
every larger real. As $\kappa\to0$ this covers every
$a>A/(1-\varepsilon\alpha)$. $\blacksquare$

## 7. What the proof uses

- The hypothesis $U(\varepsilon,A,B)$ at one $\varepsilon$, for chains
  of consecutive anchors that begin at the first odd term of an orbit.
  The orbits of all positive integers are needed, with one pair $A,B$.
- No theorem on sums of S-units, and no result of another claim.
- One finite computation, in the last sentence of (c) only.
