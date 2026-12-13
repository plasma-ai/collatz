---
name: theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_proof
desc: |
  Keep the first target during the stopped comparison.
  Integrate the starting height over one period and
  retain the full time from the first site.
tags: []
sources: []
created: 2026-12-13T01:58:34Z
updated: 2026-12-13T01:58:34Z
---

# theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_proof

[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|..]]

***

Use the notation of the statement. For a signed array
$f(z,m)$, $m\in\mathbb Z$, write
$$
 \|f\|_*=\sum_z\left(\sum_m|f(z,m)|+B\sup_m|f(z,m)|\right).
$$
Discarding sites, translating dates separately for each
site and then combining sites cannot increase this norm.

## 1. A target with bounded hitting time

Put $S=A\cup D$. Every $x$ hits $D$ by $128\log_2 x$.
Indeed take the first minimum of $2^{j/128}T^j x$. At
that date the state belongs to $D$, and the time bound
follows by comparison with the value at zero.

Also $|S\cap[1,X]|\ll_C X^{1-\eta}$ for some $\eta>0$
depending only on $d$. To see this for $D$, take
$2^k\le x<2^{k+1}$ and let $l$ count the odd steps in
the first $k$. The affine formula gives
$$
 T^k x\le 3^l(2^{-k}x+1).
$$
Indeed the added term is a sum of terms bounded by
$2^{-h}3^l$ at distances $h=1,\ldots,k$ from the end.
Membership in $D$ thus gives
$\theta l\ge(127/128)k-\theta$. The $k$ parities are
uniform on this interval. Adding $2^i$ keeps the earlier
parities and flips the parity at time $i$ by the affine
formula. Since $127/(128\theta)>1/2$, the binomial tail
saves a power. Sum over the intervals.

## 2. Retaining the first visit at a stop

Use Sections 1 and 2 of
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790]].
Start uniformly through $2^w$ at real $w>R$, with large
real $R$. Use independent fair bits with partial sum $K_i$
and let
$$
 V_i=w-i+\theta K_i,\qquad \tau=\min\{i:V_i\le R\}.
$$
At each exposed prefix through $i\le\tau$, the stage
comparison uses a start uniform through $2^{V_i}$, with
integer floors understood. Let $Z$ denote this start at
$\tau$. For every fixed $D_0>0$ the joint law of the
first site and date in $S$ differs in summed absolute
error by $O_{C,d,D_0}(R^{-D_0})$ from that of
$$
                   (y_S(Z),\tau+t_S(Z)).                     \tag{3}
$$

Indeed at a stage of height $v>R$ the comparison uses one
actual path and a path with one fresh bit and a new uniform
start at height $v-1$ or $v-1+\theta$. Their continuations
agree by $r=1+\lfloor v^{1/8}\rfloor$ except for an error
smaller than every inverse power of $v$. Pay also for any
visit to $S$ in either actual segment up to agreement.
The possible states are at most $2^{v+r+2}$, and a specified
state has at most $2^j$ preimages at time $j$. The probability
is therefore
$$
 \ll_C (r+1)2^{r-v}2^{(1-\eta)(v+r+2)}
              \ll_{C,d} 2^{-\eta v/2}.
$$
These are marginal estimates given the preceding prefix,
without conditioning on agreement. On the complement
the site and absolute date of the first hit agree. Its
date from the old start is one more than its date from
the new start. The expected number of visits
of $V_i$ to each unit interval is bounded, by restarting
at its first visit and using the binomial tail for return
against the negative drift. Summing proves (3).

## 3. The clock and the height at the stop

Take $w=b+a$ with $0\le a\le\theta$. We use $R$ fixed
or $R=B^{\epsilon/2}$ with $0<\epsilon<1$. Put
$$
 u_i=(R-b-a+i)\bmod\theta\ \in [0,\theta),\qquad
 \psi(u)=[0\le u<1]\Pr(h-\theta K_h>u\ \text{for all }h\ge1).
$$
A stop at $i$ requires $u_i<1$, with $V_i=R-u_i$.
The integral of $\psi$ is $\gamma$. For a proof, impose
only the first $n$ inequalities. The integral is the
expected positive part of the minimum of the first
$n$ nonempty partial sums of $h-\theta K_h$. At fixed
total $s=n-\theta K_n\le0$ it vanishes. At $s>0$,
repeat the increments periodically, with cumulative
sums $s_j$. Put $m_j=\min_{k\ge j}s_k$. This minimum is
attained within one period. The positive part at rotation
$j$ is $m_{j+1}-m_j$, summing to $s$ over the rotations.
The conditional law is rotation invariant. Hence the
integral is $\mathbb E(s_+)/n$, tending to $\gamma$.
Take the decreasing limit.

