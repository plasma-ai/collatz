---
name: theory/models_computation/tao_power_rate/L14361_increments_of_the_reciprocal_square
desc: |
  The increment of the return-weighted square of reciprocal
  arrivals recovers the squared basin masses by least period.
  A finite sum over pairs of parents tends with bounded variation
  to the slope of the square. A power bound on the deficit of
  the square from its limiting line characterizes polynomial
  meeting and repeat deadlines. The lower bound forcing
  convergence is missing.
tags: []
sources: []
id: L14361
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2. Put
  mu_n(y)=sum_(T^n x=y) 1/x, L_n(y)=sum_(0<=j<n) [T^j y=y],
  S_n=sum_y mu_n(y)^2/L_n(y), Delta_n=S_(n+1)-S_n for n>=1.
  With c=ln(4/3)/2, let p_C be the density of a component
  under meetings at arbitrary dates, Q=sum_C (c p_C)^2,
  P_d the same sum over components of least shortcut period d,
  P=sum_d P_d. Then Delta_n=Q+P-sum_(d dividing n) d P_d+e_n
  with mean abs(e_n) tending to zero, and e_n tends to zero
  if sum_d d P_d is finite. The upper and lower limits are
  Q+P and Q+P-sum_d d P_d, allowing minus infinity. The mean
  coefficient against exp(2 pi i n t) is Q at integers, zero
  at irrationals and -sum_(q dividing d) P_d at reduced a/q
  with q>1. These determine all P_d. Sum mu_n(u) mu_n(v)
  over ordered distinct parents of each y<=4^(n+1), contracting
  every cycle of period <=n+1 to one root with just its
  outside parents. This finite sum tends to Q with summable
  absolute successive differences. Its limsup is c^2 iff all
  starts reach one, equivalently limsup Delta_n=2c^2.
  Let Z,W be independent draws from the L13778 tilted minimum
  law pi at tilt 1/128, m_n^z(y)=sum_(0<=j<n) [T^j z=y].
  Then S_n=c^2 E sum_y m_n^Z(y)m_n^W(y)/L_n(y)+C_0+o(1)
  <=nQ+O(1). For meeting pairs write tau for the least
  maximum of the two meeting dates. For eventually periodic z
  write a(z),d(z) for cycle entry time and least period.
  The error S_n-nQ is bounded iff the integral of tau on meeting
  pairs and the sum of pi(z) p_C(z) (a(z)+d(z)) over eventually
  periodic z are finite, where p_C(z) is the mass of z's
  component. Then S_n=nQ+C_1-sum_d P_d(d ceil(n/d)-n)+o(1).
  A lower bound S_n>=nQ-O(n^(1-delta)) for some 0<delta<=1
  is equivalent to polynomial bounds in Y for all actual tau
  and first repeat dates through input Y. It gives deadlines
  O(Y^(2/delta)). With c^2 in place of Q it forces entry
  to the ordinary cycle in O(Y^(1/delta)) steps. Under full
  convergence bounded error implies entry in o(x) steps as
  x tends to infinity. The real Q+P is lower semicomputable.
  A rational upper approximation within k/Y^2 for some absolute
  k>0 decides both tables through Y. Conversely these decision
  oracles compute Q+P. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13901, L13902, L14006]
created: 2026-12-23T00:42:35Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14361_increments_of_the_reciprocal_square

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14361_increments_of_the_reciprocal_square/_proof|_proof]]: Bound the variation of products at distinct parents before
contracting cycles. The denominator jumps on multiples of
the period. A second cut at the first tilted minimum controls
the pointwise tail and compares the square with the overlap
of two paths up to a convergent error.

***

**The limiting slope counts every component once. The change
over one step also distinguishes the least periods of the
cyclic components.**

## Statement

Use the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$. Two
starts meet if their paths have a common site, allowing
unequal dates. Write $p_C$ for the natural density of a
component under this relation and $C(x)$ for the component
of $x$. Put $c=\tfrac12\ln(4/3)$ and
$$
 \alpha_C=cp_C,\qquad Q=\sum_C\alpha_C^2,\qquad
 P_d=\sum_{C\text{ of least period }d}\alpha_C^2,\qquad
 P=\sum_{d\ge1}P_d .
