---
name: theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_proof
desc: |
  Proof of L13582: rational extensions of L13557 (a) and L13564 (a) via the
  second branch of L13555 (a), and exact integer certification of the
  (RF_(c_0)) witness y_0 = 32768/5921 at t = 98, E_98 = 20.
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-07T08:23:06Z
---

# theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_proof

[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|..]]

***

Let $\alpha=\log_2 3$, $r=2/3$, $Q=2^{20}$, $\eta=2^{-32}$, and
$w=10^{-4}$. Clauses (1) and (2) use
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (tier 0)]]
(clause (a), second branch) together with Lemma 2.1, Lemma 2.2, and
identity (3.1) of
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_proof|its proof page]].
Clause (3) is self-contained.

## 1. Rational extensions of `L13557 (a)` and `L13564 (a)` (clauses 1 and 2)

Let $x_0=a_0/q>0$ ($a_0,q\ge1$, $q$ odd, $\gcd(a_0,q)=1$),
$y_0=x_0+1=P_0/q$ ($P_0=a_0+q>q$), and $N\ge 2^{1000}$ with
$N\ge 5.05(1+\log_2 P_0)$. Put $L:=\log_2 N$, $e:=E_N(x_0)$, and in
clause (1) set $e^*:=e$, while in clause (2) set
$e^*:=e-G_{\mathrm{end}}$. Suppose for contradiction that both
alternatives fail:

$$
\rho\le\frac{L}{100}\qquad\text{and}\qquad
e^*\le 2.25\cdot 10^{-7}\,N\,2^{-20\rho}.
$$

First observe that $\rho\ge1$: if $\rho=0$, then all $N$ terms
$x_0,\dots,x_{N-1}$ are odd, so $2^N\mid P_0$, giving
$N\le\log_2 P_0$ and contradicting $N\ge 5.05(1+\log_2 P_0)$.

Number the $\rho$ gaps of the first $N$ terms as $\gamma=1,\dots,\rho$
in order, with gap $\gamma$ starting at position $\sigma_\gamma\in[0,N]$,
having length $g_\gamma\ge1$, and preceded by $j_\gamma$ even terms.
In clause (1) (and in clause (2) when $G_{\mathrm{end}}=0$), put
$s_0:=N$ and $\rho':=\rho$. In clause (2) when $G_{\mathrm{end}}>0$,
put $s_0:=N-G_{\mathrm{end}}$ and $\rho':=\rho-1$ (so $\sigma_\rho=s_0$
and $j_\rho=e^*$).

### 1.1 Exact rational identity, divisibility, and real lower bound

Write $y_t=T^t(x_0)+1=P_t/q\in\mathbb Z_{(2)}$ ($q$ odd). Identity (3.1)
of the proof of `L13555` (which is algebraic in $y_{t+1}=\frac32 y_t$
for odd $x_t$ and $y_{t+1}=\frac12(y_t+1)$ for even $x_t$, hence holds
verbatim for rationals in $\mathbb Z_{(2)}$) grouped over the $\rho'$
gaps before $s_0$ using $3r=2$ gives

