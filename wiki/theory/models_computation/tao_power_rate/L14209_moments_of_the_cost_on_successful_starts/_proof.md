---
name: theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/_proof
desc: |
  Replace the mass of a gap word inside the power by the
  mass of the sampled integer. The resulting base is constant
  after arrival at one. Bound the error before taking the
  shifted difference and apply monotone convergence on hits.
tags: []
sources: []
created: 2026-12-22T23:06:24Z
updated: 2026-12-22T23:08:54Z
---

***

For [[theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/_index|L14209]]
use the notation of the statement. The proof uses only the
two sampling laws and the arithmetic of one gap word.
The sum of $1/b^2$ over the positive odds is $\pi^2/8$,
so $Q$ has mass one. In particular $c\le9/10$ by retaining
just $b=1,3$.

## The two bases

Since $P_q(w)=3^q4^{-s_q}$, changing measure gives
$$
 Y_q(w)=\left(\frac3{16}\right)^q Z_q(w)
       =Q_q(w)4^{s_q-2q},\qquad
 M_q(v)=\sum_b Q\{b\}\,Y_q(w(b))^v .                         \tag{2}
$$
Here $w(b)$ is the word of $b$. The equality of nonnegative
sums holds even before bounding $Y_q$. Replace the mass inside
$Y_q$ by the individual mass to get
$$
 B_q(b)=Q\{b\}4^{s_q-2q}
       =c\left(x_q\prod_{i=0}^{q-1}\frac{4x_i}{3x_i+1}\right)^{-2}.
                                                                    \tag{3}
$$
Indeed each factor is $2^{2-r_{i+1}}x_i/x_{i+1}$. Before
arrival $x_i\ge3$, so the factor lies between $6/5$ and $4/3$.
At one it is exactly one. Hence $B_q\le c$ and
$$
 B_q(b)=e^{-a_b}\quad(\tau(b)\le q),\qquad
 B_q(b)\le c e^{-\delta q}\quad(\tau(b)>q).
$$
On hits we also have
$$
       \delta\tau(b)\le a_b+\ln c\le 2\ln(4/3)\tau(b).       \tag{4}
$$
As $Q$ is finite, these bounds give the stated equivalence
of moment finiteness.

## The error of replacing the word mass

Each word occupies one binary class of spacing $L_w=2^{s_q+1}$.
For the shortcut map $T(2u)=u$, $T(2u+1)=3u+2$, write a one
followed by $r_i-1$ zeros for each gap. Append a final one
to require that the last gap ends at an odd site. Each string
of $h$ parity bits singles out one residue modulo $2^h$.
Indeed adding $2^h$ preserves those bits and increases the
site at date $h$ by $3^j$ where $j$ counts the ones. This flips
the next bit and proves the assertion by induction from $h=0$.

Let $b_w$ be the least positive source, $A=Q\{b_w\}$ and
$D=Q_q(w)-A$. Then
$$
 D=\sum_{l\ge1}\frac{c}{(b_w+lL_w)^2}\le\frac{2c}{L_w^2}.
$$
By (3) and $q\ge1$,
$$
 Y_q(w)=B_q(b_w)+4^{s_q-2q}D
       \le c\left(1+\frac1{2\cdot16^q}\right)<1 .
$$
In particular (2) is finite. For $0<v\le1$ the error at the
least source, including its outer weight, is
$$
 A B_q(b_w)^v\big[(1+D/A)^v-1\big]\le D .
$$
At all other sources in the class the total error is at most
$D$ because both powered bases are in $[0,1]$. Summing over
all words uses
$$
 \sum_w L_w^{-2}=\frac14\left(\sum_{r\ge1}4^{-r}\right)^q
                =\frac{3^{-q}}4 .
$$
Thus the replacement costs at most $c3^{-q}$. For $\tau(b)>q$
both $B_q(b)^v$ and the eventual value (taken as zero on a
miss) are at most $e^{-\delta qv}$ by (3) and (4). This gives
the uniform bound
$$
 \left|M_q(v)-\sum_{\tau(b)<\infty}Q\{b\}e^{-v a_b}\right|
            \le c3^{-q}+e^{-\delta qv}\qquad(0<v\le1).        \tag{5}
$$

## The shifted difference

Eventually $(k+1)u\le1$. Insert (5) at $v=(j+1)u$ in (1).
The absolute error is at most
$$
 2^k u^{-k}\left(c3^{-q}+e^{-\delta qu}\right)=o(1)
$$
by the assumed scale, since $\delta u<\ln 3$ eventually.
The binomial identity leaves
$$
 \sum_{\tau(b)<\infty} Q\{b\} e^{-u a_b}
                 \left(\frac{1-e^{-u a_b}}u\right)^k .         \tag{6}
$$
For $a\ge0$, $(1-e^{-ua})/u=\int_0^a e^{-ut}\,dt$ increases
to $a$ as $u$ decreases to zero. The other factor $e^{-ua}$
increases to one. By monotone convergence (6) tends to the
right side of (1), also for an infinite moment. Monotonicity
in $u$ gives the same limit along any sequence tending to
zero from above.

## Why the shift and scale matter

At $v=0$, (2) gives one, whereas the sum over hits in (5)
gives their mass. Starting the difference at zero would
introduce the miss mass multiplied by $u^{-k}$.

Even with the shift, $qu\to\infty$ alone would not control
a miss after scaling. For a fixed miss, (2) and (3) give
$$
 Q\{b\}4^{-q}\le Y_q(w(b))\le b^2 e^{-\delta q}
$$
using $s_q\ge q$ and $Q\{b\}\le Q_q(w(b))\le1$. Take
$u=(\ln\ln q)/q$ for large $q$. Then $t=Y_q(w(b))^u$ tends
to zero but is at least $Q\{b\}^u(\ln q)^{-\ln 4}$. The
contribution of this single start in (2) to the scaled
difference is $Q\{b\}t(1-t)^k/u^k$, which would diverge.