$$
The period is the length of the eventual cycle in shortcut
steps. Count each cyclic basin once. Escaping components
contribute only to $Q$. For integers $n\ge1$ put
$$
 \mu_n(y)=\sum_{T^n x=y}\frac1x,\qquad
 L_n(y)=\sum_{0\le j<n}[T^jy=y],\qquad
 S_n=\sum_y\frac{\mu_n(y)^2}{L_n(y)},\qquad
 \Delta_n=S_{n+1}-S_n .
$$
All positive starts contribute. The denominator includes
date zero.

### Periods and extrema

One has
$$
 \Delta_n=Q+P-\sum_{d\mid n}dP_d+e_n,\qquad
 \frac1N\sum_{n=1}^N |e_n|\longrightarrow0 .                  \tag{1}
$$
If $\sum_d dP_d<\infty$, then $e_n\to0$ pointwise. In all
cases, allowing the lower limit to be minus infinity,
$$
 \limsup_n\Delta_n=Q+P,\qquad
 \liminf_n\Delta_n=Q+P-\sum_d dP_d .                           \tag{2}
$$
The mean of $\Delta_n\exp(2\pi i nt)$ over $1\le n\le N$
tends to $Q$ for integral $t$, to zero for irrational $t$
and, for reduced $t=a/q$ with $q>1$, to
$$
                          -\sum_{q\mid d} P_d .                  \tag{3}
$$
These coefficients determine every $P_d$.

### A finite sum with bounded variation

Take all outputs $y\le4^{n+1}$. Detect returns of $y$ to
itself at positive dates through $n+1$. Each detected cycle
is entirely inside the cutoff. Replace its sites by one
root, taking as its parents all the outside parents of
those sites. For an undetected site use the ordinary
parents $u$ with $Tu=y$. In both cases the parent weights
are the original $\mu_n(u)$, with no input cutoff. Let
$J_n^{\rm fin}$ sum $\mu_n(u)\mu_n(v)$ over **ordered**
distinct parents of each retained site or root. Then
$$
 J_n^{\rm fin}\to Q,\qquad
 \sum_{n\ge1}|J_{n+1}^{\rm fin}-J_n^{\rm fin}|<\infty .          \tag{4}
$$
All positive starts reach one if and only if
$J_n^{\rm fin}\ge c^2-o(1)$ along an unbounded sequence,
equivalently $\limsup_n\Delta_n\ge2c^2$. In that case
$\Delta_n$ tends to zero on even dates and $2c^2$ on odd
dates.

### Comparison with two paths

Let $\pi$ be the limiting law for uniform starts through
$X\to\infty$ of the site at the first global minimum of
$2^{j/128}T^j x$, $j\ge0$. Let $Z,W$ be independent with
this law. Put
$$
 m_n^z(y)=\sum_{0\le j<n}[T^jz=y],\qquad
 K_n(z,w)=\sum_y\frac{m_n^z(y)m_n^w(y)}{L_n(y)} .
$$
There is a finite constant $C_0$ such that
$$
         S_n=c^2\mathbb E K_n(Z,W)+C_0+o(1)\le nQ+O(1).      \tag{5}
$$
For meeting pairs put $\tau(z,w)=\min_{T^i z=T^j w}\max(i,j)$.
For eventually periodic $z$, write $a(z)$ for the date of
first cycle entry and $d(z)$ for the least period. The first
repeat is at $a(z)+d(z)$. Define
$$
 \begin{aligned}
 D_n &= nQ/c^2-\mathbb E K_n(Z,W),\\
 M(n) &= \mathbb E\big[\min(n,\tau(Z,W))\,\mathbf1_{Z,W\text{ meet}}\big],\\
 B(n) &= \sum_{z:\,a(z),d(z)\le n}
            \pi(z)p_{C(z)}(a(z)+d(z)).
 \end{aligned}
$$
The integrand in $M$ is zero on nonmeeting pairs and the
sum in $B$ uses only eventually periodic sites. Then
$$
 \begin{aligned}
 n\Pr(Z,W\text{ meet with }\tau\ge n)&\le D_n\le M(n)+B(n),\\
 B(n)&\le\frac{64}{2n}\sum_{t=2n}^{4n-1}D_t .
 \end{aligned}                                                  \tag{6}
