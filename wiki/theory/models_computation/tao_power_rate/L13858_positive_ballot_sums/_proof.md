---
name: theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_proof
desc: |
  Stop the comparison with a fair walk when the
  input interval first becomes small. The final
  height fixes the allowance at that time. Estimate
  the two sites on the cycle separately by the
  reciprocal masses at consecutive powers of two.
tags: []
sources: []
created: 2026-12-14T05:25:53Z
updated: 2026-12-14T05:25:53Z
---

# theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_proof

[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|..]]

***

Use the notation of the statement and binary logs
except for $\ln$. We first prove (2) for both sums by
the [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|one-trit estimate]].
Then we use the
[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|cutoff law for one power]]
at the two remaining sites.

## 1. Words and reflection

Let $U$ be $T$ or the map $T_-$ with the same even
step and odd step $(3x-1)/2$. Use $J_t,D_t$ for
the chosen map. Adding $2^t z$ to the input preserves
its first $t$ parities and adds $3^{J_t}z$ to the
output at time $t$, by induction. Thus the two lifts
of a class modulo $2^t$ have opposite next parities.
Induction from $t=0$ gives a bijection between words
and classes.

Extend the formulas to all integers. Since
$T_-(-x)=-T(x)$, the word for $T_-$ at $2^m-x$
is the word for $T$ at $x$ through $m$ steps.
The zero class gives only the all-zero word.
Thus $R_{m,h}$ is the sum of $1/x$ on the ballot
row for $T_-$, with **all** outputs retained.
For $T$ retain only outputs above two in proving (2).
Write $f(y)=[y>2]$ for $T$ and $f(y)=1$ for $T_-$.

Let $r_k$ be a simple symmetric walk from zero,
killed at $-1$. Write $K_k(r)$ for the probability
of surviving to time $k$ at $r$, zero for $r<0$.
For the free walk let $p_k(r)$ be its point probability.
Reflecting the paths that hit $-1$ up to the first
hit gives, for $0\le r\le k$,
$$
 K_k(r)=p_k(r)-p_k(r+2)
       =\frac{2(r+1)}{k+r+2}p_k(r).                          \tag{5}
$$
This agrees with $K_m(h)$ in the statement. For
some absolute $c>0$ we have
$$
 \begin{aligned}
 p_k(r)&\ll (k+1)^{-1/2}\exp(-c r^2/(k+1)),\\
 K_k(r)&\ll (k+1)^{-1}\exp(-c r^2/(k+1)).
 \end{aligned}                                                \tag{6}
$$
Indeed the central binomial mass is $O((k+1)^{-1/2})$
by Stirling's formula. From the center outwards the
ratio at $r+2$ to that at $r\ge0$ on the support is
$(k-r)/(k+r+2)\le e^{-(r+1)/(k+1)}$. Multiply these
bounds and use symmetry, then (5), reducing $c$.

## 2. One step of the comparison

Fix $m,h$. From allowance $r\ge0$ the remaining
allowance at step $i$ is $r-D_i(x)$. For real $b\ge0$
and integers $r,t\ge0$ set
$$
 A_t^r(b)=2^{-b}\sum_{1\le x\le2^b}
   [\max_{0\le i\le t}D_i(x)\le r]\,[r-D_t(x)=h]\,f(U^t x).
$$
For $b\ge2$ and $t\ge1$, uniformly in $t,r,h$,
$$
 A_t^r(b)=\tfrac12 A_{t-1}^{r+1}(b-1)
     +\tfrac12[r>0]A_{t-1}^{r-1}(b+\theta-1)
     +O_N(b^{-N})                                             \tag{7}
$$
for every fixed $N>0$, omitting the second term at
$r=0$. The even inputs give the first term exactly.
An odd departure needs $r>0$. Its image $y$ ranges
over the positive integers up to $(3\cdot2^b\pm1)/2$
congruent to $2\bmod3$ for $T$ and $1\bmod3$ for $T_-$.
Changing this endpoint to $2^v$, $v=b+\theta-1$,
costs $O(2^{-b})$.

Put $s=t-1$ and $d=\lfloor v/2\rfloor$. For $s\ge d$
the remaining test at $y$ is a bounded function of
$$
                D_d(y),\quad\max_{0\le i\le d}D_i(y),
                \quad U^d y.
$$
The first two give the remaining allowance and
survival through $d$. The last gives the actual
continuation. Thus
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
replaces the class indicator by $1/3$ at the stated
cost. For $s<d$ the two tests on $D$ use only the
residue modulo $2^s$. In each block of $3\cdot2^s$
inputs they give equal counts in the three classes.
For $T$ the extra output test can fail only for
$y\le2^{s+1}$ since each step gives at least half
its input. Together with the incomplete block this
costs $O(2^{s-v})$. Now $2^{v-b}/3=1/2$, proving (7).

