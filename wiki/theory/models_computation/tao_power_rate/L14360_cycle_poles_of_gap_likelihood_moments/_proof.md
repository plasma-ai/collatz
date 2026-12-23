---
name: theory/models_computation/tao_power_rate/L14360_cycle_poles_of_gap_likelihood_moments/_proof
desc: |
  Replace each word mass inside the power by the mass of the
  sampled start. Subtract the hit limit at twice the depth and
  sum each cycle from its first entry. Distinct departures
  suffice to control the numerators on compact subdisks.
tags: []
sources: []
created: 2026-12-23T00:40:38Z
updated: 2026-12-23T00:40:38Z
---

# theory/models_computation/tao_power_rate/L14360_cycle_poles_of_gap_likelihood_moments/_proof

***

For [[theory/models_computation/tao_power_rate/L14360_cycle_poles_of_gap_likelihood_moments/_index|L14360]]
use the two laws on the card. Only the last section needs the
uniform reciprocal bound on distinct shortcuts. Write $Q_b=Q\{b\}$,
$\tau=\inf\{j\ge0:x_j=1\}$, with $\tau=\infty$ on a miss, and
$r=9/16$. The sum of inverse squares on positive odd integers is
$\pi^2/8$, so $\sum_b Q_b=1$.

## 1. From a word to an individual start

Write $s_q=\sum_{i<q}g(x_i)$ and put
$$
 C_q=\prod_{i<q}\left(1+\frac1{3x_i}\right),\qquad
 Y_q(b)=\frac{4^{s_q-2q}}{b^2}.
$$
The product $2^{s_q}x_q=3^q b C_q$ gives
$$
 Y_q(b)=r^q(C_q/x_q)^2
       =x_q^{-2}\prod_{i<q}\left(\frac{3x_i+1}{4x_i}\right)^2. \tag{3}
$$
Every factor inside the square is at most $5/6$ before arrival
at one and equals one thereafter. Thus $Y_q\le1$, with
$Y_q\le(5/6)^{2q}$ if $\tau>q$, and $Y_q=Y_\tau$ if $\tau\le q$.

For a word $w$ of $q$ gaps, $P_q(w)=3^q4^{-s_q}$. Changing measure
in the nonnegative sum gives
$$
 M_q=\sum_b Q_b A(w(b))^\theta,\qquad
 A(w)=4^{s_q-2q}Q_q(w)/c .
$$
The sources of $w$ form one odd class of spacing $L_w=2^{s_q+1}$.
Indeed the empty word uses all odds. Increasing a source by the
current spacing increases its odd endpoint by $2\cdot3^q$.
Prescribing the next gap $a$ means $3x_q+1\equiv2^a\bmod 2^{a+1}$.
This selects one spacing multiple modulo $2^a$ since $3^{q+1}$
is odd. The new spacing is $2^a L_w$ and the new endpoint increment
is $2\cdot3^{q+1}$. In particular the final endpoint is required
to be odd.

For the least positive source $d$ of this class,
$$
 A(w)=Y_q(d)(1+e),\qquad
 e=\sum_{j\ge1}\frac{d^2}{(d+jL_w)^2}\le2d^2/L_w^2\le2.
$$
We only need $A(w)\le3$. In fact $A(w)>1$ when all gaps are two,
since $d=1$ and $Y_q(1)=1$. By concavity, replacing $A(w)^\theta$
by $Y_q(d)^\theta$ at $d$ costs at most $Q_d e$ including its
weight. At all other sources in this class the combined error of
using their own $Y_q(b)^\theta$ is at most $3Q_d e$. Thus the
total cost per word is $O(L_w^{-2})$. Since
$$
 \sum_w L_w^{-2}=\frac14\left(\sum_{a\ge1}4^{-a}\right)^q
                =\frac{3^{-q}}4,
$$
we have
$$
                M_q=\sum_b Q_bY_q(b)^\theta+O(3^{-q}).         \tag{4}
$$

## 2. The two depths

Put $M_\infty=\sum_{\tau<\infty}Q_bY_\tau(b)^\theta$. By (3) and
(4) we have
$$
 M_q=M_\infty+O\left(3^{-q}+(5/6)^{2\theta q}\right).
$$
Indeed when $\tau>q$ both the current power and its eventual
value, taken as zero on a miss, are at most $(5/6)^{2\theta q}$.
Use this limit estimate only at $2q$. Keep (4) at $q$ and cancel
the terms for $\tau\le q$. Then
$$
 \begin{aligned}
 R_q={}&\sum_{\tau>q} Q_b(C_q/x_q)^{2\theta}
   -\sum_{q<\tau<\infty}Q_b r^{\theta(\tau-q)} C_\tau^{2\theta}
   +E_q,\\
 E_q={}&O\left((3r^\theta)^{-q}+(625/729)^{\theta q}\right).
 \end{aligned}                                                \tag{5}
$$
Both errors decay exponentially since $3r^\theta\ge 27/16$
and $(5/6)^4/r=625/729$.

