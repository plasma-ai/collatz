---
name: theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_proof
desc: |
  Average the first site law over two changes of height.
  Renewal gives a bound in terms of rotation frequencies.
  Combine harmonic powers of the limiting walk in one
  bounded test to recover the same order from below.
tags: []
sources: []
created: 2026-12-22T05:54:34Z
updated: 2026-12-22T05:54:34Z
---

# theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_proof

***

For [[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]]
we use the finite-target limit, a residue estimate and renewal
for the walk with steps $-1,\theta-1$. Labels below refer to
`paper/parts/p01_one_random_start/entrance_rates.tex` unless
another file is named. Put
$$
 m(h)=\liminf_{R\to\infty}d_{\rm TV}(\alpha_{R,h},\pi_R),\quad
 a=\frac{\pi^2}{2\gamma^3},\quad
 \delta_k=k\theta-\lfloor k\theta+1/2\rfloor,\quad
 d_k(h)=\frac{\exp(-ah\delta_k^2)}k\quad(k\ge1).
$$

## Size and concentration of the series

We have $D(h)^2=\sum_{k\ge1}d_k(h)^2$. Each summand is
positive and at most $1/k^2$. Since $2^p=3^q$ is impossible
for positive integers $p,q$, every $\delta_k$ is nonzero.
Thus $D(h)$ decreases to zero by dominated convergence.

As in `entrance_series` let $q$ be the first positive integer
with $|\delta_q|\le(ah)^{-1/2}$. Partition the circle into
$N=\lceil\sqrt{ah}\rceil$ equal arcs and use the difference
of two of $0,\theta,\ldots,N\theta$ in the same arc. Then
$q\le N$ and $D(h)\ge d_q(h)\ge e^{-1}/q\gg h^{-1/2}$.
Also $|d_k'(t)|\le1/(ekt)$. The triangle inequality in
$\ell^2$ gives $D(h-\sqrt h)-D(h)\ll\sqrt h/(h-\sqrt h)$
for $h\ge4$, hence $D(h-\sqrt h)\ll D(h)$.

In a block of $q$ consecutive indices, distinct points
$k\theta$ modulo one are separated by more than $(ah)^{-1/2}$.
For any nonempty subset and on each occupied side of zero,
the distances in increasing order are at least
$b+\ell/\sqrt{ah}$, $\ell\ge0$, with $b$ the first distance.
Hence the sum of $\exp(-2ah\delta_k^2)$ over the subset is
at most $2\sum_{\ell\ge0}e^{-2\ell^2}$ times its maximum.
On the blocks $[lq,(l+1)q)$ for $l\ge1$ this gives a total
contribution $O(q^{-2})$ to $D(h)^2$. It is absorbed by
$d_q(h)^2$. On each of the blocks
$$
 I_j=\{k:2^j\le k<2^{j+1},\ k\le q\},
 \qquad 0\le j\le\lfloor\log_2 q\rfloor,
$$
the factor $k^{-2}$ varies by at most four. Thus
$$
 D(h)^2\asymp\sum_j\max_{k\in I_j}d_k(h)^2 .
$$

## Renewal in logarithmic height

Let $L_0=0$ and let the increments of $L_n$ be independent,
each taking $-1,\theta-1$ with equal probabilities. Set
$$
 \mathcal P f(t)=\tfrac12\bigl(f(t-1)+f(t+\theta-1)\bigr).
$$
The drift is $-\gamma<0$. The expected number of visits of
$x+L_n$ to any unit interval is bounded absolutely, uniformly
in $x$. Indeed, take $\eta>0$ small enough that
$\rho=\mathbb E e^{\eta L_1}<1$. After the first visit, a
return $j$ steps later needs a fresh sum at least $-1$, of
probability at most $e^\eta\rho^j$. This gives `walk_averaging`
(a) in `paper/parts/p01_one_random_start/landing_law_and_densities.tex`.

We use `entrance_renewal` in the following form. If
$f:[2,\infty)\to\mathbb C$ is locally absolutely continuous and
$$
 |f(t)|+\|f'\|_{L^2[t,t+1]}\le B\quad(t\ge2),\qquad
 |(I-\mathcal P)f(t)|\le Bt^{-2}\quad(t\ge3),