## 3. Paths above the cutoff

Partial summation gives the sum under consideration as
$$
                 A_m^0(m)+(\ln2)\int_0^m A_m^0(b)\,db .       \tag{8}
$$
The first term is at most $K_m(h)$ by the bijection.
Take $L=m^{1/5}$. Starting at $b>L$ iterate (7) until
the log cutoff first falls to $L$ or below, or all
$m$ steps have been used. The two terms of (7) give
the killed walk above. On a surviving path the log
cutoff after $k$ steps is
$$
       b_k=b-d_k,\qquad d_k=\gamma k+\theta r_k/2,
$$
since a rise in allowance decreases the cutoff by
one and a fall increases it by $\theta-1$. At each
depth the path probabilities sum to at most one.
The integrated error is $O_N(m^2L^{-N})$, which is
$O(m^{-1})$ for $N=15$.

Consider paths with every $b_k>L$ through $m$. Their
final test $A_0^{r_m}(b_m)$ is zero unless $r_m=h$,
when it equals $1+O(2^{-L})$. Let $E$ be survival
to $h$ at $m$ and $M=\max_{k\le m}r_k$ on $E$.
The length of the interval of allowed $b$ is
$$
                 (m-L-\max_{k\le m}d_k)_+ .
$$
On $E$ the maximum is between $d_*=\gamma m+\theta h/2$
and $d_*+\theta M/2$. Thus replacing the length by
$m-d_*\ge0$ costs at most $L+\theta M/2$ per path.

We claim
$$
 \mathbb E[M\,\mathbf1_E]=\sum_{a\ge1}\Pr(E,\ M\ge a)
                             \ll_C m^{-1/2}.
$$
The levels $1\le a\le(2C+2)\sqrt m$ cost at most
$(2C+2)\sqrt m K_m(h)$. For larger $a$ the chance
of hitting $a$ before $-1$ is $1/(a+1)$ by stopping
the fair walk at these two boundaries. From the
first hit the chance of ending at $h$ is at most
$$
    \sup_{0\le j\le m}p_j(a-h)
          \ll m^{-1/2}\exp(-c' a^2/m)
$$
for an absolute $c'>0$. Indeed $a-h>a/2$ and in (6)
half of the exponential absorbs $\sqrt{m/(j+1)}$
since $a^2\ge m$. Summing after multiplication by
$1/(a+1)$ proves the claim. Since $LK_m(h)\ll L/m$,
the contribution to the integral in (8) from these
paths is
$$
                   (m-d_*)K_m(h)+O_C(m^{-1/2}).              \tag{9}
$$

## 4. Paths crossing the cutoff

At the first crossing after $k\ge1$ steps the new
cutoff $b'$ lies in $(L-1,L]$. Write $t=m-k$.
For fixed $k,r_k$ the change $b\mapsto b'$ is a
translation. In the remaining $t$ steps from an
integer $n$ the final height requires exactly
$$
                         r_k=h+D_t(n).
$$
Drop the restrictions on earlier cutoffs, the
original integration interval and the survival
condition after the crossing. Keeping the output
test gives the upper bound
$$
 \int_{L-1}^{L}2^{-b'}\sum_{1\le n\le2^{b'}}
       \sum_{t=0}^{m-1} K_{m-t}(h+D_t(n))\,f(U^t n)\,db'.     \tag{10}
$$
This includes a crossing on the final step.

If $f(U^t n)=1$, each odd step uses a factor at
most $10/3$ before halving. For $T$ the trajectory
cannot have visited the closed cycle $\{1,2\}$,
so $3+1/x\le10/3$ at odd departures. For $T_-$
the factor is at most three. Thus for $n\le2^L$,
$$
 1\le U^t n\le2^{L-t}(10/3)^{J_t(n)},\qquad
 D_t(n)\ge(\lambda-1)t-\lambda L,\quad
 \lambda=2/\log(10/3)>1.                                   \tag{11}
$$
For $t\le m/2$ the kernel in (10) is $O(1/m)$.
Once $t\ge 2\lambda L/(\lambda-1)$ in this range,
(6) gives $O(m^{-1}\exp(-c''t^2/m))$ for some
$c''>0$, since $h\ge0$. The sum through $m/2$
is $O((L+\sqrt m)/m)$. For $t>m/2$ the required
height is at least a positive constant times $m$
for large $m$, so the sum there is exponentially
small by (6). This bounds (10) by $O(m^{-1/2})$.
For the initial interval $0\le b\le L$, (11) at
$t=m$ rules out $D_m(n)=-h$ for large $m$.

Combining (8) and (9) with these bounds gives the
first expression in (2). For $h\le C\sqrt m$ with
the required parity, Stirling's formula gives
$$
 p_m(h)=\frac{2}{\sqrt m}\varphi(u)(1+O_C(m^{-1})),\qquad
 K_m(h)=\frac{4u}{m}\varphi(u)+O_C(m^{-3/2})
