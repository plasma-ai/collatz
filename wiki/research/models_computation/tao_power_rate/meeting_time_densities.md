---
name: research/models_computation/tao_power_rate/meeting_time_densities
title: Recovering cycle densities from meeting times
desc: Two midpoints share one endpoint. Counting their meetings with a bounded time difference recovers each cycle length's share of the positive integers.
tags: []
sources: []
created: 2026-12-15T20:56:35Z
updated: 2026-12-15T20:56:35Z
---

# Recovering cycle densities from meeting times

***

Suppose an observation records only whether two trajectories reached
the same value at two specified dates. How much can one recover about
the global behavior of the map? On a family of pairs with one common
parameter, a second difference of three limiting frequencies recovers
the density entering cycles of any prescribed length. This gives a
test for convergence with an open upper bound on failures.

This is a research argument using four tier 0 results. A second reader
checked the implications for fixed and growing windows and the finite
bound, taking those results as inputs. The argument leaves the density
reaching one undetermined.

## Which global results fit together

Use $T(2n)=n$ and $T(2n+1)=3n+2$. Two positive starts are in the
same component if their forward trajectories meet, possibly at
different dates. Each component either enters a cycle or escapes every
finite set. Write $d_E$ for the density of component $E$.

* [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|The law of the first tilted minimum]] gives
  natural densities of invariant sets. Its limiting probability on
  minimum sites projects onto the component masses. In particular
  $\sum_E d_E=1$.
* [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|Strict arrivals in progressions]] supplies two
  different facts. The minimum law survives prescribed low digits,
  and every occupied component has positive density. The first fact
  licenses a common deadline. The second turns a zero exceptional
  density into a statement about every positive integer.
* [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|Balanced pair fusion, part (b1)]] controls
  translations. Its equal dates preserve a time difference modulo a
  period. A meeting at unrelated dates would lose this information.
* [[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|The local time estimate for a singleton]]
  controls the spread of the first visit date. It allows the permitted
  lag to grow with the input length. The fixed-lag calculation does
  not need this input.

The [[theory/models_computation/tao_power_rate/L13789_terminal_bits/_index|one-bit and two-bit tests]] instead sample
individual starts at the critical time. Their lower bounds cannot be
applied to selected pairs at an arbitrary later time. Likewise,
[[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_index|the comparison at fixed initial spacing]] does
not cover differences of the size of the sample.

The [[theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_index|power sums of harmonic endpoint weights]]
recover moments of component densities, including those of escaping
paths. Here a different normalization recovers densities grouped by
least cycle period and puts escaping paths in the remaining mass.

## The experiment

Take integers $N\ge2$, $1\le d=o(\log N)$, $Q=2^d$, odd $0<r<Q$
and $h=\lceil129\log_2 N\rceil$. All indices, dates and lag bounds
are integers. Choose $A,B\subseteq\{1,\ldots,N\}$ of sizes at
least $\epsilon N$ for fixed $\epsilon>0$. The sets may depend on the
observed trajectories. Use the same $B$ throughout. For each $u\in A$
and $v,w\in B$ compare
$$
 x=Q(u+v)+r,\qquad y=Q(u+w)+r.
$$
These are midpoints of pairs with common endpoint $2Qu+r$.

For fixed $(u,v)$ let $M$ count the partners $w$ for which
$T^i x=T^j y$ for some $0\le i,j\le h$. Let $M_k$ count those for
which such a meeting occurs with $0\le i-j\le k$. Count a partner
only once in each count, regardless of how often it meets. The lag
is one-sided. The choice $w=v$ always gives $M\ge1$, even when no
other partner meets. Thus the ratio is defined for every sampled
start. For a nonempty table put
$$
 U_k(N)=\frac1{|A||B|}\sum_{u\in A,v\in B}\frac{M_k(u,v)}{M(u,v)},
 \qquad U_{-1}(N)=0 .
$$
If either set is empty, put every frequency equal to zero. The size
hypothesis excludes empty tables from the limits below.

Let $d_p$ be the total density entering cycles of least period $p$
and let $\delta$ be the escape density. For each fixed $k\ge0$ the
proposed formula is
$$
 U_k(N)\longrightarrow u_k
   =\sum_{p\ge1} d_p\frac{\min(k+1,p)}{p}.                 \tag{1}
$$
All limits hold along arbitrary allowed choices of $A,B,d,r$.
Writing $u_{-1}=0$, subtraction gives
$$
 u_k-u_{k-1}=\sum_{p>k}d_p/p,\qquad
 d_p=p(2u_{p-1}-u_{p-2}-u_p),\qquad
 \delta=1-\lim_{k\to\infty}u_k.                           \tag{2}