$$
In particular $S_n=nQ+O(1)$ exactly when both $M$ and $B$
are bounded. This means a finite meeting time integral on
meeting pairs, finite $\sum_d dP_d$ and finite
$\sum_z\pi(z)p_{C(z)}a(z)$ over eventually periodic $z$.
Under these conditions a finite constant $C_1$ gives
$$
 S_n=nQ+C_1-\sum_d P_d(d\lceil n/d\rceil-n)+o(1).              \tag{7}
$$
Under full convergence the bounded error condition reduces
to finite mean cycle-entry time under $\pi$ and implies
entry in $o(x)$ steps from $x\to\infty$.

### Rates and decisions

A one-sided bound $S_n\ge nQ-O(n^{1-\delta})$ for some
$0<\delta\le1$ is equivalent to a polynomial bound in $Y$
on all actual meeting deadlines $\tau$ and first repeat
dates for starts through $Y$. The displayed bound gives
$O(Y^{2/\delta})$ for both. With $c^2$ in place of $Q$ it
forces full convergence with entry into the ordinary cycle
by $O(Y^{1/\delta})$.

The upper limit $Q+P$ admits computable increasing rational
lower approximations. For an absolute $\kappa>0$ a rational
upper approximation within $\kappa/Y^2$ suffices to decide
whether each start through $Y$ repeats and whether each pair
through $Y$ meets. Conversely oracles for these two decisions
compute $Q+P$ to arbitrary precision.

## What it says

The denominator changes on a cycle only at multiples of
its period. The whole new square at such a date contributes
to the subtraction in (1). The finite sum (4) instead joins
different entrances of the same detected cycle, even when
they do not meet at equal dates.

## What it does not give

Absolute summability in (4) gives no effective tail estimate
here. A rate relative to $nQ$ controls the time needed to see
true meetings and repetitions. It permits permanent separation.
In particular (5) gives
$$
 nc^2-S_n=nc^2\Pr(C(Z)\ne C(W))+c^2D_n-C_0+o(1).
$$
The first term on the right is at least $2nc^2p(1-p)$ for
$p=p_{C(1)}$.
The decision result requires upper information on $Q+P$.

## What was on file and what is new

L13902 gives the slope. L13901 controls a signed difference
of the reciprocal weights. Here the increments of the square
give the individual period sums and a finite approximation
to the slope with bounded variation. The
[[research/models_computation/tao_power_rate/meeting_time_densities|comparison of meetings with a bounded time difference]]
uses a different sample and recovers densities grouped by
period. Equation (3) recovers sums of squared densities
times $c^2$. The decision and rate statements in
[[theory/models_computation/tao_power_rate/L14082_one_histogram_for_repetitions_and_meetings/_index|L14082]]
use a clipped histogram of late endpoints. Here the
comparison with two tilted paths gives a constant term
and the entry and period costs in (6).

**The search behind this comparison.** The search on 2026-12-23
covered the ledger, theory and research pages and library
cards for “reciprocal square”, “powers of endpoint weights”,
“periodic basin mass”, “increments of the square”,
“return-normalized”, $\mu_n(y)^2/L_n(y)$, $S_{n+1}-S_n$,
L13902 and L14082. The comparison is confined to the corpus.
There was no literature search.

## Standing

Proved at tier 0, recorded by Plasma AI. The statement and
argument come from working notes on reciprocal arrivals.
Two Astra readers independent of the original writer and
the card author checked the argument, including detection
of long cycles, the pointwise extrema and the comparison
with pairs of paths. The [proof](_proof.md) derives the
results from the four inputs below. Their stated estimates
and the cited proof steps are taken at tier 0 without
rederiving the underlying results. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give the computable tilted law, support, atom bounds and
component masses.
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (3) to (6)]]
give the signed decomposition, component totals and summable
bounds.
[[theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_index|L13902 (2)]]
identifies the limiting slope of $S_n$.
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006, proof (4), (6) and (8)]]
controls strict arrivals with unit step costs and the mass
of origins reaching a sparse set while the tilt holds.

## How to verify

Read the [proof](_proof.md). Check the full square in the
return correction and the extra join terms before a cycle
is detected. Distinguish the average bound for multiples
from the pointwise bound in the finite lower-limit case.
In (5) check the omitted date zero in the main strict
arrival term, and in (6) average the diagonal deficit over
complete periods. All estimates are analytic.

## Roadmap

The missing lower bound in (4) along any unbounded set
of dates would imply full convergence. The estimates here
do not establish it. Independent verification remains open.