$$
by (5). Since $m-d_*=\theta(m-h)/2$ and
$\theta\ln2=\ln3$, this proves (2).

## 5. The correction before a first visit

Use $T$ from now on. For a finite segment
$x_i=T^i x$, $0\le i<\ell$,
of pairwise distinct states, we have the absolute bound
$$
                        \sum_{i<\ell}1/x_i\ll1.              \tag{12}
$$
In the octave $[2^q,2^{q+1})$ each parity word of
length $q$ occurs once among the integers. The
number with $j=J_q(y)>3q/5$ is at most $\eta^q$,
where $\eta=(5/2)(3/2)^{-3/5}<2$, by summing
$(3/2)^j$ over all words. For $j\le3q/5$, iteration
gives
$$
 T^q y=3^j2^{-q}y+
       \sum_{\substack{0\le i<q\\T^i y\ {\rm odd}}}
                 2^{i-q}3^{j-J_{i+1}(y)}
       <3\cdot3^{3q/5}.
$$
Omit the last $q$ terms of the segment, or the
whole segment if shorter. The images after $q$ steps
of the remaining terms are distinct states in the
segment. Hence the octave contributes at most
$2^{-q}(q+\eta^q+3\cdot3^{3q/5})$. This is summable
since $3^{3/5}<2$.

## 6. The two sites on the cycle

At allowance $r$ and current site $y$ follow
$H(2^r y)$. An even departure rewrites the argument
as $2^{r+1}Ty$. At an odd departure and $r>0$,
$P(2^r y)=2^{r-1}Ty$. At $r=0$ an odd site gives
value zero. Thus survival from zero through $m$
gives $H(x)=H(2^h T^m x)$ on the row. At one
this equals $h$, at two it equals $h+1$. Ending
at one with $h=0$ is impossible since the only
predecessor of one is two and that step raises
the allowance.

Conversely $H(x)=a>0$ implies a visit to one.
Indeed the fixed point of $P$ is then $2^a$ and
each change of $P$ takes the odd part to the next
odd site under $T$. No step can kill the allowance,
since that would give value zero. At the first
visit time $\ell$ to one, $-D_\ell(x)=a$, so
$\ell\equiv a\bmod2$. The earlier states are
distinct. Multiplying the shortcut factors and
using (12) gives
$$
 \begin{aligned}
 \log x&=\gamma\ell+\theta a/2-E_x,\\
 E_x&=\sum_{\substack{i<\ell\\x_i\ {\rm odd}}}
                 \log(1+1/(3x_i)),\qquad 0\le E_x\le C_0
 \end{aligned}                                                \tag{13}
$$
with an absolute $C_0$, since $J_\ell=(\ell-a)/2$.

For $a=h>0$ the starts with $H(x)=a$ contribute
at one exactly when $\ell\le m$, subject to the
input cutoff. For $a=h+1$ they contribute at two
exactly when $\ell\le m+1$. Indeed after the first
visit the sites alternate between one and two and
the allowances between $a$ and $a-1$. The parity
of $\ell$ fixes the phase. At $\ell=m+1$ the site
at time $m$ must be two with allowance $a-1$.

Write $W_a(B)=\sum_{x\le2^B,\ H(x)=a}1/x$ for $a>0$.
With $b_a=\gamma m+\theta a/2$, the contribution
for each positive $a\in\{h,h+1\}$ lies between
$$
                    W_a(b_a-C_0)
           \quad\text{and}\quad W_a(b_a+\gamma).              \tag{14}
$$
The lower cutoff forces $\ell\le m$ by (13) and
the upper one includes every $\ell\le m+1$. Both
cutoffs in log size are below $m$ for large $m$
since $h=O(\sqrt m)$.

For fixed $h$ each bound tends to the finite $S_a$
by [[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857 (1)]].
At $h=0$ there is only $a=1$. Together with (2)
this proves (3).

For $h\to\infty$ take any subsequence on which
$u\to v$. For either $a=h,h+1$ the two log cutoffs
$B$ in (14) satisfy $B/a^2\to\gamma/v^2$, interpreted
as infinity at $v=0$. By
[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857 (2)]]
both bounds tend to
$$
           \rho\ln(4/3)\operatorname{erfc}(v/\sqrt2).
$$
Adding the two contributions to (2) proves (1)
by compactness of the range of $u$ and continuity.
When $h=o(\sqrt m)$ and $h\to\infty$ the first
term vanishes and $\operatorname{erfc}(u/\sqrt2)\to1$.
Thus (4) holds exactly when $\rho=1$, equivalent to
full convergence by
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]].
The choice $m=k^4$, $h=k$ has the required parity
and $u=1/k$.