$$
then $f(\infty)$ exists and $|f(h)-f(\infty)|\ll B D(h)$ for
every $h\ge2$. Here is the derivation, including the constant
in the exponential.

Take $r\ge4$, $g(x)=f(r+x)$, extending $f$ constantly below
two, and $\chi(x)=\min(1,\max(0,x))$. Put
$b=\chi\mathcal P g-\mathcal P(\chi g)$. The differences
of the two translates of $\chi$ from $\chi$ give support
in $[-1,2]$ and $\|b\|_\infty+\|b'\|_2\ll B$ by the product
rule. Sum the iterates of
$(I-\mathcal P)(\chi g)=b+\chi(I-\mathcal P)g$. The left
telescopes since $x+L_n\to-\infty$ almost surely. The last
term costs $O(B\sum_{l\ge0}(r+l)^{-2})$ by the visit bound.
This gives `entrance_cutoff` for $x\ge1$,
$$
 f(r+x)=\sum_{n\ge0}\mathcal P^n b(x)+O(B/r).
$$

Write $H(v)=\sum_{n\in\mathbb Z}b(v-n)$ and
$$
 W_x(j)=\sqrt{\frac{2\gamma}{\pi x}}
   \exp\left(-\frac{2\gamma^3}{x}
              \left(j-\frac{x}{2\gamma}\right)^2\right).
$$
For large $x$ the grouping in `entrance_gaussian` gives
$$
 \sum_{n\ge0}\mathcal P^n b(x)
    =\sum_{j\in\mathbb Z} W_x(j)H(x+j\theta)+O(B/\sqrt x).
$$
Indeed a count $j\ge0$ of upward steps allows at most four
integers $n$ with $v=x-n+j\theta\in[-1,2]$, all $n\ge j$.
Put $z=(j-x/(2\gamma))/\sqrt x$. Then
$n=x/\gamma+\theta z\sqrt x-v$ and
$d=j-n/2=\gamma z\sqrt x+v/2$. For $|z|\le x^{1/12}$,
Stirling's formula and the even expansion about $j/n=1/2$
give
$$
 \begin{aligned}
 \ln\left(2^{-n}\binom nj\right)
 &=\tfrac12\ln\frac2{\pi n}-\frac{2d^2}n
    +O(n^{-1}+d^2/n^2+d^4/n^3)\\
 &=\ln W_x(j)+O((1+|z|^3)/\sqrt x).
 \end{aligned}
