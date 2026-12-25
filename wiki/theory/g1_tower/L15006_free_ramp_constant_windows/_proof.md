---
name: theory/g1_tower/L15006_free_ramp_constant_windows/_proof
desc: |
  The state at the start of a run is bounded above by the start and
  the prefix, at alpha - 1 bits per odd step. One nonzero integer of
  binary valuation V, built on a ladder of run lengths, bounds it
  below and reads only the runs whose terms reach V. The ladder of
  2n + 2 runs is a case. On the free ramp the two bounds meet on
  windows of ratio above sqrt((1 + c*)(1 + 3c*)).
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/g1_tower/L15006_free_ramp_constant_windows/_proof

***

This is the proof of
[[theory/g1_tower/L15006_free_ramp_constant_windows/_index|L15006]],
with the notation of its statement: $T$, $\alpha=\log_23$, the run
lengths $r_l$, the states $x_s$, $V$ and $\Phi(d,\kappa,n)$. The proof
uses no other claim. The construction of section 3 is that of
[[theory/g1_tower/L12060_finite_ladder_source_height/_index|L12060, the lower bound on the start of an arithmetic ladder of runs]]
at $m=0$, written out in full for a shortened ladder.

## 1. One run, the transport and the 2-adic identity

Let $X$ be a positive integer with run lengths $\rho_0,\rho_1,\dots$
and let $X_l$ be its state at the start of run $l$. Put
$Y_l=X_l+1$, $w_l=v_2(Y_l)$ and $Y_l=2^{w_l}m_l$ with $m_l$ odd.

**The run length is the valuation.** For odd $y$,
$T(y)+1=\tfrac32(y+1)$. So $T^j(X_l)+1=3^j2^{w_l-j}m_l$ for
$j\le w_l$, and for these $j$ the state $T^j(X_l)$ is odd exactly
when $j<w_l$. Hence $w_l=\rho_l$: the run has length $v_2(Y_l)$,
which is 0 when $X_l$ is even. After the run the state is
$3^{\rho_l}m_l-1$, which is even, and one halving gives

$$
Y_{l+1}=\frac{3^{\rho_l}m_l+1}2
=\frac{(3/2)^{\rho_l}Y_l+1}2 .
$$

For $\rho_l=0$ this reads $Y_{l+1}=(Y_l+1)/2$, the halving of the
even $X_l$. A positive integer has infinitely many even letters: an
infinite run would need $2^j\mid Y_l$ for every $j$. So the runs and
the states are defined for every $l\ge0$.

**The transport.** Since $(3/2)^{\rho_l}Y_l\ge1$, the display gives
$Y_{l+1}\le(3/2)^{\rho_l}Y_l$. Applied to $x$ for $l<s$,

$$
\log_2(x_s+1)\le\log_2(x+1)+(\alpha-1)(r_0+\dots+r_{s-1}).
\tag{1.1}
$$

**The 2-adic identity.** Put $\sigma_l=\rho_0+\dots+\rho_l$ and
$c_l=2^{l+\sigma_l}/3^{\sigma_l}$. Then for every $J\ge0$

$$
2^{J+\sigma_J}m_J=3^{\sigma_{J-1}}(X+1)
+\sum_{l<J}2^{l+\sigma_l}\,3^{\sigma_{J-1}-\sigma_l},
\tag{1.2}
$$

with $\sigma_{-1}=0$. At $J=0$ this is $Y_0=2^{\rho_0}m_0$. If it
holds at $J$, multiply $2^{1+\rho_{J+1}}m_{J+1}=3^{\rho_J}m_J+1$,
which is the display above with $Y_{J+1}=2^{\rho_{J+1}}m_{J+1}$, by
$2^{J+\sigma_J}$: the right side becomes $3^{\rho_J}$ times the
right side of (1.2) plus $2^{J+\sigma_J}$, which is (1.2) at $J+1$.
Dividing (1.2) by $3^{\sigma_{J-1}}$,

