---
name: theory/models_computation/tao_power_rate/L13837_density_of_the_sampled_fraction/_proof
desc: |
  Sum a change of measure over all dates.
  Use the order of mixed pairs to control
  nearly resonant frequencies, then linearize
  the logarithm of the limiting deficit.
tags: []
sources: []
created: 2026-12-13T12:42:57Z
updated: 2026-12-13T12:42:57Z
---

# theory/models_computation/tao_power_rate/L13837_density_of_the_sampled_fraction/_proof

[[theory/models_computation/tao_power_rate/L13837_density_of_the_sampled_fraction/_index|..]]

***

Use the notation of the statement and [[theory/models_computation/tao_power_rate/L13836_tail_of_the_sampled_maximum/_proof|L13836]].
In particular $M,R$ without arguments denote $M(Z),R(Z)$,
$L_g=3\cdot2^{-g}$ and $\mu=E_Q\ln L_g$. Here $W_n$
denotes the product on the independent forward path.
A prime refers to shifting the initial inverse path once.
Write $U_\infty=U$.

## An exact change of probability

Put $H=M+R$ and use $P$ for the original fair inverse law.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779]] gives $R(z)=\sum_g L_g R(I_g z)$ almost everywhere,
where $I_g z=(2^g z-1)/3$ and a nonintegral argument gives
zero. This follows also by disintegrating on the first gap.
All inverse tails and each $Z_n$ have densities, so all
identities hold simultaneously. The branch inequalities
for $M,R$ prove the two monotonicities. Strict positivity
for $R$ holds at $P$-almost every initial point by definition.
In fact $R$ is positive at Haar almost every unit. For the
least positive gap $e$ of the right parity, the possible
preimages $I_{e+2j}z$ are successive iterates of $y\mapsto4y+1$.
This rotation is ergodic on the ternary integers since
$v_3((4^j-1)/3)=v_3(j)$ and hence it is one cycle modulo
every power of three. Almost every $I_e z$ therefore has
some iterate in the positive set of $R$. This proves the
equivalence on units.

Under $P$, $P(R>Y)=\int_{R>Y}R\,dm\ll1/Y$ by L13779.
Thus (2) in L13836 applies for $0\le F\le K H$
with $F\ge L F'$. Joint rectangular survival tests follow
by taking minima. Given $H>Y$ let the limiting law of
$(X/H,M/H,R/H)$ be $\eta$. It exists by those tests, including
all marginal tests, as in L13836 (4). The radius $H/Y$
has an independent Pareto limit of index one. Write
$(x,m_0,r)$ for the arguments of $\eta$. For
$F=X,M,R,M-X$, respectively, put $f=x,m_0,r,m_0-x$.
Then
$$
 \int f\,d\eta=c_F/c_H,\qquad \eta\{x=0\}=0.                  \tag{1}
$$
For the last assertion use the multiplier stop (5) of L13836
with $F=H$ and the positive shifted $X$ as in the proof
at the axes.

For any continuous test $h$ on the unit cube the exact
law of the forward limits is
$$
 E\, h(X_*/H_*,M_*/H_*,R_*/H_*)
       =\frac{c_H}{c_X}\int x h(x,m_0,r)\,d\eta,\qquad
 H_*=M_*+R_* .                                                 \tag{2}
$$
To prove this even before knowing finiteness, first use
just the two coordinates $X/H,M/H$ with tests depending
only on $X/H$. In that case $X_n/H(Z_n)$ has a limit,
possibly zero, since $U_\infty<\infty$ by positive drift
and $H(Z_n)/W_n$ is monotone.

For a bounded continuous test let $h_0$ denote its value
at the starting ratios and $h_n$ its value at the ratios
at $n$. We have
$$
 E_P[X h_0\,{\bf1}_{H\le e^t}]
   =\tfrac13\sum_{n\ge1} E[h_n\,{\bf1}_{H(Z_n)\le e^t}].        \tag{3}
$$
Indeed the $n$th term of $X$ is one third of the product
of the first $n$ inverse multipliers. Tilting them by this
product gives precisely the law of the $n$ independent
forward gaps in reverse order, with the suffix still fair.
All sums are absolutely convergent by $X\le H$ on the left
and the same identity for the absolute value.

Divide by $t$ and send $t$ to infinity. The left tends to
$c_H\int x h\,d\eta$ by integrating the tail with weight
$(X/H)h_0$ and subtracting a bounded endpoint. On the
right we claim that
$$
                    n^{-1}\ln H(Z_n)\longrightarrow\mu
                    \quad\text{almost surely}.                \tag{4}
