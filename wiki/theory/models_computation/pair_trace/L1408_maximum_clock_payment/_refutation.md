---
name: theory/models_computation/pair_trace/L1408_maximum_clock_payment/_refutation
desc: |
  Two first visits to 233 at times of the same parity, followed by
  a comparison at equal odd counts, give adjacent starts with arbitrarily
  large positive discrepancy at (233,1). A new term at lag 17 then
  defeats every nonnegative height coefficient.
tags: []
sources: []
created: 2026-12-22T21:02:28Z
updated: 2026-12-22T21:02:28Z
---

# theory/models_computation/pair_trace/L1408_maximum_clock_payment/_refutation

***

For [[theory/models_computation/pair_trace/L1408_maximum_clock_payment/_index|L1408]]
we construct positive adjacent starts $(n,n+1)$ and times $t$ with
$(X_t,Y_t,d_t)=(233,1,D)$ and $D\to+\infty$. Both starts reach one.
On this same sequence the jumps tend to infinity uniformly in $\beta\ge0$.

Use $T(2z)=z$, $T(2z+1)=3z+2$ and write $A_h(z)$ for the number of
odd sites $T^i z$ with $0\le i<h$. Thus $X_t=T^t n$, $Y_t=T^t(n+1)$
and $d_t=A_t(n)-A_t(n+1)$. Put $\theta=\log_2 3$ and
$\gamma=1-\theta/2$.

## Two first visits

Take one uniform $u$ in $[1,2)$ and set $z_s=\lfloor3^s u\rfloor$
for integers $s\ge5$. Put $L_s=\log_2(2\cdot3^s/233)$.
Let $E_s$ be the event that the first visit of $z_s$ to 233 occurs
at a finite time $H_s$ satisfying
$$
 |H_s-L_s/\gamma|<\sqrt{L_s},\qquad
 T^i z_s>233\cdot2^{(H_s-i)/16}\quad(0\le i<H_s).
$$
There is a fixed $p>0$ with $\Pr(E_s)\ge p$ for every sufficiently
large $s$. Apply [[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134 at modulus one]]
with $y=233$, $X=2\cdot3^s$, $\alpha=\epsilon=1/2$,
$(u_1,u_2)=(-1,1)$, $j=0$, $q=m=1$, zero imbalance allowance
and empty prime set.
The target is prime to three. The lower bound is $c_0 X/233$,
and passing from $(3^s,2\cdot3^s]$ to the uniform integer interval
$[3^s,2\cdot3^s)$ loses at most one start.

On $E_s$ the product identity gives
$$
 \log_2 233=\log_2 z_s+\theta A_{H_s}(z_s)-H_s+
 \sum_{\substack{0\le i<H_s\\ T^i z_s\ \mathrm{odd}}}
   \log_2\left(1+\frac{1}{3T^i z_s}\right).
$$
The sum is bounded by a constant times $\sum_{b\ge1}2^{-b/16}$.
Thus $\theta(A_{H_s}(z_s)-H_s/2)=\gamma H_s-L_s+O(1)$.
The time window gives
$$
 H_s=\theta s/\gamma+O(\sqrt s),\qquad
 A_{H_s}(z_s)=H_s/2+O(\sqrt s).                         \tag{1}
$$

For $0<\eta<1$ fixed and $M$ a large integer, take the
$N=1+\lfloor\eta M\rfloor$ indices from $M$ to $M+N-1$.
Let $N_0,N_1$ count the events $E_s$ that occur, separated by the
parity of $H_s$. The expected number of ordered pairs of indices
with both events and equal time parity satisfies
$$
 \mathbb E(N_0^2+N_1^2)\ge \tfrac12(\mathbb E(N_0+N_1))^2
 \ge p^2N^2/2 .
$$
Pairs at distance less than $p^2N/16$ account for at most
$N+p^2N^2/8$. Hence for large $M$ there are deterministic indices
$B,B+K$ with $p^2N/16\le K\le\eta M$ for which
$$
 \Pr(E_B\cap E_{B+K}\cap\{H_B\equiv H_{B+K}\pmod2\})\ge p^2/4. \tag{2}
$$
This argument needs no independence between the two visits.

## Transfer to adjacent starts

Write $v=z_B$, $w=z_{B+K}$, $x=3^K v-1$. The translation
$$
 I=w-x=1+\lfloor3^K\{3^Bu\}\rfloor\in[1,3^K]
$$
is independent of $v$, since the fractional part is uniform
independently of the integer part. For each fixed $I$ the law of
$x\bmod 2^B$ is within $(2/3)^B$ of uniform in total variation.
Indeed $v$ ranges over $3^B$ consecutive integers and $3^K$ is odd.