$$
X+1+\sum_{l<J}c_l=\frac{2^{J+\sigma_J}m_J}{3^{\sigma_{J-1}}},
$$

whose binary valuation is at least $J$. So in $\mathbb Q_2$

$$
\Psi:=\sum_{l\ge0}c_l=-(X+1).
\tag{1.3}
$$

## 2. The closed form of the bound

For integers $d\ge3$, $\kappa\ge1$, $n\ge1$ put
$A_0=d+\kappa(n+1)$ and $C=A_0+1$. The $V$ of the statement is
$Cn+(n+1)+(n+2)d+\kappa(n+1)(n+2)/2$. Expanding,

$$
V-n-1=2(n+1)\,d+n+\frac{\kappa(n+1)(3n+2)}2,
\qquad
d+nA_0=(n+1)\,d+\kappa n(n+1).
$$

So

$$
V-n-1-\alpha(d+nA_0)
=(n+1)\Bigl[(2-\alpha)\,d+\kappa\Bigl(\frac{3n+2}2-\alpha n\Bigr)\Bigr]+n
=\Phi(d,\kappa,n),
\tag{2.1}
$$

since $\tfrac{3n+2}2-\alpha n=1-(\alpha-\tfrac32)n$ and
$n=(n+1)-1$. The left side is the bound $V-H_{up}-1$ of L12060 at
$m=0$, where its $H_{up}$ is $\alpha(d+nA_0)+n$.

## 3. Clauses (1) and (2)

Let $X=x_s$ with run lengths $\rho_l=r_{s+l}$, and suppose
$\rho_l=d+\kappa l$ for $0\le l<J$, where $J\ge1$ is an integer with
$J+Jd+\kappa J(J-1)/2>V$. The restriction to $J\ge1$ is needed: the
quadratic also exceeds $V$ at large negative $J$, where nothing is
known of the run lengths.

**The window condition forces $J\ge n+2$, and $J=2n+2$ meets it.**
The quantity $J+Jd+\kappa J(J-1)/2$ increases with $J$ for $J\ge0$.
At $J=n+1$ it is $(n+1)+(n+1)d+\kappa n(n+1)/2$, which is less than
$V=Cn+(n+1)+(n+2)d+\kappa(n+1)(n+2)/2$. At $J=2n+2$ it exceeds $V$
by

$$
(2n+2)(1+d)+\kappa(n+1)(2n+1)
-\Bigl[(2n+2)d+2n+1+\frac{\kappa(n+1)(3n+2)}2\Bigr]
=1+\frac{\kappa n(n+1)}2>0 .
$$

So (1) is the case $J=2n+2$ of (2), and in every case the runs
$0,\dots,n+1$ lie on the ladder.

**The comparison ladder.** Let $\rho'_l=d+\kappa l$ for every
$l\ge0$, with partial sums $\sigma'_l=(l+1)d+\kappa l(l+1)/2$ and
$c'_l=2^{l+\sigma'_l}/3^{\sigma'_l}$. Then $c_l=c'_l$ and
$\sigma_l=\sigma'_l$ for $l<J$. With $u=2/3$, $q=u^\kappa$ and
$z=2u^{d+\kappa}$,

$$
c'_l=2^l u^{\sigma'_l}=u^d z^l q^{l(l-1)/2},
$$

since $u^dz^lq^{l(l-1)/2}=2^lu^{(l+1)d+\kappa(l+l(l-1)/2)}$.

**The integers $\beta_k$.** With $A_0$ and $C$ of section 2, put

$$
P(t)=\prod_{j=1}^n(1-q^{-j}t)=\sum_{k=0}^np_kt^k,
\qquad
\beta_k=2^{Cn}p_k\,z^{-k}q^{-k(k-1)/2}.
$$

Here $p_k=(-1)^k\sum_Sq^{-\Sigma S}$ over the $k$-subsets $S$ of
$\{1,\dots,n\}$, with $\Sigma S$ the sum of the elements of $S$.
Since $z^{-1}=2^{-1}(3/2)^{d+\kappa}$ and $q^{-1}=(3/2)^\kappa$, the
term of $S$ in $\beta_k$ is