$$
The nonnegative successive increments of $H(Z_n)/W_n$
each have finite expectation $\mu c_H$. Indeed cancelling
the product by the same change of probability leaves just
$E_P(H-L H')$. Thus the sum of the first $n$ increments
exceeds $e^{\epsilon n}$ only finitely often almost surely.
The initial term is positive and finite, so (4) follows
by the strong law. Now in (3) the portion through
$(1-\epsilon)t/\mu$ has the same normalized limit as
without the indicator there by (4) and bounded convergence.
The part past $(1+\epsilon)t/\mu$ is negligible because
$H(Z_n)\ge W_n/3$ and the lower deviation of $\ln W_n$
is exponentially small by an exponential moment near zero.
The middle part costs $O(\epsilon)$ after normalization.
For any tests for which $h_n$ converges, this proves (2)
since $1/(3\mu)=c_X$.

Applied to the first coordinate it excludes an infinite
$H_*$, since the right side gives zero mass to $x=0$.
Now all ratios converge and (2) holds in full. Divide
$f$ by $x$ by monotone truncation and use (1) to prove
$E[F_*/X_*]=c_F/c_X$ for $F=M,R,M-X$, with
$(M-X)_*=M_*-X_*$. In particular (2) also determines $\eta$
from the forward experiment.

## A summable bound for competing first gaps

Write $J_g(z)=L_g M(I_g z)$, zero off its domain. For
$\delta>0$ let $C_n$ be the event that some $g\ne G_n$
has $J_g(Z_n)\ge\delta W_n$. The actual contribution is
at least $W_n M(Z)\ge W_n/16$. Hence on $C_n$ the
second largest contribution $J_{(2)}(Z_n)$ is at least
$\min(\delta,1/16) W_n$. Its square has finite Haar integral
by [[theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_index|L13834]] (2). For any fixed $K$,
$$
       \sum_{n\ge1} P_{\rm joint}
         (C_n,\ H(Z_n)\le K W_n)<\infty .                     \tag{5}
$$
To see this, undo the tilt on each summand as in (3).
Under the fair path law the weight is the product $W$
of the first $n$ inverse multipliers and the terminal
$z$ is always the same initial ternary value. Whenever
one term counts,
$$
 H(z)\le K J_{(2)}(z)/\min(\delta,1/16).
$$
The sum of the products over the whole path is $3X$.
Consequently the left side of (5) is bounded by
$$
 3\int_{\{H\le K J_{(2)}/\min(\delta,1/16)\}}
                M R\,dm
       \ \le\ 3K^2\min(\delta,1/16)^{-2}\int J_{(2)}^2\,dm .
$$
Apply Borel–Cantelli, exhaust the integers $K$ by finiteness
of $H_*$ and take a countable sequence $\delta\downarrow0$.
Each competitor has additive term at most $1/2$ while
$W_n\to\infty$. The actual term therefore attains the
supremum alone for all sufficiently large $n$. The
recursion for $M$ gives eventual constancy of $M(Z_n)/W_n-U_n$.

## A nonlinear Fourier estimate on the forward side

Use $e(t)=\exp(2\pi i t)$. With independent $Q(g)=3\cdot4^{-g}$
forward gaps put
$$
 U=U_\infty=\sum_{i\ge0}\frac{2^{G_1+\cdots+G_i}}{3^{i+1}} .
$$
For any $J>0$ and smooth compactly supported weight $\chi$
on the real line, there exists an absolute $b>0$ such that
$$
 \left| E\left[\chi(U)e(\xi\ln(J+U))\right]\right|
          \ll_{J,\chi}(1+|\xi|)^{-b}.                          \tag{6}
$$
The same bound applies to a fixed strictly positive scaling
and nonnegative translation of $U$ with the constant allowed
to depend on both. Here it is essential to have the curvature
of the logarithm. The proof does not give power decay for
the linear phase.

Write $U=1/3+(2/3)V$ where $V$ uses independent shortcut
bits of bias $3/4$ for one, without a prescribed initial one.
The maps, outermost first, are $s_0(y)=2y$ and
$s_1(y)=(1+2y)/3$. Indeed each gap is the wait until the
next one. In independent disjoint pairs let $B_i$ count
the ones in pair $i=0,1,\ldots$ and $r_i=4/3^{B_i}$.
Set $b_0=1$, $b_i=\prod_{j<i}r_j$. The log drift of $b_i$
is strictly negative. For some $0<d<1$, $E r_i^d<1$,
so $E V^d<\infty$ by subadditivity. Given the counts,
each mixed pair has an independent fair order. Its
contribution to the series is either $b_i/3$ or $2b_i/3$,
and all later slopes are unchanged. The mixed probability
is $3/8$.

First there is $\alpha>0$ with
$$
            \sup_z P(|V-z|\le u)\ll u^\alpha,\quad 0<u<1.      \tag{7}
$$
Look at the first indices $i$ with $b_i\le 16^{-j}$ for
successive $j\ge1$. These are distinct predictable choices
with $b_i>(4/9)16^{-j}$, so the counts there are independent
with the original distribution. For the first
$\lfloor\ln(1/u)/(2\ln16)\rfloor$ such choices, a fixed
positive proportion are mixed except with probability
$O(u^{\alpha_0})$ by the binomial bound. Given the counts
and all orders except the selected mixed ones, changing
the first differing choice shifts $V$ by $b_i/3$ before
a possible opposite correction smaller than $b_i/6$,
since the succeeding weights decrease by ratios at most
$9/64$. The resulting values are separated by
$\gg\sqrt u$. An interval of length $2u$ thus contains
at most one choice of the remaining fair orders for small
$u$. This proves (7).

### A sparse collection of nearly resonant frequencies

Let $T$ be large. For each $\epsilon>0$, outside an event
of probability $O_\epsilon(T^{-c})$ in the pair counts,
there is a union $\mathcal E$ of at most $T^\epsilon$
intervals of bounded length such that
$$
 \left|E(e(\beta V)\mid (B_i)_{i\ge0})\right|
            \ll_\epsilon T^{-c}\quad
       (|\beta|\le T,\ \beta\notin\mathcal E),                 \tag{8}
$$
where $c=c(\epsilon)>0$ may decrease. Indeed its magnitude
is bounded by the product of $|\cos(\pi\beta b_i/3)|$
over any selected mixed pairs. Use $L=K\lceil C\ln T/K\rceil$
pairs with $C$ a large absolute constant. Except with
probability $O(T^{-c})$ we have $b_L\le1/T$ by the drift
and an exponential moment. Partition the pairs into blocks
of length $K$, selecting the first mixed pair per block if
possible. For any small $\delta>0$ choose $K$ large so that
at most $\delta L/K$ blocks are empty, with exceptional
probability $O_\delta(T^{-c})$, by the binomial bound.

If at least $\delta L/K$ selected indices have
$\|\beta b_i/3\|_{\mathbb R/\mathbb Z}>\eta$, the product
gives (8) for fixed $\eta>0$. Otherwise remove those
blocks and the empty ones. At every retained index the
nearest integer to $\beta b_i/3$ is within $\eta$. For
two retained indices in successive blocks, knowledge
of the later integer determines the earlier one, since
their slope ratio is at most $(9/4)^{2K}$ backwards.
Choose $2\eta(1+(9/4)^{2K})<1$.

At a gap of length $l$ in indices, even with precision
$1/2$ at the ends, the number of possible earlier
integers given the later one is at most $4^{l+1}$.
Include indices $L$ and zero as endpoints with that
precision, with the integer at $L$ bounded. Gaps across
deleted blocks and the two boundary gaps have total
length at most $6\delta L+2K$. Indeed a run of $j\ge1$
deleted blocks costs at most $(j+2)K\le3jK$ indices.
Allow one further block at each boundary. Hence the count of
possible integers at zero is at most
$$
           O(1)\,2^{L/K}\,4^{12\delta L+4K+2}.
$$
Choose $\delta$ small enough, then $K$ large, with
$C$ fixed. This is at most $T^\epsilon$ for large $T$.
Each choice covers an interval of length three in $\beta$.
This proves (8) directly from the finite products.

### Linearization

It suffices to use $\chi(V)e(\xi\psi(V))$ with $\psi$
a logarithm of a positive affine function of strictly
positive slope on $[0,\infty)$. On a compact interval
containing the support in this half line its second
derivative has magnitude bounded away from zero.
Take $T=|\xi|$ large and stop at the first pair boundary
$n$ with $b_n\le T^{-2/3}$. Write $V=A+b_n V'$.
The remaining $V'$ is independent with the original law.
Except with probability $O(T^{-c})$, $n\le C_1\ln T$ by
the drift and an exponential moment. Hence there are
$O((\ln T)^2)$ possibilities for $b_n$ there, all in
$((4/9)T^{-2/3},T^{-2/3}]$. Truncate $V'$ at $T^{1/12}$
at a cost $O(T^{-d/12})$. Taylor's theorem changes
the expectation by $O(T^{-c})$ on replacing the integrand by
$$
    \chi(A)e(\xi\psi(A))e(\beta V'),\qquad
                   \beta=\xi b_n\psi'(A).
$$
Here the quadratic phase error is $O(T^{-1/6})$.
One can restore the untruncated expectation at the same cost.

Apply (8) to the independent suffix. For a fixed $b_n$
and any of its exceptional intervals the allowed $A$ on
the support lies in an interval of length $O(T^{-1/3})$,
by the lower bound on curvature. The probability for $A$
to lie in any such interval is $O(T^{-\alpha/3})$ by
(7), since $V'$ lies in a bounded interval with positive
probability independently of the stop. Use the unconditional bound
for the prefix falling in that interval with the chosen
$b_n$. The intervals are fixed after revealing the
independent suffix counts, before averaging over the
prefix. Take
$\epsilon<\alpha/4$ and sum over its possible values and
the exceptional intervals. The slope of $\psi$ is bounded
there so $|\beta|\le T$ eventually. This proves (6).

## The opposite conditional measure

For the fair pair $(X,Z)$, conditional on almost every
$Z=z$, the law of $X$ is a countable union in measure
of restrictions with a bound
$$
           \lambda(I)\le C |I|^{1-\epsilon}                   \tag{9}
$$
on intervals, for each fixed $0<\epsilon<1$. Here is
a direct proof. For a prefix $w$ of $n$ inverse gaps
of total $H$ the conditional probability is
$$
            W_w R(I_w z)/R(z),\qquad W_w=3^n2^{-H}.
$$
This is the change of variables in the density equation,
with zero off the domain. At the sampled suffix both
$R(I_w Z)$ and its real offset are at most $\exp(\delta n)$
eventually almost surely for any fixed $\delta>0$ by the
first power bounds. Also $|\ln W_w+\gamma n|\le\delta n$
eventually by the strong law with $\gamma=\ln(4/3)$.
Disintegrate and restrict to paths satisfying all three
bounds from some fixed date onward. For an interval of
length $e^{-\gamma n}$, the prefix offset must be within
$e^{\delta n} W_w$ of that interval. At fixed $H$ the
possible offsets are separated by $W_w$, since the
numerators over $2^H$ agree modulo $3^n$ and are distinct
by reading the successive powers of two. Thus at most
$O(e^{\delta n})$ prefixes per total contribute. Summing
the probability bound over $O(n)$ totals gives
$O_z(n e^{(3\delta-\gamma)n})$. Take $\delta$ small
and compare successive interval sizes. This proves (9).

## The ratio

Use the forward experiment above and fix the starting
$Z=z$. From some date $n$ on, almost surely,
$$
     M_*=J+U,\qquad J=M(Z_n)/W_n-U_n\ge M(z)>X .
$$
For any prescribed first $n$ forward gaps, $J$ on the
right is constant once $z$ is fixed. The remaining
forward gaps are independent of $X$, and $U$ is a
positive affine transform of an independent copy of
the forward series. We can drop the event of stabilization
at this date when proving nullity by domination.
For this fixed $J$, consider
$$
          \ln(1-X_*/M_*)=\ln(J-X)-\ln(J+U) .                   \tag{10}
$$
This equality is needed only on the event just described.
On $J-X\ge 1/l$, the first term has (9) on each of
the restrictions above because its inverse is Lipschitz
there. Cut the second term by nonnegative smooth compact
weights exhausting its original input. It has (6).
The difference has an $L^2$ density on each such pair of
restrictions. Indeed a measure $\lambda$ as in (9)
has $\int_{-T}^T|\widehat\lambda|^2\ll T^\epsilon$ by
majorizing with a Gaussian and integrating its transform
against pairs of points in successive distance bands.
Use $\epsilon<2b$ in (6), sum dyadically and apply
Plancherel. Exhaust $l$, the restrictions and the
weights, and take the countable union over all dates
and finite prefixes. The change of coordinates in (10)
preserves absolute continuity. This proves the asserted
property of $X_*/M_*$, even conditionally on the starting ternary
value and any fixed finite number of forward gaps, almost surely.

Finally (3) holds with cutoff $M$ on both sides, testing
any bounded continuous function of $X/M$. The tilt is
unchanged. Since $M(Z_n)/W_n$ has a finite positive limit
and $M(Z_n)\ge W_n/3$, the same argument through (4)
applies. The left side divided by $t$ tends to
$c_M\int u h(u)\,d\nu(u)$ by L13836 (4). The right side
tends to $c_X E h(X_*/M_*)$. Since $\int u\,d\nu=c_X/c_M$
and $\nu$ has no atom at zero, this gives both the formula
and absolute continuity for $\nu$.