Let $F$ be agreement in both site and count,
$$
 (T^B x,A_B(x))=(T^B w,A_B(w)).
$$
For fixed $I$ this depends only on $x\bmod 2^B$. Adding $2^B$ to
both starts preserves their first $B$ parities and adds $3^{A_B}$
to each terminal site with its own count. These increments agree
whenever the counts do. Apply the uniform upper bound in
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135 for a translation]]
with $m=B$, $d=0$ and intercept $I$ on the integers $1,\ldots,2^B$.
Averaging over $I$ gives
$$
 \Pr(F^c)\le c'\frac{1+\sqrt{\ln(2+3^K/2)}}{\sqrt B}+(2/3)^B
 \le C_0(\sqrt\eta+M^{-1/2})+(2/3)^M
$$
with $C_0$ absolute. Fix $\eta$ so small that $C_0\sqrt\eta<p^2/16$.
For all sufficiently large $M$ the unconditional loss is below $p^2/8$.
Subtracting it from (2) leaves positive probability for both visits
with equal time parity and $F$. No estimate conditional on the visits
is needed.

Choose such a $u$. Put $h=H_B$, $H=H_{B+K}$. By (1), $H>B$ and
$H-h=\theta K/\gamma+O(\sqrt M)>54$ for large $M$. Agreement at
$B$ persists, so $T^H x=233$ and $A_H(x)=A_H(w)$.
Iteration from 233 gives, at multiples of nine through step 54,
$$
 233,\ 334,\ 479,\ 2051,\ 325,\ 53,\ 1 .
$$
The six blocks of nine steps have $6,6,7,4,4,2$ odd departures,
respectively, for a total of 29. The remaining $H-h-54$ steps
alternate. Since $H-h$ is even, $T^H v=1$ and
$A_H(v)=A_h(v)+29+(H-h-54)/2=A_h(v)+(H-h)/2+2$.

Now take $n=2^K v-1$. For $0\le i\le K$ the two sites are
$3^i2^{K-i}v-1$ and $2^{K-i}v$, so their first $K$ departures
are respectively all odd and all even. At $t=K+H$ we obtain
$$
 (X_t,Y_t)=(233,1),\qquad
 D=d_t=K+A_H(w)-A_h(v)-(H-h)/2-2=K+O(\sqrt M).
$$
Thus $D\to+\infty$ since $K\ge p^2N/16$ with $\eta$ fixed.

## The two windows

Use [[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_index|L1407's compensated quadratic and height]].
At lag $j$ from $t$ put $x_j=T^j(233)$, $y_j=T^j(1)$,
$u_j=A_j(233)-A_j(1)$ and $r_j=a(x_j)-a(y_j)$, where
$a(z)=v_2(z+1)$. With $R(z)=3^{a(z)}(z+1)/2^{a(z)}$,
$$
 \begin{aligned}
 P_{t+j}&=\log(R(x_j)R(y_j)),\\
 \widehat Q_{t+j}-j&=D^2+b_jD+c_j/2,\\
 b_j&=2u_j+r_j,\qquad c_j=2u_j(u_j+r_j)+r_j^2-2j .
 \end{aligned}
$$
Since $T(233)=350$, the old window covers $0\le j\le16$ and the
next covers $1\le j\le19$, both counted from $t$. In the next
window the penalty is $j-1$. Iterating with
$u_{j+1}=u_j+(x_j\bmod2)-(y_j\bmod2)$ gives the following values.
Each slope is constant over the indicated lags.

| $j$ | $b_j$ | $\max c_j$ | $\max R(x_j)R(y_j)$ |
| --- | --- | --- | --- |
| 0 to 1 | 0 | 0 | 1053 |
| 2 to 8 | 3 | 5 | 2673 |
| 9 | 2 | $-16$ | 1005 |
| 10 to 13 | 4 | $-10$ | 1701 |
| 14 to 16 | 5 | $-15$ | 1917 |
| 17 | 10 | 34 | 10935 |

For $D\ge5$ the largest old quadratic after the penalty is
$D^2+5D-15/2$, by comparing at $D=5$ and then comparing slopes.
The old product is at most 2673. At $j=17$ the next window has
quadratic after the penalty $D^2+10D+18$ and product 10935.
Consequently, simultaneously for every $\beta\ge0$,
$$
 W_{t+1}^{(\beta)}-W_t^{(\beta)}
 \ge 5D+\frac{51}{2}+
 \beta\bigl((\log 10935)^2-(\log 2673)^2\bigr).
$$
For any finite $C\ge0$ choose $M$ large enough that $5D+51/2>C$.
The resulting pair violates the bound for every such coefficient.
The starting integer varies, leaving the cumulative question for
each fixed start open.