$$
(-1)^k\,2^{Cn-k}\Bigl(\frac32\Bigr)^{E_S},\qquad
E_S=kd+\kappa\Bigl(\Sigma S+\frac{k(k+1)}2\Bigr).
$$

$\Sigma S$ runs from $k(k+1)/2$ to $kn-k(k-1)/2$, each extreme for
exactly one $S$. So $E_S$ runs from $k(d+\kappa(k+1))$ to $kA_0$,
each extreme once. The binary exponent $Cn-k-E_S$ is at least
$Cn-k-kA_0=C(n-k)\ge0$, so $\beta_k$ is an integer; the least binary
exponent and the least ternary exponent are each attained by one
term, so

$$
v_2(\beta_k)=C(n-k),\qquad v_3(\beta_k)=k\,(d+\kappa(k+1)).
$$

Each term has absolute value at most $2^{Cn-k}(3/2)^{kA_0}=2^{C(n-k)}3^{kA_0}$,
so $|\beta_k|\le\binom nk2^{C(n-k)}3^{kA_0}$ and

$$
\sum_k|\beta_k|\le(2^C+3^{A_0})^n\le2^n3^{nA_0},
\tag{3.1}
$$

because $2^C=2^{A_0+1}\le3^{A_0}$ for $A_0\ge2$, and
$A_0\ge d+2\ge5$.

**The convolution on the comparison ladder.** For every $L\ge0$,

$$
\sum_{k=0}^n\beta_kc'_{k+L}
=2^{Cn}u^d\sum_kp_kz^{-k}q^{-k(k-1)/2}z^{k+L}q^{(k+L)(k+L-1)/2}
=2^{Cn}c'_L\,P(q^L),
\tag{3.2}
$$

since $(k+L)(k+L-1)/2-k(k-1)/2=L(L-1)/2+kL$. For $1\le L\le n$ the
factor $j=L$ of $P(q^L)=\prod_j(1-q^{L-j})$ vanishes. For $L\ge n+1$
every factor is $1-q^i$ with $i\ge1$, equal to
$(3^{\kappa i}-2^{\kappa i})/3^{\kappa i}$, a 2-adic unit. So the
term (3.2) has valuation $Cn+L+\sigma'_L$ for $L\ge n+1$, strictly
increasing in $L$, and at $L=n+1$ it is

$$
Cn+(n+1)+(n+2)d+\frac{\kappa(n+1)(n+2)}2=V .
$$

**The integer $N$.** Put $S_k=\sum_{l\le k}c_l$ for $0\le k\le n$,
$B=\sum_k\beta_k$, $A=\sum_k\beta_kS_k$ and

$$
N=3^d\bigl(B(X+1)+A\bigr).
$$

$N$ is an integer: $3^dB(X+1)$ is one, and for $l\le k$ the ternary
exponent of $3^d\beta_kc_l$ is at least
$d+k(d+\kappa(k+1))-\sigma_k=\kappa k(k+1)/2\ge0$, using
$\sigma_l\le\sigma_k=(k+1)d+\kappa k(k+1)/2$ (here $k\le n<J$).