Extend $\Pr(\tau=i)$ by zero for $i\le0$. For
$$
 e_i=\Pr(\tau=i)-\frac{\theta}{\gamma}\psi(u_i)G(i)
$$
we have, uniformly in $a$,
$$
          \sum_i|e_i|+B\sup_i |e_i|
               \ll_\epsilon B^{-1+\epsilon} .                 \tag{4}
$$
For fixed $R$ take $B$ large enough that $R\le B^{\epsilon/2}$.
In $|i-N|\le B\ln B$ with $u_i<1$, the required count
$l$ is determined by
$$
       \theta(l-i/2)=\gamma(i-N)+R-u_i-a+O(1).
$$
Conditional on this count the first-stop condition is
exactly the strict inequalities defining $\psi(u_i)$
through $i$, on reversing the bits. The first $h_0$
reversed bits, $h_0=\lceil C_0\ln B\rceil$, differ from
fair bits in total variation by
$O(h_0^2/i+h_0|l/i-1/2|)$, by comparison with sampling
with replacement. For larger $h$ the probability of
a failed inequality is exponentially small in $h$.
Indeed for $t>0$ the conditional moment of $\exp(t K_h)$
is bounded by $(1+(l/i)(e^t-1))^h$. Expand over subsets,
using the bound $(l/i)^j$ for ones at $j$ specified places.
Use $l/i=1/2+O((\ln B)/B)$ and $1/\theta>1/2$ with small
fixed $t$. This works also for the infinite fair tail.
Choose $C_0$ so the total tail is $O(B^{-2})$.

Stirling's formula at $l$ gives the binomial mass times
$B$ as
$$
 2(B/\sqrt i)\varphi(2(l-i/2)/\sqrt i)
                         +O((1+\ln^4 B)/B^2).
$$
Replacing the leading term by $2\varphi((i-N)/(\sigma B))$
costs $O((R+1+\ln^2 B)/B)$. Since $\theta/\gamma=2\sigma$,
these errors give (4) inside the window even after summing
over its $O(B\ln B)$ dates. Outside, the Gaussian tail
and the stop probability cost less than any inverse
power of $B$. For early stops sum the binomial deviation
bound over $i\ge b-R$ up to the lower endpoint. For a late
stop test $V_i>R$ at the upper endpoint rounded down.
This proves (4).

## 4. A probability on the first sites

Write $\nu_R$ for the law obtained by choosing $u$ with
density $\psi(u)/\gamma$ on $[0,1)$, then an integer
uniform through $2^{R-u}$. For fixed large $R$ the law
of $Z$ tends to $\nu_R$ in total variation as $w\to\infty$.
Indeed take $b=\lfloor w\rfloor$. For any fixed integer
$x$ the periodic function
$$
 \psi(u)\frac{[x\le 2^{R-u}]}{\lfloor2^{R-u}\rfloor}
$$
on the circle of length $\theta$ is Riemann integrable.
Rotation by one is irrational. Its averages over long
intervals tend to the period mean uniformly in the initial
phase, by geometric sums and approximation from above
and below. This holds with weights $G(i)$ as $B\to\infty$,
by truncating the Gaussian and subdividing into intervals
of length a small fixed multiple of $B$. Use (4) and the
conditional law at $u_i$. There are only finitely many $x$
at this fixed threshold.

By (3) the law of $y_S(X)$ for uniform starts through
$2^w$ has limiting upper distance $O_{C,d,D_0}(R^{-D_0})$
in summed absolute error from the image of $\nu_R$ under
$y_S$. Varying $R$ proves the Cauchy criterion. The limiting
probability $\pi_A$ satisfies
$$
  \sum_z|\Pr_{\nu_R}(y_S=z)-\pi_A(z)|
              \ll_{C,d,D_0} R^{-D_0}                           \tag{5}
$$
uniformly in $A$, since (3) has this uniformity.

## 5. Both errors in the same interval

