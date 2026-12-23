---
name: theory/models_computation/tao_power_rate/L14305_the_first_multiplier/_proof
desc: |
  A quadratic majorant and orthogonality over one period
  bound both infinite tails. A finite calculation encloses
  the remaining sum at two different resolutions.
tags: []
sources:
  - "Benjamin Whitesides, Synchronous mergers, exact-order root pinches, almost-Mersenne density-1 contraction, and nonvanishing Fourier peaks for Mersenne Collatz orbits, version 4, Theorem 1a, DOI 10.5281/zenodo.24659333"
created: 2026-12-23T00:07:32Z
updated: 2026-12-23T00:07:32Z
---

# theory/models_computation/tao_power_rate/L14305_the_first_multiplier/_proof

***

For [[theory/models_computation/tao_power_rate/L14305_the_first_multiplier/_index|L14305]]
Use the series at prefix length zero in
[[theory/models_computation/tao_power_rate/L14304_shifted_parity_profile/_proof|L14304]].
For independent fair bits $z_j$ with partial sums $S_j$ and
$S_0=0$, put for $l\ge1$, $m\in\mathbb Z$
$$
 F(l,m)=\mathbb E\prod_{j\ge1}
 \exp(2\pi i z_j3^{m+S_{j-1}}/2^{l+j}).
$$
Negative powers of three in a phase use modular inverses.
Almost surely $S_j/j\to1/2$, so eventually the powers are ordinary
integers and the angles decay geometrically. Bounded convergence
inside each offset gives $G_1=\sum_m F(1,m)$. For $s$ bits let
$$
 B=\sum_{i\le s}z_i3^{S_{i-1}}2^{s-i},\quad
 D_h(x)=\mathbb E[\mathbf1_{\{S_s=h\}}\exp(2\pi i xB)],
 \quad Q_s(x)=\sum_{h=0}^s|D_h(x)|.
$$
The block recurrence is
$$
 F(l,m)=\sum_h D_h(3^m/2^{l+s})F(l+s,m+h).
$$

## Polynomial bound