$$
The last error is uniformly $o(1)$, and summing the relative
errors against $W_x$ costs $O(x^{-1/2})$ by Gaussian decay.
Outside this range the fair binomial mass is at most
$e^{-2d^2/n}$ by the exponential moment bound
$\cosh(t/2)^n\le e^{nt^2/8}$ for the centered count.
This costs $O(xe^{-c x^{1/6}})$ up to $j=4x/\gamma$ and
$O(e^{-c'x})$ beyond, where $d\gg j$ and $n\ll j$.
The Gaussian tails, including $j<0$, obey the same bounds.

Let $\mathrm e(t)=e^{2\pi\mathrm i t}$ and
$\widehat H(k)=\int_0^1H(v)\mathrm e(-kv)\,dv$.
The periodic function $H$ has $\|H'\|_{L^2[0,1]}\ll B$, so by Parseval
$\sum_k4\pi^2 k^2|\widehat H(k)|^2\ll B^2$. Its Fourier
series converges absolutely by Cauchy–Schwarz. The multiplier
of $\widehat H(k)$ in the grouped sum is
$$
 \sum_j W_x(j)\mathrm e(kx+kj\theta)
 =\frac1\gamma\sum_{l\in\mathbb Z}
      e^{-ax(k\theta-l)^2}
      \mathrm e\left(kx+\frac{(k\theta-l)x}{2\gamma}\right).
$$
This is Poisson summation for the Gaussian of mass $1/\gamma$,
mean $x/(2\gamma)$ and variance $x/(4\gamma^3)$ after
normalization. The multiplier is $1/\gamma+O(e^{-ax})$ at
zero and $O(e^{-ax\|k\theta\|^2})$ elsewhere by summing on
either side of $k\theta$. Cauchy–Schwarz bounds the nonzero
terms by $O(BD(x))$. As $x^{-1/2}\ll D(x)$ this yields
$$
 \left|f(r+x)-\frac1\gamma\int_{\mathbb R} b(v)\,dv\right|
           \ll B\bigl(D(x)+1/r\bigr).
$$
For fixed $r$ the limiting oscillation is $O(B/r)$, proving
existence by taking $r$ arbitrarily large. For large $h$ take
$r=\sqrt h$ and compare both $f(h)$ and its limit with the
same integral. Use $D(h-\sqrt h)+1/\sqrt h\ll D(h)$.
Bounded $h\ge2$ follows from $|f|\le B$ and $D(h)\gg h^{-1/2}$.

## A finite set anywhere on the positive integers

By [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|the finite-set law of L14130]],
for each fixed finite $F$ the first site law $\mu_F(X)$
converges in total variation as real $X\to\infty$ to a
probability $\varpi_F$ on $F\cup\{\mathrm{none}\}$. For
fixed $R$, $R2^h$ runs through the full real tail $[2R,\infty)$.
In particular this identifies $\pi_R$.

Fix $|F|\le R$, put $u=\log_2 R$ and let $\xi_t=\mu_F(2^{u+t})$
for $t\ge1$. The first site $G=\Lambda_F$ satisfies $G(Tx)=G(x)$
outside $F$, including on every miss. In `one_step_averaging` (c)
of `paper/parts/p01_one_random_start/landing_law_and_densities.tex`
the defect bound is
$$
 \#(F\cap[1,N])\le K2^{\epsilon u}N^{1-\epsilon}\qquad(N\ge1)
$$
with $K=\epsilon=1$. At height $w=u+t$, exponent two gives
$$
 \|2\xi_t-\xi_{t-1}-\xi_{t+\theta-1}\|_1\ll t^{-2}\qquad(t\ge3).
$$

To see the uniformity, use `eng_residue_lemma` (iii) of
`paper/parts/p07_machinery/ternary_digits.tex`. For any integer
$d\ge1$ and a uniform $y$ on at least $\max(3,2^d)$ consecutive
positive integers, conditioning on any class modulo three
changes the law of $(T^dy,J_d(y))$ in sum norm by $O_B(d^{-B})$
for every $B>0$. Here $J_d$ counts odd departures before time
$d$. Replacing $G(x)$ by $G(Tx)$ costs $O(R2^{-w})$. Up to
$O(2^{-w})$ the two parities have equal weights, the even
branch is uniform through $2^{w-1}$ and the odd branch is
uniform in the class $2\bmod 3$ through $2^{w+\theta-1}$.
Only an endpoint can differ on rounding the odd branch.

For large $t$ take $d=\lfloor\sqrt t\rfloor$. The latter
interval has at least $\max(3,2^d)$ integers before conditioning,
since $w\ge t$. Under either law of $y$ there, every atom is
$O(2^{-w})$. At most $R(2^d-1)$ starting sites meet $F$ before
time $d$, since each site has at most two preimages at one
step. Thus replacing $G(y)$ by $G(T^dy)$ costs $O(2^{d-t})$
under either law. Projecting the residue estimate with $B=4$
onto $G(T^dy)$ costs $O(d^{-4})$. This proves the stated
averaging bound for large $t$, and bounded $t$ costs a constant.

For an event $A\subseteq F\cup\{\mathrm{none}\}$ smooth the
endpoint as in `entrance_upper`. Write $X_t=2^{u+t}$ and
$$
 f(t)=X_t^{-1}\int_{(0,X_t]}
            \mathbf 1_A(G(\lceil y\rceil))\,dy .
$$
Conditioning on $y\le\lfloor X_t\rfloor$ changes $f(t)$ by
at most $1/X_t$ and gives $\xi_t(A)$. The function is locally
absolutely continuous with
$$
 f'(t)=(\ln2)\bigl(\mathbf 1_A(G(\lceil X_t\rceil))-f(t)\bigr)
$$
almost everywhere. Rounding at the three heights adds
$O(2^{-u-t})$ to the averaging error. Renewal therefore
applies with absolute $B$ and $f(\infty)=\varpi_F(A)$.
Since $2^{-h}\ll D(h)$, we get
$|\xi_h(A)-\varpi_F(A)|\ll D(h)$ for $h\ge2$. The supremum
over $A$ equals total variation, and $1\le h<2$ follows by
boundedness. This also proves $\Delta(h)\ll D(h)$ with the
same constant.

## Two bounds on one limiting difference

Extend each continuous $\psi:[-1,0]\to\mathbb C$ by zero
elsewhere. Test $y\in F_R$ by
$\psi^{(R)}(y)=\psi(\log_2(y/R))$ and a miss by zero. For
the walk put
$$
 \begin{aligned}
 \tau_u&=\min\{n\ge0:u+L_n\le0\},&
 G_\psi(u)&=\mathbb E\psi(u+L_{\tau_u}),\\
 f_\psi(t)&=(\ln2)\int_{-\infty}^t2^{u-t}G_\psi(u)\,du .
 \end{aligned}
$$
Negative drift makes $\tau_u$ finite almost surely. The
integral averages over $2^u$ uniform on $(0,2^t]$.

First take $R\to\infty$ with $h\ge1$ and an observation
horizon $n$ fixed. Each parity word of length $n$ occurs
on one residue modulo $2^n$. Indeed increasing a start by
$2^n$ preserves the first $n$ parities and changes $T^n x$
by $3^{J_n(x)}$, odd. Thus each word has two lifts with
opposite next parities, proving the assertion by induction.
The additive offset after $j$ steps is nonnegative and at
most $(3/2)^j-1$ by the two affine rules. These are the
specializations of `lemma_parity_bijection` and
`def_state_offset_correction` in
`paper/parts/front_matter/conventions_and_engines.tex`.

Each class has limiting share $2^{-n}$ and within each class
$x/R$ tends in law to the same uniform input on $(0,2^h]$.
Dividing the offsets by $R$ makes them vanish. Hence the
scaled path through $n$ converges in law to $2^{u+L_j}$,
$0\le j\le n$, with independent input and increments.
Each position avoids $1/2$ and $1$ almost surely. Score a path
zero if it stays above one through $n$. Both the expected
score and the probability of staying above one therefore
converge. The truncation error is at most the latter probability
times $\|\psi\|_\infty$. Its limiting bound tends to zero as
$n\to\infty$. This proves
$$
 \lim_{R\to\infty}\alpha_{R,h}(\psi^{(R)})=f_\psi(h),
$$
where applying a law to a test denotes expectation.

To obtain the first estimate in `entrance_walk`, for each
unit interval $I$ use Jensen's inequality and count every
visit in place of the first. This gives
$$
 \int_I|G_\psi(u)|^2\,du
 \le\int_{-1}^0|\psi(y)|^2
        \sum_{n\ge0}\Pr(L_n\in y-I)\,dy\ll\|\psi\|_2^2 .
$$
The norms of tests are on $[-1,0]$. Summing on successive
unit intervals with the geometric weights in $f_\psi$ gives
$\|f_\psi\|_\infty\ll\|\psi\|_2$. Local absolute continuity
and $f_\psi'=(\ln2)(G_\psi-f_\psi)$ almost everywhere give
the same bound for the $L^2$ norm of its derivative on each
unit interval.

Above zero the first step gives $G_\psi=\mathcal P G_\psi$,
while at and below zero $G_\psi=\psi$. Thus
$(I-\mathcal P)G_\psi$ vanishes outside $[-\theta,0]$ and
has $L^1$ norm $O(\|\psi\|_2)$. The averaging integral commutes
with translations, so
$|(I-\mathcal P)f_\psi(t)|\ll2^{-t}\|\psi\|_2$ for $t>0$.
Renewal gives a limit and, using boundedness also for $1\le h<2$,
$$
 \beta_h(\psi)=f_\psi(h)-f_\psi(\infty),\qquad
 |\beta_h(\psi)|\ll D(h)\|\psi\|_2 .
$$
For each fixed $H\ge1$ compare through $\alpha_{R,H}$ to get
$$
 \limsup_{R\to\infty}|\pi_R(\psi^{(R)})-f_\psi(\infty)|
 \le 2\|\psi\|_\infty\Delta(H)+|\beta_H(\psi)|.
$$
Both terms vanish as $H\to\infty$ by the uniform upper bound
and $D(H)\to0$. Now the tested difference at fixed $h$
converges to $\beta_h(\psi)$. Taking the lower limit in
the sum norm bound for this difference gives
$$
                 |\beta_h(\psi)|\le2m(h)\|\psi\|_\infty.
$$

## A power for each frequency

We derive `entrance_harmonics`. For large $h$ retain indices
$k\ge1$ with $|\delta_k|\le h^{-1/4}$. Seek a solution of
$$
 \tfrac12\bigl(2^{-s}+(3/2)^s\bigr)=1,\qquad
 s\ln2=2\pi\mathrm i k+w .
$$
With $\delta=\delta_k$ the left side becomes
$$
 e^{-\gamma w+\pi\mathrm i\delta}
 \cosh(\theta w/2+\pi\mathrm i\delta).
$$
The logarithm near one gives
$$
 -\gamma w+\pi\mathrm i\delta+
       \ln\cosh(\theta w/2+\pi\mathrm i\delta)=0 .
$$
The derivative in $w$ at the origin is $-\gamma\ne0$.
There is an analytic solution $w(\delta)$ through zero in
a fixed neighborhood, independent of $k$. The linear term
is $\pi\mathrm i\delta/\gamma$. Since $1+\theta/(2\gamma)=1/\gamma$,
the quadratic term of the logarithm is
$-\pi^2\delta^2/(2\gamma^2)$. Uniqueness gives
$w(-\delta)=\overline{w(\delta)}$ for real $\delta$, so
$$
 w_k=w(\delta_k)=O(|\delta_k|),\qquad
 \Re w_k=-a\delta_k^2+O(\delta_k^4).
$$
The corresponding $s=s_k$ satisfies $-1/2<\Re s<0$ and
$|1+s|\asymp k$ uniformly, since $\delta_k\ne0$.

Take $\psi_k(u)=2^{su}$ on $[-1,0]$. For $b=2^u>1$ the
power $(b2^{L_{n\wedge\tau_u}})^s$ is a martingale by
the equation for $s$. Its modulus is at most one before
stopping and at most $\sqrt2$ at the stop because the final
position is in $(1/2,1]$. Bounded convergence gives
$G_{\psi_k}(u)=b^s$. For $b\le1$ the score is $b^s$ on
$[1/2,1]$ and zero below. Hence for $t\ge1$
$$
 f_{\psi_k}(t)=2^{-t}\int_{1/2}^{2^t} b^s\,db
              =\frac{2^{ts}-2^{-t-s-1}}{1+s},
 \qquad f_{\psi_k}(\infty)=0 .
$$
The second numerator term has modulus at most half the first
since $2^{-(t+1)(1+\Re s)}\le1/2$. At $t=h$ the first has
modulus $\exp(-ah\delta_k^2+O(h\delta_k^4))$. As $h\delta_k^4\le1$,
this gives $|\beta_h(\psi_k)|\asymp d_k(h)$.

## Recovering the sum with a bounded test

Choose a maximizing index in each $I_j$ and discard those with
$|\delta_k|>h^{-1/4}$. The discarded squared weights sum to
at most $e^{-2a\sqrt h}\sum_{k\ge1}k^{-2}=o(D(h)^2)$.
For large $h$ the remaining set $E$ has $O(\ln h)$ members
and $\sum_{k\in E}d_k(h)^2\gg D(h)^2$. As in `entrance_lower` put
$$
 b=\left(\sum_{k\in E}|\beta_h(\psi_k)|^2\right)^{1/2},
 \qquad c_k=\frac{\overline{\beta_h(\psi_k)}}b,\qquad
 Q=\sum_{k\in E}c_k\psi_k .
$$
Then $\sum|c_k|^2=1$ and $\beta_h(Q)=b\gg D(h)$.
Put $Q_0(u)=\sum_{k\in E}c_k\mathrm e(ku)$. Since
$\psi_k(u)=\mathrm e(ku)e^{w_ku}$ on $[-1,0]$,
$$
 \|Q-Q_0\|_\infty\ll h^{-1/4}\sqrt{\#E}\ll1 .
$$
In a representation $n=k+l$ with $k,l\in E$, the larger
summand belongs to $[n/2,n)$, which meets at most two
dyadic blocks. Each contains at most one selected index,
so there are at most four ordered pairs. Parseval applied
to $Q_0^2$ and Cauchy–Schwarz give
$$
 \|Q_0\|_4^4
   =\sum_n\left|\sum_{k+l=n}c_kc_l\right|^2
   \le4\sum_{k,l\in E}|c_kc_l|^2=4 .
$$
Thus $\|Q\|_4\ll1$. Truncate $Q$ radially to the closed disk
of radius $A>0$ to get a continuous $Q_A$. Then
$$
 \|Q-Q_A\|_2^2\le A^{-2}\|Q\|_4^4\ll A^{-2}.
$$
By the first bound on $\beta_h$, the loss is $O(D(h)/A)$.
Choose $A$ an absolute constant large enough to lose at most
$b/2$. The second bound gives
$$
    D(h)\ll b/2\le|\beta_h(Q_A)|\le2A m(h).
$$
This test depends on $h$ alone before taking $R\to\infty$.

For bounded $h\ge1$ the first step entering $F_R$ from above
must halve its input and thus lands above $R/2$. The lower
half has mass zero under $\pi_R$ and mass exactly
$\lfloor R/2\rfloor/\lfloor R2^h\rfloor$ under $\alpha_{R,h}$
from starts there at time zero. Hence $m(h)\ge2^{-h-1}$ as
in `entrance_half`, sufficient since $D(h)$ is bounded.
This proves the lower estimate. The inequality
$m(h)\le\Delta(h)$ follows from the definitions.

## The power criterion

By the two estimates we may replace $\Delta(h)$ by $D(h)$
in the power bound. Fix real $\tau\ge1$. Following
`entrance_powers`, suppose $k^\tau\|k\theta\|\ge c_0>0$
for every positive integer $k$. For integers $j\ge0$ put
$$
 E_j(h)=\{k\ge1:j\le\sqrt h\,\|k\theta\|<j+1\}.
$$
If $l$ is a member or a positive difference of two members,
then $\|l\theta\|\le2(j+1)/\sqrt h$. Hence
$l\ge L_j=(c_0\sqrt h/(2j+2))^{1/\tau}$. The $i$th member in
increasing order is at least $iL_j$ for $i\ge1$. Thus
$$
 h^{1/\tau}\sum_{k\in E_j(h)}d_k(h)^2
 \le\left(\sum_{i\ge1}i^{-2}\right)
          \left(\frac{2j+2}{c_0}\right)^{2/\tau}e^{-2aj^2}.
$$
Sum over $j$ and take square roots. The positive infimum
can serve as $c_0$, depending only on $\tau$ since $\theta$
is fixed. Conversely, take $h=\|k\theta\|^{-2}\ge1$ for each
$k\ge1$. Then the power bound gives
$$
 e^{-a}/k\le D(h)\ll_\tau \|k\theta\|^{1/\tau},
$$
which gives a strictly positive infimum, including for $\tau=1$.

The explicit lower power follows from $D(h)\gg h^{-1/2}$.
For the upper power use `lem_irrationality_log3_2` in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`.
For $\lambda=\log_3 2$ and all integers $p\ne0,j$ it gives
$|j-\lambda p|\ge c_1|p|^{-103/25}$ with absolute $c_1>0$.
The proof there uses two integrals on adjacent intervals.
`paper/checks/elementary_checks.py` checks the denominator
and logarithmic inequalities in that proof. Taking $p$ nearest
to $k\theta$ gives $1\le p\le2k$ and
$$
 \|k\theta\|=\theta|k-\lambda p|\gg k^{-103/25}.
$$
Apply the criterion with $\tau=103/25$ to obtain
$\Delta(h)\ll h^{-25/206}$ for all $h\ge1$.