$$
2^{s_0}3^{-(s_0-e^*)}\,y_{s_0}=y_0+\Sigma,\qquad
\Sigma:=\sum_{\gamma=1}^{\rho'}3^{j_\gamma}r^{\sigma_\gamma}(2^{g_\gamma}-1)\ge0.
\tag{1}
$$

Define $C$ and $\kappa\ge0$ according to the case:

- **Clause (1), or clause (2) with $G_{\mathrm{end}}=0$:** set
  $C:=y_0+\Sigma=2^N 3^{-(N-e^*)}y_N$. Since $q$ is odd,
  $y_N=P_N/q\in\mathbb Z_{(2)}$, so $C\in 2^N\mathbb Z_{(2)}$. Also
  $C\ge y_0$, so $\kappa:=0$.
- **Clause (2) with $G_{\mathrm{end}}>0$:** here
  $x_{s_0}=a_{s_0}/q=y_{s_0}-1$ starts a block of $G_{\mathrm{end}}$
  consecutive even steps, so $2^{G_{\mathrm{end}}}\mid a_{s_0}$ in
  $\mathbb Z$, hence $x_{s_0}\in 2^{G_{\mathrm{end}}}\mathbb Z_{(2)}$.
  Subtracting $2^{s_0}3^{-(s_0-e^*)}=3^{e^*}r^{s_0}$ from (1) gives

  $$
  C:=y_0+\Sigma-3^{e^*}r^{s_0}=2^{s_0}3^{-(s_0-e^*)}\,x_{s_0}
  \in 2^{s_0+G_{\mathrm{end}}}\mathbb Z_{(2)}=2^N\mathbb Z_{(2)},
  $$

  with $C=\frac{x_{s_0}}{x_{s_0}+1}(y_0+\Sigma)\ge\frac{x_{s_0}}{x_{s_0}+1}\,y_0$.

  - *Subcase (2i) (general rational):* since $2^{G_{\mathrm{end}}}\mid a_{s_0}$
    and $a_{s_0}\ge1$, $a_{s_0}\ge 2^{G_{\mathrm{end}}}\ge2$, so
    $x_{s_0}\ge 2/q$ and
    $\frac{x_{s_0}}{x_{s_0}+1}\ge\frac{2}{2+q}>\frac{1}{2q}$ (as
    $q\ge1$). Thus $C\ge 2^{-\kappa}y_0$ holds with
    $\kappa:=1+\log_2 q$.
  - *Subcase (2ii) (under `(V2)`):* observe $s_0\ge1$, because $s_0=0$
    would give $G_{\mathrm{end}}=N$ and hence $2^N\mid a_0<P_0$,
    contradicting $N\ge 5.05(1+\log_2 P_0)>\log_2 P_0$. Therefore step
    $s_0-1$ is odd, so `(V2)` at $s_0-1$ gives $y_{s_0-1}\ge2$, whence
    $y_{s_0}=\frac32 y_{s_0-1}\ge3$, $x_{s_0}=y_{s_0}-1\ge2$, and
    $\frac{x_{s_0}}{x_{s_0}+1}\ge\frac23>2^{-1}$. Thus
    $C\ge 2^{-\kappa}y_0$ holds with $\kappa:=1$.

### 1.2 Grid construction and verification of `L13555 (a)` (second branch)

Apply Lemma 2.1 of the proof of `L13555` with $h=\rho\ge1$ to the
positions $\sigma_1,\dots,\sigma_\rho\in[0,N]$: it yields an integer
$m=100g$ with $1\le g\le Q^\rho$, $d:=\lfloor N/m\rfloor\ge N/(2m)$,
and $\sigma_\gamma=d l_\gamma+u_\gamma$ with $0\le l_\gamma\le m$ and
$|u_\gamma|\le 2d/Q$. Since $\rho\le L/100$, we have
$Q^\rho\le 2^{20 L/100}=N^{1/5}$, so $m\le 100 N^{1/5}$,
$d\ge N^{4/5}/200\ge 2^{800}/200>2^{790}$ (hence $1/d<\eta=2^{-32}$),
and $md=N-(N\bmod m)>N-m>N(1-\eta)>N/2\ge 2^{999}$ (hence
$1/(md)<2^{-999}$).

Set $R:=\max_\gamma|u_\gamma|\le 2d/Q$, $B:=6^R$, $s:=q$ (odd),
$Z:=B y_0=B P_0/q>1$ (so $sZ=B P_0\in\mathbb Z$),

$$
S(X):=\sum_{\gamma=1}^{\rho'}B\,3^{j_\gamma}(2^{g_\gamma}-1)r^{u_\gamma}X^{l_\gamma}
\;-\;\mathbf 1_{\text{clause (2) and }G_{\mathrm{end}}>0}\,
B\,3^{e^*}r^{u_\rho}X^{l_\rho},
$$

and $\beta:=\lceil 4R+2e^*+\log_2(\rho+1)\rceil$. By Lemma 2.2 of the
proof of `L13555`, every summand coefficient is an integer bounded in
absolute value by $9^R 3^{e^*}$, so terms sharing one power of $X$ sum
in absolute value to at most $\rho\,9^R 3^{e^*}\le 2^\beta$. Moreover
$\deg S\le m$, and at $x=r^d$,

$$
Z+S(x)=BC\in 2^N\mathbb Z_{(2)}\subset 2^{dm}\mathbb Z_{(2)},
\qquad Z+S(x)\ge 2^{-\kappa}Z.
$$

We verify the three quantitative hypotheses of the second branch of
`L13555 (a)` (all numerical comparisons checked in 100-digit arithmetic
in `evidence/main.py`):

- **Height ($\log_2(sZ)\le 0.1984\,md$).** Since
  $\log_2 P_0<N/5.05<m(d+1)/5.05\le(1+\eta)md/5.05$ and
  $\log_2 B=(1+\alpha)R\le 2(1+\alpha)md/(100 Q)$,

  $$
  \frac{\log_2(sZ)}{md}=\frac{\log_2 P_0+\log_2 B}{md}
  \le\frac{1+\eta}{5.05}+\frac{2(1+\alpha)}{100 Q}<0.19803<0.1984.
  $$

- **Denominator plus loss ($\log_2 s+\kappa\le 0.00334\,md$).** Using
  $md>N(1-\eta)$ and $1/(md)<2^{-999}$:
  - In clause (1) ($\kappa=0$, $\log_2 q\le 0.0033 N$):
    $\frac{\log_2 q}{md}\le\frac{0.0033}{1-\eta}<0.00334$.
  - In clause (2i) ($\kappa=1+\log_2 q$, $\log_2 q\le 0.0016 N$):
    $\frac{2\log_2 q+1}{md}\le\frac{0.0032}{1-\eta}+2^{-999}<0.00334$.
  - In clause (2ii) ($\kappa=1$, $\log_2 q\le 0.0033 N$):
    $\frac{\log_2 q+1}{md}\le\frac{0.0033}{1-\eta}+2^{-999}<0.00334$.

  Note also that since $q<P_0$, $N\ge 305(1+\log_2 P_0)$ implies
  $\log_2 q<N/305<0.0033 N$, and $N\ge 630(1+\log_2 P_0)$ implies
  $\log_2 q<N/630<0.0016 N$.

- **Budget ($K+\beta+\log_2(4(m+1))+2\le 10^{-4}md$).** Identically
  to the proofs of `L13557 (a)` and `L13564 (a)`, $d\ge N 2^{-20\rho}/200$
  gives $e^*/d\le 200\cdot 2.25\cdot 10^{-7}=0.000045$,
  $\beta/d\le 8/Q+0.00009+\eta$, and with
  $K=\lceil m(\beta+\log_2(2m+2))+1\rceil$,

  $$
  \frac{K+\beta+\log_2(4(m+1))+2}{md}
  \le 1.01\left(\frac{8}{Q}+0.00009+\eta\right)+2\eta
  <0.0000987<10^{-4}.
  $$

Every hypothesis of the second branch of `L13555 (a)` is satisfied,
giving a contradiction and proving clauses (1) and (2).

## 2. Exact certification of $y_0=32768/5921$ (clause 3)

Set $P_0=32768=2^{15}$ and $q=5921$. Since $5921$ is odd,
$\gcd(32768,5921)=1$, $a_0=P_0-q=26847$, $x_0=26847/5921$, and
$1+\log_2 P_0=16$. Iterating the exact integer recurrence
$P_{t+1}=3 P_t/2$ when $P_t$ is even (odd $x_t$) and
$P_{t+1}=(P_t+5921)/2$ when $P_t$ is odd (even $x_t$) for $98$ steps
(verified in `evidence/main.py` both by integer $P_t$-stepping and by
exact `Fraction` stepping of $T$) counts exactly $E_{98}(x_0)=20$
even terms among $x_0,\dots,x_{97}$.

With $c_0=1-\log_3 2$,

$$
\frac{98\,c_0-20}{16}>1
\iff 98(1-\log_3 2)>36
\iff 62>98\log_3 2
\iff 3^{62}>2^{98}.
$$

Direct integer exponentiation gives
$3^{62}=381520424476945831628649898809>316912650057057350374175801344=2^{98}$,
and 100-digit evaluation confirms $(98 c_0-20)/16>1.0105>1$. $\square$
