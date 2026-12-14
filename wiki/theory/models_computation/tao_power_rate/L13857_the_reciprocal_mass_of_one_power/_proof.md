---
name: theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_proof
desc: |
  Compare all visitor labels in one application
  of the input trit estimate. Integrate the exact
  recurrence over the logarithm of the input cutoff.
  The occupation sum of a walk killed at minus one
  becomes a first passage probability.
tags: []
sources: []
created: 2026-12-14T05:25:53Z
updated: 2026-12-14T05:25:53Z
---

# theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_proof

[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|..]]

***

Use the notation of the statement. We use
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
for the decreasing map, the visiting density and
the comparison of input classes modulo three.

## 1. The allowance at one

Write $h_r(n)=H(2^r n)$ for integers $r\ge0$ and
put $h_{-1}=0$. We have
$$
 h_r(n)=
 \begin{cases}
 h_{r+1}(Tn)& n\text{ even},\\
 h_{r-1}(Tn)& n\text{ odd}.
 \end{cases}                                                \tag{4}
$$
The even case just rewrites the argument. For odd $n$
use $P(2^r n)=2^{r-1}Tn$ when $r>0$, and $H(n)=0$
when $r=0$. Thus the remaining allowance at step $i$
is $r-D_i(n)$ until it first becomes negative. At
that step (4) gives value zero.

A positive value requires $n\in V$. Indeed $2^r n$
and $n$ have the same odd part. Each change under
$P$ takes the odd part $u$ to the odd part of
$3u+1$, the next odd site under $T$. A positive
terminal exponent requires final odd part one.

For $n\in V$ the excess alternates between
$D_{\tau(n)}(n)$ and $D_{\tau(n)}(n)+1$ from the
first visit onward. Thus $M(n)$ is finite,
$L(n)\ge1$ and $d(n)\le L(n)$. If the allowance stays
nonnegative through $\tau(n)$, then $h_r(n)=r+d(n)$ since
$h_s(1)=s$ for $s\ge0$. This value is positive
exactly when the path also survives the next step,
which suffices for every later step. Hence for $k\ge1$
$$
 H(2^r n)=k
 \quad\Longleftrightarrow\quad
 n\in V,\quad L(n)\le k,\quad r=k-d(n).                     \tag{5}
$$
In fact $r=k-d(n)$ makes the survival condition
$r\ge M(n)$ equivalent to $k\ge L(n)$.

## 2. All visitor labels together

For real $s$ put $X_s=3\cdot2^s/2$ and define
$$
 e_{j,\ell}(s)=2^{-s}\left(
 \sum_{\substack{y\in V_{j,\ell}\\y\le X_s+1/2}}
          [y\equiv2\bmod3]
 -\frac13\sum_{\substack{y\in V_{j,\ell}\\ y\le X_s}}1
                         \right).
$$
Use zero for indices outside $\ell\ge1$, $j\le\ell$.
The vector $e(s)$ vanishes for $s<1-\theta$. For
every $N>0$ we have
$$
 \|e(s)\|_1=\sum_{j,\ell}|e_{j,\ell}(s)|
                        \ll_N(1+|s|)^{-N}.                  \tag{6}
$$
For large $s$ take $b=\log_2 X_s=s+\theta-1$ and
$q=\lfloor b/2\rfloor$. The triple
$(D_q(y),\max_{0\le i\le q}D_i(y),z)$ with $z=T^q y$
determines membership in $V$ and both labels on $V$.
Indeed $y\in V$ exactly when $z\in V$, and then
$$
 \begin{aligned}
 d(y)&=d(z)-D_q(y),\\
 M(y)&=\max\left(\max_{0\le i\le q}D_i(y),\
                           D_q(y)+M(z)\right).
 \end{aligned}
$$
The first formula holds even after an earlier visit
to one, since every complete return from one to one
has excess zero.