**Its valuation is exactly $V$.** By (1.3),
$B(X+1)+A=-\sum_k\beta_k(\Psi-S_k)=-E$ with
$E=\sum_k\beta_k\sum_{l>k}c_l$. Let $E'$ be the same sum with $c'_l$.
Both series converge in $\mathbb Q_2$, since $v_2(c_l)=l+\sigma_l$ and
$v_2(c'_l)$ tend to infinity, so they may be regrouped by $L=l-k$:

$$
E'=\sum_{L\ge1}\sum_k\beta_kc'_{k+L}=\sum_{L\ge n+1}2^{Cn}c'_LP(q^L),
$$

which has valuation exactly $V$ by (3.2). In $E-E'$ only the indices
$l\ge J$ remain, since $c_l=c'_l$ for $l<J$. For $l\ge J$, because
every $\rho_h\ge0$,

$$
v_2(c_l)=l+\sigma_l\ge J+\sigma_{J-1},\qquad
v_2(c'_l)\ge J+\sigma'_{J-1}=J+\sigma_{J-1},
$$

and $J+\sigma_{J-1}=J+Jd+\kappa J(J-1)/2>V$. The $\beta_k$ are
integers, so $v_2(E-E')>V$ and $v_2(E)=V$. Since $3^d$ is odd, $N$
is a nonzero integer with $v_2(N)=V$, and $|N|\ge2^V$.

**Its size.** The $c_l$ are positive reals and $c_l=c'_l$ for
$l\le n$. Also $c'_0=(2/3)^d\le8/27$ and
$c'_{l+1}/c'_l=2(2/3)^{d+\kappa(l+1)}\le2(2/3)^4=32/81$, so

$$
0<S_k\le\sum_{l\ge0}c'_l\le\frac8{27}\cdot\frac{81}{49}=\frac{24}{49}<1 .
$$

With (3.1),

$$
|N|\le3^d\sum_k|\beta_k|\,(X+1+1)\le2^n3^{d+nA_0}(X+2)
\le2^{n+1}3^{d+nA_0}(X+1).
$$

**The conclusion.** $2^V\le2^{n+1}3^{d+nA_0}(X+1)$, that is,

$$
\log_2(X+1)\ge V-n-1-\alpha(d+nA_0)=\Phi(d,\kappa,n),
$$

by (2.1). With (1.1) this is clause (2). Clause (1) is its case
$J=2n+2$.

## 4. Clause (3)

On the window $\varepsilon_j=e$ for $s\le j\le3s+1$, so
$r_{s+i}=a_{s+i}=(D+s+e)+i$ for $0\le i\le2s+1$. Clause (1) applies
with $d=D+s+e\ge3$, $\kappa=1$ and $n=s$. The coefficient of $d$ in
$\Phi(d,1,s)$ is $(s+1)(2-\alpha)>0$, so
$\Phi(d,1,s)\ge\Phi(D+s,1,s)$. Before the window,
$\sum_{l<s}a_l\le\sum_{l<s}(D+l+1)=s(2D+s+1)/2$. Hence

$$
\log_2(x+1)\ge(s+1)\Bigl[(2-\alpha)(D+s)+2-(\alpha-\tfrac32)s\Bigr]-1
-(\alpha-1)\frac{s(2D+s+1)}2 .
$$

Expanding, the coefficient of $s^2$ is
$(2-\alpha)-(\alpha-\tfrac32)-\tfrac12(\alpha-1)=4-\tfrac52\alpha$;
the coefficient of $s$ is
$(2-\alpha)D+2+(2-\alpha)-(\alpha-\tfrac32)-(\alpha-1)D-\tfrac12(\alpha-1)
=6-\tfrac52\alpha-(2\alpha-3)D$; and the constant is
$(2-\alpha)D+2-1$. This is clause (3). Finally
$4-\tfrac52\alpha>0$ is $\alpha<\tfrac85$, that is $3^5<2^8$.

## 5. Clause (4)

**The quadratic.** Let
$Q(c)=(\alpha-\tfrac32)c^2-(2-\alpha)c+\tfrac12(\alpha-1)$. Its
leading coefficient is positive, as $3^2>2^3$, and its discriminant
is $(2-\alpha)^2-2(\alpha-\tfrac32)(\alpha-1)=1+\alpha-\alpha^2$,
which is positive since $\alpha<\tfrac85<\tfrac12(1+\sqrt5)$. So $Q$
has two real roots $c^*<c^{**}$, both positive because $Q(0)>0$ and
$Q'(0)<0$, and $Q<0$ on $(c^*,c^{**})$. Numerically
$c^*\in(0.854013,0.854014)$ and $R_0\in(2.5698,2.5699)$ (evidence,
check 6). The function $f(c)=(1+c)(1+3c)$ is continuous and
increasing for $c\ge0$, and $f(c^*)=R_0^2$.

**The choice of $n$.** Fix $R>R_0$ and choose $c$ with
$c^*<c<c^{**}$ and $f(c)<R^2$. Suppose $\varepsilon_j=e$ for every
integer $j$ in $[s,Rs]$, with $s\ge3$. Put $J=\lfloor Rs\rfloor-s+1$,
the number of those integers, $n=\lceil cs\rceil$ and $d=D+s+e$. Then
$r_{s+i}=d+i$ for $0\le i<J$, a ladder with $\kappa=1$ and $d\ge3$.

**The window condition holds for large $s$.** Since $J\ge(R-1)s$,
$d\ge s$, and the left side increases with $J$ and $d$,

$$
J+Jd+\frac{J(J-1)}2\ge(R-1)s^2+\frac{(R-1)s((R-1)s+1)}2
\ge\frac{R^2-1}2\,s^2 .
$$

Since $V$ increases with $n$ and $d$, and $n\le cs+1$,
$d\le D+s+1$, $V$ is at most a quadratic polynomial in $s$ whose
leading coefficient is $c(1+c)+c+c^2/2=\tfrac12(f(c)-1)$. As
$f(c)<R^2$, the window condition holds for all $s$ beyond a bound
that depends on $D$, $c$ and $R$.

**The margin grows.** For such $s$, clause (2) and (1.1) give

$$
\log_2(x+1)\ge\Phi(D+s,1,n)-(\alpha-1)\frac{s(2D+s+1)}2,
$$

using $\Phi(d,1,n)\ge\Phi(D+s,1,n)$ and the prefix sum of section 4.
Write $n=cs+\theta$ with $0\le\theta<1$. The right side is a
polynomial in $s$ and $\theta$; its $s^2$ coefficient is
$c(2-\alpha)-(\alpha-\tfrac32)c^2-\tfrac12(\alpha-1)=-Q(c)>0$, and
its other terms are at most $K(s+1)$ in absolute value for a
constant $K$ depending on $D$ and $c$. So $\log_2(x+1)$ exceeds
$-Q(c)s^2-K(s+1)$, which tends to infinity with $s$. A fixed $x$
therefore has only finitely many such $s$. This is clause (4).

**Where the argument stops.** With $n=cs$ and $d$ close to $s$, the
window condition at leading order is $f(c)<R^2$ and the margin is
$-Q(c)s^2$. For $R<R_0$ the first forces $c<c^*$, where the second
is negative; so this construction at $m=0$ gives nothing below
$R_0$.

**The constant of L3438.** The quadratic $G$ of
[[theory/g1_tower/L3438_long_constant_run_banks/_index|L3438, whose smaller root defines its $R_0$]]
is $G(v)=2-2\alpha+(8-4\alpha)v+(6-4\alpha)v^2=-4Q(v)$, so its
smaller positive root is $c^*$ and its $R_0$ is the $R_0$ here. This
comparison is not used in the proof.

## 6. Clause (5)

Fix $R>R_0$; then $R>2$. By clause (4) there is $s_0\ge1$ such that
for every $s\ge s_0$ the bits are not constant on the integers of
$[s,Rs]$: some $j$ with $s<j\le\lfloor Rs\rfloor$ has
$\varepsilon_j\ne\varepsilon_{j-1}$. Put $s_{i+1}=\lfloor Rs_i\rfloor$.
Then $s_{i+1}\ge2s_i>s_i$ and $s_i\le R^is_0$, and the intervals
$(s_i,s_{i+1}]$ are disjoint, each holding a change. For $N\ge2$ put
$t=\log(N/s_0)/\log R$. Every $i\ge0$ with $i+1<t$ has
$s_{i+1}\le R^{i+1}s_0<N$, and there are at least $t-1$ such $i$
(none needed when $t\le1$). So the number of changes before $N$ is
at least $\log N/\log R-C$ with $C=1+\log s_0/\log R$.