Now use $R=B^{\epsilon/2}$. Let $P_a(z,m)$ count the joint
probability of first site and date in $S$ for a uniform
start through $2^{b+a}$. Write $Q_u(z,j)$ for the analogous
probability through $2^{R-u}$, zero for $u\notin[0,1)$.
By (3) and (4),
$$
 P_a(z,m)=\frac{\theta}{\gamma}
          \sum_{i\in\mathbb Z}G(i)\psi(u_i)Q_{u_i}(z,m-i)
            +E_a(z,m),\qquad
 \|E_a\|_*\ll_{C,d,\epsilon}B^{-1+\epsilon}.                    \tag{6}
$$
For (3) take $D_0$ large enough to absorb a factor $1+B$.
For (4), summing over $z,m$ costs at most $\sum_i|e_i|$.
For the local part use
$$
 \sum_z\sup_m\sum_i |e_i|Q_{u_i}(z,m-i)
     \le\sup_i |e_i|\sum_{z,j}\sup_{0\le u<1}Q_u(z,j)
     \le 3\sup_i|e_i| .
$$
Indeed bound all numerators by the counts through $2^R$
and every denominator below by $\lfloor2^{R-1}\rfloor$.
Every start contributes just one first site and date.

The main terms in (6) agree at $a=0,\theta$. In the
average over $a$ every $u_i$ is uniform on a full period.
The harmonic mass for $S$ on the interval in the statement
is, by partial summation,
$$
  \int_0^\theta P_a\,\frac{da}{\theta}
             +\frac{P_\theta-P_0}{\ln3}
             +O_*(B2^{-b}),
$$
where $O_*$ measures the displayed norm. Indeed the boundary
terms have signs plus at the upper and minus at the lower
endpoint. Replacing the floors in the denominators costs
$O(2^{-b})$ in total mass. By (6) this expression equals
$$
    \sum_j G(m-j)\Pr_{\nu_R}(y_S=z,\ t_S=j)
                     +O_*(B^{-1+\epsilon}).                   \tag{7}
$$
Only $0\le j\le128R$ occur. For the Gaussian, changing
the argument by one costs $O(B^{-1})$ in summed absolute
error by unimodality and $O(B^{-2})$ in supremum by
differentiation. Replacing $G(m-j)$ by $G(m)$ therefore
costs $O_*(R/B)$. Equation (5) replaces the marginal by
$\pi_A$ since $\sum_m G(m)+B\sup_m G(m)=O(1)$.

Thus the harmonic first-site and date law at $S$ is
$\pi_A(z)G(m)$ to the required accuracy. Starting at $z$,
discard misses of $A$, shift by the exact first time
$t_A(z)$ on a hit and retain $y_A(z)$. This gives the
original first visit to $A$ since $A\subseteq S$. Apply
the norm observation at the start of the proof to obtain
(1), including arbitrary late visits.

## 6. Taking the largest first visit

For fixed $y$ let $\mu_y$ be the natural density of starts
ever visiting $y$. This exists by Section 4 with $A=\{y\}$.
It equals the sum of $\pi_A(z)$ over sites that visit $y$.
At $m=N$, multiplying $q_A$ by $\sigma B\sqrt{2\pi}$
gives a sum with the same weights multiplied by
$\exp(-t_A(z)^2/(2\sigma^2 B^2))$. It is bounded by
$\mu_y$ and tends to it for fixed $y$. By the uniform
error in (1) the limit of the normalized maximum is
$\sup_y\mu_y$. Each finite sample has finite support.

The component densities sum to one by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]],
which identifies them with masses in a probability on
positive integers. Each is positive because after an
odd return the component contains an odd site prime to
three, and
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
gives a positive fraction of visitors there. Clearly
$\mu_y\le d_{E(y)}$ for the component $E(y)$ of $y$.
On a cycle equality holds. In an escaping component $E$
fix $x\in E$ and take $y_j=T^j x$. For $A=\{y_j\}$
the first site in $A\cup D$ varies with $j$, so to pass
to the limit use instead the first site in $D$ alone.
Its limiting law gives mass $d_E$ to $E$ by invariance.
The mass on sites in $D$ visiting $y_j$ is a lower bound
for $\mu_{y_j}$ and tends to $d_E$ since each such site
in $E$ eventually joins the same path. This proves the
maximum formula.

Only two maps to one, and only one and four map to two.
Thus $\mu_4=\rho$. The component densities attain their
supremum since only finitely many exceed half of it.
Their maximum is one exactly when there is just one
component, since each has positive density.
This proves (2).