Apply [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
to the class two modulo three through $X_s$.
Discarding nonvisitors and adding the masses of
triples with the same labels cannot increase the
first norm. The normalization changes by the factor
$X_s/(3\cdot2^s)=1/2$. The extra half unit at the
upper end adds at most $2^{-s}$ to the norm. On
bounded intervals of $s$ the two counts are bounded.
This proves (6).

## 3. Integrating the recurrence

Fix $k\ge1$. For real $b$ put
$$
 F_r(b)=2^{-b}\sum_{1\le n\le2^b}[H(2^r n)=k]
 \quad(r\ge0),\qquad F_{-1}=0.
$$
The odd inputs map bijectively onto $y\equiv2\bmod3$
through $X_b+1/2$, with inverse $(2y-1)/3$. For
$r>0$ the odd image must satisfy $H(2^{r-1}y)=k$.
By (5) this holds exactly for $y\in V$ with labels
$\ell\le k$, $j=k+1-r$. The unrestricted count
through $X_b$ has coefficient $2^{-b}/3=1/(2X_b)$.
Thus (4) gives
$$
 \begin{aligned}
 F_r(b)={}&\tfrac12 F_{r+1}(b-1)
           +\tfrac12 F_{r-1}(b+\theta-1)\\
          &+\sum_{\ell=1}^k e_{k+1-r,\ell}(b).              \tag{7}
 \end{aligned}
$$
For $r=0$ both the second term and the sum vanish.

Let $Z_t$ be a simple symmetric random walk from zero.
For integers $r\ge0$ put
$$
 K_t(r)=\Pr\left(\min_{0\le i\le t}Z_i\ge0,\ Z_t=r\right),
 \qquad
 G_r(u)=\sum_{\substack{t\ge0\\
                    \gamma t+\theta r/2\le u}} K_t(r).
$$
Starting from $F_0(b)$, either move of (7) reduces
the current log cutoff plus $\theta/2$ times the
allowance by $\gamma$. Thus after $t$ surviving
steps ending at $r$, the log cutoff is
$s=b-\gamma t-\theta r/2$. For $b\le B$ with $B$
finite, once $\gamma t>B+\theta-1$ all remaining
$F_r(s)$ and $e(s)$ vanish. Expand (7) to this depth.
Each path still present after $t$ steps has coefficient
$2^{-t}$, so the sum of their coefficients at $r$ is
$K_t(r)$. Integrate in $b$, translate to $s$ and
use $r=k+1-j$ to get
$$
 \begin{aligned}
 I_k(B)&=(\ln2)\int_{-\infty}^B F_0(b)\,db\\
  &=(\ln2)\sum_{\ell=1}^k\sum_{j\le\ell}
       \int_{\mathbb R} e_{j,\ell}(s)
                     G_{k+1-j}(B-s)\,ds .                  \tag{8}
 \end{aligned}
$$
Direct integration for each input also gives
$$
 I_k(B)=\sum_{\substack{x\le2^B\\ H(x)=k}}
                        \left(\frac1x-2^{-B}\right).        \tag{9}
$$

## 4. Reversing a walk

Reverse each surviving path from zero to $r$ in
$t$ steps and append one downward step. This is a
bijection with paths from $r$ first hitting $-1$ at
time $t+1$. The appended step halves the probability.
Translate and change sign to get
$$
 \tfrac12 K_t(r)=
      \Pr\left(\min\{i:Z_i=r+1\}=t+1\right).
$$
For finite $u$ take
$m=\max(0,1+\lfloor(u-\theta r/2)/\gamma\rfloor)$.
Reflecting the path after its first hit of $r+1$
when it ends below that level gives
$$
 \begin{aligned}
 \tfrac12 G_r(u)
   &=\Pr\left(\max_{0\le i\le m} Z_i\ge r+1\right)\\
   &=\Pr(Z_m\ge r+1)+\Pr(Z_m>r+1).
 \end{aligned}                                               \tag{10}
$$
In particular $0\le G_r\le2$ and $G_r(+\infty)=2$
for every fixed $r$, by the normal limit for the
walk. Indeed for $z\equiv m\bmod2$, $|z|\le C\sqrt m$
with fixed $C$, Stirling's formula gives
$$
 \Pr(Z_m=z)=\frac{2}{\sqrt{2\pi m}}\,
             e^{-z^2/(2m)}(1+o_C(1)).
$$
The mass outside is at most $1/C^2$ by the variance.
Summing on the lattice of step two and then letting
$C$ grow gives the normal limit.

## 5. Finiteness and variation

By (9) and monotone convergence,
$I_k(+\infty)=\lim_{B\to\infty}I_k(B)=S_k$.
Use (6) with $N=2$ and $G_r\le2$ to take the limit
in (8). This proves finiteness and gives
$$
 S_k=\sum_{\ell=1}^k\sum_{j\le\ell} c_{j,\ell},\qquad
 c_{j,\ell}=2(\ln2)\int_{\mathbb R}e_{j,\ell}(s)\,ds,
 \qquad \sum_{j,\ell}|c_{j,\ell}|<\infty.                   \tag{11}
$$
Taking successive differences proves (1).

For each fixed pair $j,\ell$, (5) gives
$H(2^{\ell-j}y)=\ell$ on $V_{j,\ell}$. In particular
$$
 \sum_{y\in V_{j,\ell}}\frac1y\le 2^{\ell-j} S_\ell<\infty.
$$
This permits integrating the two counts separately
in that coordinate. They start at
$2^s=(2y-1)/3$ for $y\equiv2\bmod3$ and $2^s=2y/3$
for all $y$, respectively. Thus $c_{j,\ell}=C_{j,\ell}$
with absolute convergence within the pair.

To check increasing order, truncate both counts in
$e(s)$ to $y\le Y$ for an integer $Y\ge1$. Write
$s_Y=\log_2(2Y/3)$. The truncated vector equals
$e(s)$ for $s\le s_Y$, since $Y+1/2<Y+1$. For
$s\ge s_Y$ it equals $2^{s_Y-s}e(s_Y)$. Its integral
therefore converges in first norm to the integral of
$e$ by (6). Summing the truncated integrals over
$\ell\le k$ proves the last equality of (3).

## 6. A growing terminal exponent

Let $B/k^2\to v\in(0,\infty]$. For each fixed
$j,\ell,s$, eventually $\ell\le k$. Take $r=k+1-j$
and $u=B-s$ in (10). For finite cutoffs,
$m/k^2\to v/\gamma$ and $(r+1)/\sqrt m\to\sqrt{\gamma/v}$.
Thus
$$
 G_{k+1-j}(B-s)\longrightarrow
         2\operatorname{erfc}\left(\sqrt{\frac{\gamma}{2v}}\right).
$$
This includes $v=\infty$ and agrees with the full
sum when $B=+\infty$. By (6) and (10) dominated
convergence applies in (8) over all labels and $s$.

To evaluate the remaining integral put
$A(s)=2^{-s}\#\{n\le2^s:n\in V\}$. Since membership
in $V$ is invariant under $T$, splitting by parity
gives
$$
 \sum_{j,\ell}e_{j,\ell}(s)
    =A(s)-\tfrac12 A(s-1)-\tfrac12 A(s+\theta-1).
$$
The integral from $-\infty$ to $R$ is
$$
 \tfrac12\int_{R-1}^R A(s)\,ds
 -\tfrac12\int_R^{R+\theta-1} A(s)\,ds
                      \longrightarrow\gamma\rho
$$
since $A(s)\to\rho$. This gives (2) for $I_k(B)$
because $2\gamma\ln2=\ln(4/3)$.

Finally (9) gives
$$
 I_k(B)\le W_k(B)\le\frac{I_k(B+k)}{1-2^{-k}} .
$$
Indeed each $x\le2^B$ contributes at least
$(1-2^{-k})/x$ at the larger cutoff if $H(x)=k$.
Both cutoffs have the same limiting ratio to $k^2$.
This proves (2).