$$
The last limit takes the population limit first. The signs of the
second differences at finite $N$ need not be assumed.

There is no positive fixed point. An orbit of period two must have
one odd step, since two even steps decrease and two odd steps increase.
Starting at the odd site gives $4x=3x+1$. Hence $d_2$ is exactly the
density reaching one, and the first three frequencies give
$$
 \rho=d_2=2(2u_1-u_0-u_2).                               \tag{3}
$$
Equivalently $u_0$ gives half the density of the ordinary cycle plus
a contribution from each extra cycle. The next two measurements
remove all those other terms.

## From the common parameter to phase frequencies

Fix a component $E$ and a reference $z$ in it. Take $p$ equal to
its least cycle period or any fixed positive integer on escape.
For $T^i x=T^j z$ put $\kappa(x)=i-j\bmod p$. Advancing two
meetings to the same date on $x$ proves independence of the choice
of dates. The reference cannot repeat on escape and any repeat on a
cycle component has time difference divisible by the least period.

For $\omega^p=1$ set $f=\omega^\kappa$ on $E$ and zero elsewhere.
Then $f(Tx)=\omega^{-1}f(x)$, $f(2x)=\omega f(x)$ and
$f(3x+2)=\omega^{-1}f(2x+1)$. Equal-time fusion gives the same
value of $f$ at the two starts.