For any $j$ distinct odd departures,
$$
 \log C_j^{2\theta}
 \le\frac{2\theta}3\sum_{i=0}^{j-1}\frac1{2i+1}
 \le\frac{\theta}3\log(1+j)+O(1)
$$
with natural logs. Before a first hit or a first entry to an extra
cycle the departures are distinct. They also stay distinct on an
escape, since a repeated state gives a periodic tail. In the second
sum of (5) apply this bound at $j=\tau$. The sum is
$O_\theta((1+q)^{\theta/3})$ by writing $\tau=q+h$ and using
$\sum_{h\ge1}(1+h)^{\theta/3}r^{\theta h}<\infty$.

In the first sum of (5) separate the terms whose start has already
entered an extra cycle by date $q$. Call their sum $V_q$.
All remaining terms together are $O((1+q)^{\theta/3})$, so
$$
                  R_q-V_q=O_\theta((1+q)^{\theta/3}).          \tag{6}
$$
This remainder gives an analytic series in the open unit disk.

## 3. Summing successive laps

Multiplying the return equations around an extra cycle $\Gamma$
of least period $p$ and total halving count $s$ gives
$$
 \omega_\Gamma=\frac{2^{2s/p}}9
   =\left(\prod_{u\in\Gamma}\left(1+\frac1{3u}\right)\right)^{2/p},
 \qquad
 1<\omega_\Gamma\le\left(1+\frac1{3\min\Gamma}\right)^2
                 \le(10/9)^2.                                 \tag{7}
$$
For $b$ first entering $\Gamma$ at date $a$ set $m=\max(1,a)$.
From $m$ onward the term in $V_q$ is multiplied by
$\omega_\Gamma^{\theta p}$ every $p$ dates. Its series is therefore
$$
 Q_b\frac{N_b(t)}{1-(\omega_\Gamma^\theta t)^p},
 \qquad
 N_b(t)=\sum_{j=m}^{m+p-1}(C_j/x_j)^{2\theta}t^j.               \tag{8}
$$
If $a>0$, the last numerator date is $a+p-1$. If $a=0$, the
last is $p$, when the endpoint repeats but the $p$ departures
are distinct. In both cases, for $|t|\le d<1$,
$$
            |N_b(t)|\ll\sum_{j\ge1}(1+j)^{\theta/3}d^j
$$
independently of the start, entry date and cycle. This estimate
and (7) justify absolute summation of the geometric expansions
for $|t|<(9/10)^{2\theta}$. Together with (6) this proves
convergence of the original series near zero.

On any closed disk of radius $d<1$ group the numerators first by
cycle, writing $N_\Gamma=\sum_{b\text{ entering }\Gamma}Q_bN_b$.
These series converge normally in the open disk. Only finitely
many cycles have $d\omega_\Gamma^\theta>(1+d)/2$, by (7) and
the distinctness of their integer minima. For all other cycles
the denominator in (8) has modulus at least $(1-d)/2$.
Their fractions converge absolutely and uniformly there since
$\sum_b Q_b=1$. The finitely many remaining fractions are
meromorphic. This gives the continuation on the whole open disk.

The positive zero $\lambda=\omega_\Gamma^{-\theta}$ of each
denominator is simple. Its derivative is $-p/\lambda$ and
$N_\Gamma(\lambda)>0$ even using only starts on the cycle.
The residue $-\lambda N_\Gamma(\lambda)/p$ is strictly negative.
When several cycles give the same zero their residues add.
This proves (1).

For any one extra cycle take $b$ on it and $D=\max\Gamma$. Then
$$
             V_q\ge Q_bD^{-2\theta}
                     \left(1+\frac1{3D}\right)^{2\theta q}.
$$
By (6) at least half this bound holds for $R_q$ at all sufficiently
large $q$. This proves the exponential lower bound.

## 4. Absolute summability

Use the uniform reciprocal estimate of
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
on the shortcut path from the first through the last of any
initial list of distinct odd sites. The shortcut map halves an
even input and sends an odd $x$ to $(3x+1)/2$. A repeated
intermediate even site would give the same next odd site twice.
Thus the shortcut segment is distinct. The sum of reciprocals
on the odd list is bounded by an absolute constant, and so is
the product of its correction factors $1+1/(3x_i)$.

For $2\theta\ge1$ and each fixed start the positive terms in (5)
outside $V_q$, before weighting, sum to $O(1)$ over $q$.
Indeed the endpoints still belong to the distinct list and
$x_q^{-2\theta}\le1/x_q$. On escape use the bound on every
finite prefix. For a hit the subtracted terms sum to at most
$C_\tau^{2\theta}\sum_{h\ge1}r^{\theta h}=O_\theta(1)$.
Summing with weights $Q_b$ and adding the errors gives
$\sum_q|R_q-V_q|<\infty$. Without extra cycles $V_q=0$.
With an extra cycle the lower bound from Section 3 gives
divergence, proving (2).