Let $\theta=\log_2 3$, $p=\max(0,-\theta m,\theta m-l)$,
$L=8000$. We bound $|F(l,m)|$ by $f(p)=\min(1,(L/p)^2)$,
with $f(0)=1$. At $p>L$ choose a block for which the sum of
absolute weights times $f(p')$ at the end is at most $f(p)$.
Group only paths with the same end state. Iteration suffices
since absolute weights are bounded by probabilities and the
strong law eventually keeps $p$ at zero.

When the distance of $3^m/2^{l+2}$ to the nearest integer is
greater than $1/6$, group two bits. The mixed pair leaves a
total absolute weight below $0.934$. Otherwise take the centered
representative $r$ of $3^m$ modulo $2^{l+2}$, so
$|r|\le(2/3)2^l$. Then $H=\nu_2(3^m-r)-l+1$ lies in $[3,p+2]$,
by clearing odd denominators. For $H<150$ use individual bits
until the pair test succeeds and take the pair. Consecutive
failures give $r'=3^z r$ since the difference is a multiple
of the modulus of size at most $5/6$ of it. Thus persistence
through $H-2$ steps contradicts the valuation. The cost of both
short rules is at most $0.934(1-150\theta/L)^{-2}<1$ in units
of $f(p)$.

Otherwise take $H$ single bits and group $17$. Write
$3^m=r+2^{l+H-1}a$ with $a$ a dyadic unit and put $u=S_H$.
Replace the argument of $Q_{17}$ by $a3^u/2^{18}$. The error
in turns is $r3^u/2^{l+H+17}$. Use $\mathbb E B=s2^{s-2}$,
$|\exp(2\pi i x)-1|\le\sqrt{4\pi |x|}$ and
$\mathbb E\sqrt{3^u/2^H}=\rho^H$ with
$\rho=(1+\sqrt3)/(2\sqrt2)<0.966$. The mean error is at most
$\sqrt{4\pi(2/3)(17/4)}\rho^H<6(0.967)^H$.

The [[theory/models_computation/tao_power_rate/L14305_the_first_multiplier/evidence/_index|integer check]]
bounds the maximum mean over odd $a$ at $H=150,2000,5000$
by $0.080,0.040,0.020$. This maximum decreases weakly by
conditioning on one more bit. In the ranges starting there
the total absolute weights are below $0.12,0.041,0.021$.
From $H\le p+2$ and loss at most
$\max(\theta(u+17),H+17-\theta u)$, the respective lower bounds
on $p'/p$ are $0.60,0.40,0.164$. Impose no restriction on $u$
in the first range and $|u-H/2|\le0.1H,0.025H$ respectively
in the other two. Off those events the ratio $f(p')/f(p)$
is at most $25$ for $H\le p/2$, by deterministic loss,
and at most $(2H/L)^2$ otherwise. Multiplying the larger
bound by $2e^{-H/50}$ or $2e^{-H/800}$ respectively costs less
than $0.10$ by Hoeffding. Each weight bound divided by the
square of its distance bound, plus the applicable exception,
is less than one.

## Tails

Put $U=2^{22}$ and use $s=24$. For $|m|\ge U$ we have
$p'\ge1.58|m|$, hence $|F(1,m)|\le (L/1.58)^2 q_m/m^2$
where $q_m=Q_{24}(3^m/2^{25})$. The powers of three cover
all odd residues up to sign in a period $2U$ by successive
squaring, and $Q_s$ is even. At fixed $h$ the values of $B$
are distinct modulo $2^s$, since $-3^{-h}B$ forces the
reversed parities. Orthogonality over odd numerators kills
all off-diagonal terms. The triangle inequality bounds the
normalized period $L^2$ norm by
$2^{-24}\sum_h\sqrt{\binom{24}h}<0.0009=:A$.

For $V=2^jU$, $j\ge0$, the union of $[-2V,-V)$ and $[V,2V)$
covers complete periods, and the sum of $m^{-4}$ on it is at
most $2V^{-3}(7/24+1/V)$. Apply Cauchy–Schwarz on each union,
sum the geometric series and add the omitted $-U$. The total is
at most
$$
 \frac{L^2}{1.58^2 U}\left(4A\sqrt{7/24+1/U}+1/U\right)<0.012.
$$

## Finite intervals

For $40<|m|<U$ use twenty blocks of six bits with terminal bound one
and take absolute values. Round each argument down to a grid
of mesh $2^{-15}$. Add $7\cdot2^{-15}\mathbb E[B\mathbf1_{\{S_6=h\}}]$
for the displacement and clip at the count probability.
The middle bound is $8390020/2^{31}<0.004$.

For $|m|\le40$ use $N=1024$ bits. The event $S_N<40$ has
probability at most $2^{40}(3/4)^N$. Otherwise the ordinary
tail has the law of $3^{m+S_N}R/2^{N+1}$ conditional on the
prefix, for an independent
$R=\sum_i z_i3^{S_{i-1}}2^{-i}$. Subadditivity gives
$\mathbb E\sqrt R\le1/(2\sqrt2(1-\rho))$. Thus the combined
truncation error is at most
$27\cdot3^{21}\rho^N+81\cdot2^{41}(3/4)^N<0.0004$.

The arithmetic details are in `late_explicit_profile` in
`paper/parts/p02_two_starts/late_parities.tex`. At scale $P=2^{48}$
the quadrant Taylor expansion through degree $24$ costs $400/P$
including phase truncation. The one-bit central recursion
contracts the maximum norm. The $17$-bit forward transfer
contracts the sum norm. Each costs at most $1000/P$ per round
in its norm, including phase and integer truncations. For the
two block tables round moduli up to a positive multiple of
$2^{-31}$ and add one such unit to cover arithmetic. The central
error from arithmetic is at most $81\cdot1024\cdot1000/P<10^{-6}$.
The scaled central coordinates are $-5411608201549,-79577820905653$.
Divide by $P$ and allow $0.001+0.004+0.012=0.017$ on either
coordinate to obtain the two bounds.