Let $W$ be odd with $1\le W\le4^d$, $s$ a fixed positive integer,
$D,D'$ nonnegative and $O_s(4^d)$, and
$t=\lfloor(\log_2 N)/2\rfloor$. For $L\le2N$, part (b1) gives
$$
 \sum_{n\le L}|f(sWn+D)-f(sWn+D')|
 \ll_s L\sqrt{(1+d)/t}+2^t=o(N).                         \tag{4}
$$
Indeed the event of meeting with equal odd counts by $t$ depends
only on the lower start modulo $2^t$. A translation by $2^t$ preserves
both words and shifts their values equally at a balanced meeting.
The progression samples one class modulo $2^{v_2(s)}$, costing at
most that fixed factor. Discard an incomplete period.

Apply (4) at $x=s(Wn+C)$ with $0\le C\le4^d$, comparing $3x$ to
$3x+2$ and $2x+1$ to $2x$. The phases cancel, so tripling preserves
$f$ up to $o(N)$ total absolute error. For the ordinary prefix mean
$F(L)$ of $f$, averaging over the residue offsets gives
$F(2L)=\omega F(L)+o(1)$ and $F(3L)=F(L)+o(1)$.
If $\omega\ne1$, take fixed $a\equiv1\bmod p$ and $b$ with
$2^a/3^b$ arbitrarily close to one, by irrational rotation.
The two prefix means at these multiples differ by at most twice
the relative length difference. Take $L$ to infinity first to get
$F(L)\to0$. If $\omega=1$ the mean tends to $d_E$. Denote the
resulting limit by $\mu$.

Set $G(n)=f(Qn+r)-\mu$. The first $d$ steps give
$T^d(Qn+r)=Wn+C$, where $W$ is three to the number of odd
departures from $r$ and $C=T^d r$. Both are at most $4^d$.
The identity follows by induction since the difference of the
states is even before date $d$. Thus $G(n)=\omega^d(f(Wn+C)-\mu)$.
Average (4) over offsets $0,\ldots,W-1$ to compare prefix sums
with consecutive sums divided by $W$. This yields
$\sup_{L\le2N}|\sum_{n\le L}G(n)|=o(N)$, using boundedness on
prefixes shorter than any fixed positive fraction of $N$.
Also $G(n+1)$ agrees with $G(n)$ in mean absolute error $o(1)$.
By (4), tripling and exact invariance under $2^p$, so does $G(mn+l)$
for fixed $m=2^{pa}3^b$ and nonnegative integers $a,b,l$.

Here is the Fourier step. Write $X=2N$ and $e(t)=\exp(2\pi it)$.
If $S=X^{-1}\sum_{n\le X}G(n)e(\alpha n)$ stays away from zero,
choose $|\alpha|\le1/2$. The shift estimate implies $\alpha\to0$.
The prefix estimate and partial summation force $X|\alpha|\to\infty$.
Fix $J$ and put $H=2^{pJ}$. Multiply each $2^{pi}$, $0\le i<J$,
by the least power of three making the product $m_i\ge H$. The
$m_i$ are distinct and below $3H$. Split the sum into residues
modulo each $m_i$ and average to get
$$
 S=\frac1{JX}\sum_{n\le X/H}G(n)
 \sum_{i<J}m_i\mathbf1_{n\le X/m_i}e(\alpha m_i n)+o_J(1).
$$
There are boundedly many boundary terms at fixed $J$ and every
residue phase tends to one. The squared norm of the inner sum is
at most $3JHX+o_J(X)$ since each cross term is a geometric sum
of size $O_J(1/|\alpha|)=o_J(X)$. Cauchy-Schwarz yields
$\limsup |S|^2\le3/J$, a contradiction as $J$ grows.

Invert the finite phase characters. Write $g$ for the indicator
of a fixed phase of $E$ at $Qn+r$, minus $d_E/p$, zero outside
$1\le n\le2N$. Its unnormalized Fourier supremum is $o(N)$.
If $P_u$ is the fraction in this phase over $v\in B$ in row $u$,
Parseval applied to the convolution with $\mathbf1_{-B}$ gives
$$
 \frac1{|A|}\sum_{u\in A}|P_u-d_E/p|^2
 \le\frac{\|\widehat g\|_\infty^2}{|A||B|}=o(1).             \tag{5}
$$
This step is why both midpoints may use the same row. It does not
authorize a separately chosen partner set for each row.

## Changing the clock

Let $P(x)$ be the site $T^i x$ at the first minimum of
$2^{i/128}T^i x$. Its date is at most $128\log_2 x$. For an odd
start $x$ and a fixed odd site $z$ with $P(z)=z$, strict arrival
at $z$ is equivalent to $P(x)=z$. Indeed the earlier weighted
states exceed the value at arrival, and the later ones are at
least that value by $P(z)=z$. The progression result at modulus $2^d$
therefore gives limiting mass $2b_z/z=\pi(z)$ among $Qn+r$ for
$1\le n\le2N$. These masses sum to one. Discard all but a fixed
finite set of such sites with total mass exceeding $1-\eta$.
The discarded fraction in every row is at most
$(2N/|B|)(\eta+o(1))$ by injectivity of $v\mapsto u+v$.

Within each represented component choose one site downstream of all
the retained heads, on the cycle if there is one. This costs only
a bounded number of further steps at fixed $\eta$. There is room
before $h$ because $h-128\log_2(2QN+r)\to\infty$.
Consequently $M/|B|$ differs in mean by $o(1)$ from the fraction
of the row in the component of $x$, by sending $\eta$ to zero.
For a cyclic component let $a$ be the least nonnegative residue of
$\kappa(x)-\kappa(y)$ modulo its period $p$. Every meeting has
$i-j\equiv a\bmod p$. Once both paths are on the cycle by $h-p$,
they meet at dates $h,h-a$. Thus the partner qualifies exactly
when $a\le k$. As the partner varies there are $\min(k+1,p)$
qualifying phases.

On an escaping component use arbitrary fixed modulus $p>k$.
A meeting with the allowed lag requires one of $k+1$ residues.
By (5) the limiting fraction within that component is at most
$(k+1)/p$. Send $p$ to infinity last. Only nonrepetition matters
here. Even arbitrarily slow escape gives a well-defined phase for
every modulus, since two different offsets would force a repeat.
For either type of component
with $d_E>0$, (5) makes the denominator $M/|B|$ at least $d_E/2$
outside a vanishing fraction of its samples. Thus the ratio is
controlled on each fixed component. Truncate to a finite set of
components of mass above $1-\eta$, use that ratios are at most
one on the rest, then let $\eta$ decrease. This proves (1).

## One growing window

For any $K\to\infty$ with $K=o(\sqrt{\log N})$, the same argument
gives $U_K(N)\to1-\delta$ if one uses the singleton estimate above.
For an escaping component take a fixed common future site $z$ for
the retained heads. On visitors to $z$ the difference of the two
first visit times to $z$ equals the time difference at any meeting,
since an escaping tail never repeats.

The first visit time to fixed $z$ for $Qn+r$ has mass $o(1)$ in
every interval of length $K+1$ of finite dates, uniformly over its
location. To check this, remove $d$ steps as above, then compare
$Wn+C$ with $Wn+D$ for uniform $0\le D<W$. Balanced fusion costs
$o(1)$ by (4)'s underlying probability bound. Discard $n\le z2^t$,
so neither start could reach $z$ before fusion, by the halving bound.
The new sample is consecutive on $[W,(2N+1)W)$. Retain a fixed
number of top binary octaves, discarding arbitrarily little mass.
Even for a partial octave $I_b=(2^b,2^{b+1}]$, the contribution
of an event $F$ to the whole sample satisfies
$$
 \frac{\#(F\cap I_b\cap[W,(2N+1)W))}{2NW}
 \le\frac{2^{b+1}\ln 3}{2NW}
 \frac1{\ln 3}\sum_{\substack{x\in F\\2^b<x\le3\cdot2^b}}\frac1x .
$$
The prefactor is bounded on every intersecting octave. On the retained
octaves the singleton estimate bounds the harmonic mass at any date
by $O(1/\sqrt{\log N})$. Sum over the window before paying the
$o(1)$ error of the fusion comparison. The earlier $d$ steps simply
shift the dates on the retained indices. The bound transfers to every row
with the same constant loss $2N/|B|$. Conditional on $u,v$ the
window for $w$ is fixed, so escape contributes zero in the limit.

## A finite bound on the same expression

For any nonempty row and $h\ge1$, with no asymptotic hypotheses,
$$
 \Pr(T^h x\notin\{1,2\})
 \le39[1-2(U_1-U_0)]\le39[1-2(2U_1-U_0-U_2)].           \tag{6}
$$
Here the frequencies and probability are computed in that row.
Averaging proves the same inequalities for the full table. Thus
showing that (3)'s expression approaches one would already force
entry into the ordinary cycle for almost every sample by the
chosen deadline. The factor 39 is only an upper bound.

Indeed an exact lag $l$ with $0\le l\le h$ is equivalent to
$T^h x=T^{h-l}y$ by advancing the meeting to date $h$ on $x$.
Set $X_v=T^h x$, $P_v=T^{h-1}x$. Let $n_s,a_s$ count occurrences
of $s$ among the $X_v,P_v$, respectively. Write $D_v$ for $M$.
For $s=X_v$ the $n_s$ partners with lag zero and $a_s$ with lag
one are disjoint since there is no fixed point. Therefore
$D_v\ge n_s+a_s$. With $L=|B|$, subtraction gives
$$
 L[1-2(U_1-U_0)]
 =\sum_{s:n_s+a_s>0}\frac{(n_s-a_s)^2}{2(n_s+a_s)}
 +\sum_v\frac{2a_{X_v}}{n_{X_v}+a_{X_v}}
        \frac{D_v-n_{X_v}-a_{X_v}}{D_v}.
$$
If $a_s<n_s/2$ or $a_s>2n_s$, the first sum pays at least
$(n_s+a_s)/18$ for that label, covering all indices with either
label there.

In each group $X_v=s\notin\{1,2\}$ at least half the indices satisfy
$a_{P_v}\ge n_s/4$ since there are at most two parents of $s$.
For such an index not covered by the first sum, $n_{P_v}\ge n_s/8$.
The partners with $X_w=P_v$ also meet. They are disjoint from the
first two classes because $P_v\ne s$ and $P_v\ne Ts$, the latter
by $T^2s\ne s$. Thus $D_v\ge n_s+a_s+n_{P_v}$. Its second summand
is at least $2q/((1+q)(9+8q))\ge2/39$ for $q=a_s/n_s$ in
$[1/2,2]$. The first sum already pays $1/18\ge2/39$ per covered
index. This proves the first inequality of (6), and $U_2\ge U_1$
gives the second.

## What the composition leaves open

The experiment uses only equalities between values. It never
tests for one particular endpoint. One can even require the
original endpoints $2Qu+r$ and $2Qv+r$ to arrive strictly at one,
selecting even $u$ and odd $v$. Strict arrival means
$T^i x>2^{(s-i)/128}$ before the first visit to one at date $s$.
The progression count modulo $4Q$ supplies $(b_1+o(1))N$ choices
on each side. They may be restricted further to sets of order $N$.

If a start $m$ misses one, removing its factors of two and taking
one odd return gives an odd unit $z\le2m$ prime to three in its
component. Strict arrivals at $z$ alone have density at least
$b_z/z\gg1/m$. So the deficit from one in (3) is positive.
Forcing $2(2U_1-U_0-U_2)$ to have upper limit at least one
on one allowed sequence would suffice for convergence. This
inequality is open.

An estimate on the number of distinct images, such as
[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|the occupation bound at future minima]],
does not count the partners of each input. Replacing the mean of
ratios by the ratio of totals changes the component weights from
$d_E$ to weights proportional to $d_E^2$. Also, a fixed row or
an arbitrarily sparse selection need not reflect (5). These are
the points to check before applying a bound on meetings.
