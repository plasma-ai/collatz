---
name: theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion/_proof
desc: |
  Use distinct terminals from shifted segments and from shorter
  segments extended backwards. A small-source minimum gives the
  sampled slope. For linear deletion a surviving long advance
  forces a drop in height.
tags: []
sources: []
created: 2026-12-24T01:18:03Z
updated: 2026-12-24T01:18:03Z
---

# theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion/_proof

[[theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion/_index|..]]

We use the [card's notation](_index.md), binary logs and the
positive map throughout. Sections 1 to 5 prove (a) and (b),
using the full-layer results of L14107 and L14329. Sections
6 to 8 prove (c), identifying where the two external inputs
enter.

## 1. One depth and its terminals

For $x$ positive odd put $x_i=U^ix$, where
$U x=(3x+1)/2^{v_2(3x+1)}$. Define
$$
 D_l(x)=\prod_{i<l}\left(1+\frac1{3x_i}\right)^{-1},
 \quad h_l(x)=\log(x/D_l(x)),\quad a(x)=\log(x+1).
$$
The product starts at $i=0$. The return formula and the effect
of each shortcut on $x+1$ give
$$
 \log x_l=gl-f_l(x)+h_l(x),\qquad
 a(x_{i+1})\le a(x_i)+g.                                      \tag{1}
$$
Since $3+1/x_i\le4$ we have $G_l(x)\le\log x+2l$.
Call a segment simple if all $l+1$ sites are distinct.
On a simple segment, or whenever the $l$ departing sites are
distinct,
$$
 -\log D_l(x)\le\frac{1+\ln l}{3\ln 2}\quad(l\ge1)
$$
by summing reciprocals. With at most $b$ visits per site,
the same bound multiplied by $b$ suffices.

At depth $n$ take the forward gaps in reverse order
$d_1,\ldots,d_n$. Iteration gives
$$
 x_n=3^n2^{-G_n(x)}x+
 \sum_{i=1}^n3^{i-1}2^{-(d_1+\cdots+d_i)} .
$$
Thus the actual terminal is the representative precisely when
$x_n<2\cdot3^n$. Equivalently $x<2^{G_n(x)+1}$. To see the last
equivalence, at shortcut date $j$ compare the current state to
$2^{G_n(x)+1-j}3^{J_j}$, where $J_j$ counts odd departures so
far. The threshold is even before each step. A halving preserves
the comparison, and the odd step sends a state below the threshold
strictly below three halves of it, and a state above it strictly
above three halves.

Conversely undo a word from $A_n$ in its given order by replacing
$z$ with $(2^{d_i}z-1)/3$. The congruence gives integrality and
leaves the suffix congruence modulo $3^{n-i}$. Each quotient is
positive and odd, and the forward gap is exactly $d_i$ because
$z$ was odd. This proves a bijection between words and the odd
sources satisfying the terminal restriction. Reversal is only
at a single depth.

The word mass is $2^n3^{-G_n(x)}=C^{-n}(x_n D_n(x)/x)^s$.
As in [[theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments/_proof|L14329, Section 1]],
the normalized sum is therefore
$$
 \frac{H_n(p)}{R(p)^n}
 =\sum_{\substack{x\ge1\ \mathrm{odd}\\
                   x_n<2\cdot3^n,\ x_n\notin F_n}}
  2^{-p h_n(x)-(s-p) f_n(x)} .                               \tag{2}
$$
An included surviving word contributes to $H_n(p)$ a term
whose logarithm is
$$
 Mn-p h_n(x)-(s-p)f_n(x)
 = Bn-s h_n(x)+(s-p)\log x_n .                               \tag{3}
$$
Here $M=B+g(s-p)$. The sum over sources in (2) need not be
finite in cardinality. Its summands are nonnegative.

For a lap of $l$ returns in $G$ shortcuts, the product gives
$s l<G\le2l$. Every lap site $z$ satisfies
$$
 z<3^G\le 3^{2l}.                                             \tag{4}
$$
Indeed $(2^G-3^l)z$ is a positive integer offset at most
$\sum_{i=0}^{G-1}2^i3^{G-1-i}=3^G-2^G$. The bound follows
by expanding the shortcut formula from $z$, with the odd
positions contributing at most the corresponding terms.
The coefficient of $z$ is at least one.

## 2. Approaching the floor with complete returns

For admissible $c$ the bound at time $G_l(x)$ gives
$$
 f_l(x)\ge k l-K'(1+\log x),\qquad
 k=\frac c{1-c},\quad K'=\frac K{1-c}.                        \tag{5}
$$
Conversely this estimate for all complete returns gives an
admissible $c=k/(1+k)$. If a shortcut interval has $j\ge1$
odd departures, start at its first odd input and take the
$j-1$ returns to the last such input. The even total $E$
is at least $k(j-1)-K'(1+\log x)$ for original start $x$.
Use $j=t-E$ and absorb the lost constant. All-even intervals
already satisfy the bound.

There are segments of $l\to\infty$ complete returns with
$\log x=o(l)$ and $f_l(x)/l\to k_*$. Indeed for each integer
$j\ge1$ take $t,y$ witnessing
$$
 E_t(y)<(c_*+1/j)t-j(1+\log y).
$$
Such witnesses exist by the supremum definition. Then
$t\to\infty$, $\log y=o(t)$, and every fixed admissible
coefficient bounds $\liminf E_t(y)/t$ from below. Thus the
fraction tends to $c_*$. As above the first odd input $x$
starts $l=t-E_t(y)-1\sim(1-c_*)t$ complete returns with
$f_l(x)\le E_t(y)$. Equation (5) gives the matching lower
limit by taking each admissible coefficient first.

If $k_*<g$, delete whole laps between repeated odd sites
until the segment is simple. The start and end are unchanged.
Each removed return costs on average more than $g$ even
departures on its lap. Thus the remaining length $m$ satisfies
$$
 g(l-m)\le f_l(x)=k_* l+o(l),\qquad
 f_m(x)\le k_*m-(g-k_*)(l-m)+o(l).
$$
In particular $m\gg l$, $\log x=o(m)$, and $f_m(x)/m\to k_*$
by (5) and nonnegativity. By (1) the endpoint has
$\log x_m\ge(g-k_*)m-o(m)$.

We will also use a converse observation. If every odd start
repeats within $O(1+\log x)$ returns and there are only finitely
many cycles, then $k_*>g$. Choose $k$ strictly between $g$ and
the least even count per return among these cycles. Full laps
satisfy (5) without loss. The transient and a partial lap have
total length $O(1+\log x)$ and cost at most this order in (5).
Apply the converse in the first paragraph.

## 3. A fixed order test

For the upper bound ignore deletions. Here is the last jump
calculation of
[[theory/g2_divergence/L14107_moments_of_inverse_prices/_proof|L14107, (1) and (2)]]
with the geometric sum taken throughout $0<p<s$.
Let $b_i$ be the representative for $(d_i,\ldots,d_1)$,
$b_0=1$, and $z_i=C^i/b_i$. The marginal of $b_n$ is that
of $A_n$. The congruence and parity give
$$
 2^{d_i} b_i=3b_{i-1}+1+2j_i3^i,\qquad j_i\ge0,
$$
since $0<3b_{i-1}+1<2\cdot3^i$. Mark zero and all dates with
$j_i>0$. At a positive marked date,
$z_i\le2^{d_i-1}(C/3)^i$. Consequently
$$
 \mathbb E[z_i^p\mathbf1_{\{i\ \mathrm{marked}\}}]
 \le \frac2{3-2^p}(C/3)^{ip},
$$
also valid at zero. After a mark the only unmarked continuation
uses the actual forward gaps from $b_i$. Indeed each required
gap is fixed by oddness of the next representative, and the
forward value is in range by the preceding strict bound.
For $l=n-i$ such returns with $f$ even departures the probability
times $(z_n/z_i)^p$ is at most $R(p)^l(2^p/3)^f$ by (1).

Divide by $R(p)^n$ and partition by the last mark $i$. The
factor left from the marked date is
$$
 (C/3)^{ip} R(p)^{-i}=2^{(g-p)i}.
$$
For $g<p<s$ this gives a bounded normalized sum. If $c_*>0$
choose an admissible positive $c$. For $i\le\delta n$,
(5) gives $f\ge k(n-i)-K'(2+si)$, a positive multiple of
$n$ for small fixed $\delta>0$ and large $n$. Here $2^p/3<1$.
For larger $i$ the marked factor alone gives exponential decay.
This proves the strict root bound. Bounded full layers at some
$q>\alpha$ follow from
[[theory/g2_divergence/L14107_moments_of_inverse_prices/_index|L14107, statements 1 and 4]],
and deletion preserves boundedness.

If $c_*=0$ take the simple segments of Section 2 with
$f_m=o(m)$. Take the largest sample $n\le m/2$. Bounded
successive ratios give $n\asymp m$, and $n+r_n\le m$ eventually
when $r_n=o(n)$. The $r_n+1$ endpoints $x_{n+i}$ for
$0\le i\le r_n$ are distinct. Each starting height
$a(x_i)\le a(x)+gi=o(n)$ guarantees inclusion by (1).
Some endpoint survives. On its segment $h_n(x_i)=o(n)$
by simplicity and $f_n(x_i)\le f_m(x)=o(n)$. For each fixed
$p>0$ this gives a term of logarithm $Mn+o(n)$ in (3).
This precludes strict root
saving and, for $p>\alpha$, boundedness.

Finally, given the first $i-1$ gaps, the next trit of the
representative modulo $3^i$ takes two distinct values according
to the parity of $d_i$. Their probabilities are $3/4,1/4$.
Later gaps do not affect this trit. Thus each prescribed
terminal has probability at most $(3/4)^n$, so the surviving
probability tends to one for $r_n=o(n)$. Since $A_n<2\cdot3^n$,
the lower root limit is at least $(C/3)^p=R(p)2^{g-p}$.
This excludes strict saving for $0<p\le g$.

## 4. The sampled slope

Assume $r_n=o(n)$. If $k_*>g$, the positive lower bound
near $s$ in
[[theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments/_index|L14329]]
transfers directly. Deletion decreases the sum and restriction
to samples cannot increase the upper limit of its normalized
logarithm. This proves (b) in this case.

Now suppose $k_*\le g$. The limit defining $\kappa$ exists
by monotonicity in the height cutoff and the available source
one. Equation (5) gives $\kappa\ge k_*$ by taking the limits
before the supremum over coefficients.

We first produce, along sampled $n\to\infty$, surviving
included segments from odd sources $z$ such that
$$
 h_n(z)=o(n),\qquad f_n(z)\le\min(g,D k_*)n+o(n).              \tag{6}
$$
If $k_*<g$, take the simple segments of Section 2 and choose
the largest sampled $n$ with $n+r_n\le m$. It tends to infinity.
The next sample $n'$ fails this test, so
$m/n<(n'+r_{n'})/n\le D+o(1)$. As in Section 3 one of the
first $r_n+1$ shifts survives with $h_n(z)=o(n)$. Its even
count is bounded both by $f_m(x)=k_*m+o(m)$ and by $gn+h_n(z)$
from (1).

At $k_*=g$ any sequence of simple segments with $m\to\infty$
and $\log x=o(m)$ works by the same choice of sample and the
second bound alone. If no such sequence exists, first repetition
takes $O(1+\log x)$ returns uniformly, since otherwise the
ratios of simple lengths to $1+\log x$ would be unbounded.
By Section 2 there must be infinitely many cycles. Take odd
cycle minima $x$ arbitrarily large, of least odd period $l$.
By (4), $\log x<2sl$. For each positive integer $j$ choose
such a minimum and the first sample $n\ge j a(x)$. For large
enough $x$ we have $n\le(D+1)j a(x)$ and $r_n<l$, since
$r_n=o(n)$ and $j$ is fixed. Choose $x\to\infty$ as $j\to\infty$.
The first $r_n+1$ shifted endpoints are distinct even across
laps. A surviving shift starts at $z$ with
$a(z)\le n/j+gr_n=o(n)$. All departing sites are at least $x$,
so $-\log D_n(z)\le n/(3x\ln2)=o(n)$. This proves (6) also
in the remaining case.

In particular $\kappa\le\min(g,Dk_*)$. If $\kappa=g$,
(6) and (2) already give $P_F(p)\le(s-p)\kappa$ for $0<p\le s$.
For $\kappa<g$, take sampled $n$ and odd sources $x$ with
$\log x=o(n)$ and $f_n(x)/n\to\kappa$, by a diagonal choice
in the defining lower limits. Then
$\log x_n\ge(g-\kappa)n-o(n)$ by (1). If any site repeats,
the terminal lies on a cycle of least period $\gg n$ by (4).
Thus each site occurs $O(1)$ times and the last $r_n+1$ sites
are distinct, whether or not there is a repeat.

Choose $0\le m\le r_n$ with $x_{n-m}\notin F_n$.
This terminal is below $2\cdot3^n$ by (1). Keep the segment
from $x_1$ to $x_{n-m}$, and prepend $m+1$ returns into $x_1$.
Indeed $x_1$ is a unit, meaning positive odd and prime to
three. Into any unit $u$ try inverse gaps $2,4$ for $u=1\bmod3$
and $1,3$ for $u=2\bmod3$. Both give positive odd integers
$(2^d u-1)/3$. At most one is divisible by three since the
two powers differ by a factor of four modulo nine. Iteration
gives a prefix with gaps at most four.

The resulting segment has exactly $n$ returns. Its new starting
logarithm is at most $\log x_1+4(m+1)=o(n)$. The prefix costs
$O(m+1)$ in even count and correction, while the retained
segment costs $O(\log(n+1))$ in correction by bounded visits.
This gives a surviving term with $h_n=o(n)$ and
$f_n\le\kappa n+o(n)$. No estimate on the return after $x_n$
was required. Equation (2) proves the upper bound for $P_F$.

For the reverse slope, fix $0\le k<\kappa$. At some fixed
$\epsilon>0$ all sufficiently late sampled depths have
$f_n(x)\ge kn$ for every odd $x$ with $\log x\le\epsilon n$.
Split (2) there. For $1<p\le s$ it is bounded above by
$$
 \zeta(p)2^{-(s-p)kn}+O_p(2^{-(p-1)\epsilon n}).
$$
For $p$ sufficiently close to $s$ the first exponent controls
the rate, so $P_F(p)\ge(s-p)k$. First take $p\uparrow s$,
then $k\uparrow\kappa$. The bound by $\zeta(p)$ alone gives
nonnegativity for $1<p\le s$, covering $\kappa=0$ and proving
$P_F(s)=0$ in all cases with $k_*\le g$. This proves (b).

## 5. Order one and higher orders

Suppose $r_n=o(n)$ and $\mathcal A(1)$ holds. On every sequence
of simple paths of $m\to\infty$ returns with $a(x)=o(m)$
we claim $\log x_m=o(m)$. Fix $0<\epsilon<1$ and take the
largest sample $n\le\epsilon m$, so $n\asymp_\epsilon m$.
Begin at $i=0$. While $i+n\le m$, test $x_{i+n}$. For a
deleted terminal advance by one return. For a surviving
terminal advance by $n$ returns.

All tested sites are distinct. The single advances cost at most
$gr_n=o(n)$ in total increase of $a$. If a long advance starts
at $a(x_i)=o(n)$ it is included by (1). By simplicity
$h_n(x_i)=o(n)$. At $p=1$, (3) gives
$$
 g\log x_{i+n}\le\log H_n(1)+s h_n(x_i)\le o(n),
$$
so the ending height is still $o(n)$. There are only
$O_\epsilon(1)$ long advances. Induction, allowing all intervening
single advances, keeps height $o_\epsilon(n)$ until fewer than
$n$ returns remain. They add at most $g\epsilon m$. Taking the
upper limit of the final height divided by $m$, then sending
$\epsilon$ down to zero, proves the claim. It contradicts
Section 2 if $k_*<g$.

If $\mathcal A(p)$ holds at some $p>1$, take
$1<q<\min(p,s)$. The original probability space with deleted
values set to zero gives $H_n(q)\le H_n(p)^{q/p}$.
Thus $\mathcal A(q)$ holds. If $k_*\le g$, part (b) gives
$$
 g(sq-1)\le P_F(q)\le(s-q)g .
$$
The left side exceeds the right by $L(q-1)>0$. Hence $k_*>g$.

Choose (5) with $k>g$. On simple segments (1) gives
$f_l(x)\le gl+\log x+O(\log(l+1))$, forcing
$l=O(1+\log x)$. The duration bound in Section 1 and at most
$\log x$ initial halvings give repetition within $O(1+\log x)$
shortcuts. On a cycle of odd minimum $u$, (5) over many laps
gives an even count per return at least $k$. By (1) the same
average is at most $g+\log(1+1/(3u))$. Thus $u$ is bounded,
so there are only finitely many cycles. This finishes (a).

## 6. Earlier endpoints and the cost of an inverse prefix

For a unit $u$ let $Q_m(u)$ be the probability that $m$ inverse
gaps from $u$ give positive odd integers at every step.
Uniformly in $u$,
$$
 Q_m(u)\ge 2^{-(L+\eta)m-o(m)} .                             \tag{7}
$$
The continuation with gaps at most four in Section 4 has
mass at least $(2/3^4)^m$, giving $\eta=s(4-s)$ with no error.
For the second choice use
[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848 (2)]]
under the finite-place rational Subspace Theorem. The largest
over units of the shortest duration of an arrival at depth $m$
is $(u_*+o(1))m$. One such list has probability at least
$2^m3^{-(u_*+o(1))m}$, giving $\eta=s(u_*-s)$. Indeed
$uH_2(1/u)=u\log u-(u-1)\log(u-1)$ increases from zero to
infinity on $u>1$. Its value at $s$ is less than $s$ since
$1/s\ne1/2$, so $\eta>0$. The value at $4$ exceeds $s$.
In (7) the error can be taken $o(n)$ uniformly for $m\le n$
by taking the maximum of the errors through $n$, using the
elementary estimate for bounded $m$.

If $\log(1+r_n)=o(n)$, there is a surviving unit
$u\le 6r_n+1$ by considering $6j+1$ for $0\le j\le r_n$.
It lies below $2\cdot3^n$ eventually. Every list counted in
$Q_n(u)$ has representative $u$, so
$$
 \log H_n(p)\ge pnL-p\log u+\log Q_n(u)\ge(B-\eta)n-o(n).
$$
This proves the necessary condition in (c). For the second
choice $1+\eta/L=(su_*-1)/L$.

Now start at a unit $x$ and take $l=n-m$ forward returns
to $y=x_l$, $1\le m<n$. Assume $y<2\cdot3^n$ and
$y\notin F_n$. After reversing those $l$ gaps from $y$,
continue backwards from $x$ for $m$ more gaps. Distinct
continuations give distinct lists of total length $n$ with
the same representative $y$. Only the full depth restriction
on $y$ matters. Their total contribution is at least
$$
 C^{pn}y^{-p}\, C^{-l}(yD_l(x)/x)^s Q_m(x).
$$
Using (7) cancels the $Lm$ from $-Ll$. Thus
$$
 \log H_n(p)\ge Bn-\eta m-s h_l(x)+(s-p)\log y-o(n).          \tag{8}
$$
Each earlier endpoint may use its own inverse continuations.

## 7. Linear deletion and a positive floor

Assume the first range in (c) and $\mathcal A(p)$. Choose
$$
 0<\lambda<s-1/p=\frac{M}{pg},\qquad
 0<b<\min\left(1,\frac{M}{\eta+g(s-p)}\right),\qquad
 \rho<\lambda+b .
$$
Both denominators are positive. If $c_*=0$, Section 2 gives
simple paths of $t\to\infty$ returns with $\log x=o(t)$ and
$f_t(x)=o(t)$. Discard the first return if necessary to start
at a unit, retaining these properties and relabeling the path.
Take the largest sample $n\le t/(2+\lambda)$, so $n\asymp t$.
Uniformly for $0\le j\le n+\lfloor\lambda n\rfloor$,
$$
 \log x_j=gj+o(n)
$$
by (1), since $f_j\le f_t$ and the correction is harmonic.
All terminals $x_{n+i}$, $0\le i\le\lfloor\lambda n\rfloor$,
are below $2\cdot3^n$. Indeed $g\lambda<gs<1$ since
$3/2<s<8/5$ by comparing integer powers.

If one such terminal survives, (3) at $x_i$ gives
$$
 \log H_n(p)\ge Mn-pgi-o(n).
$$
For a surviving $x_{n-m}$ with $1\le m\le\lfloor bn\rfloor$,
inclusion is immediate and (8) gives
$$
 \log H_n(p)\ge Mn-[\eta+g(s-p)]m-o(n).
$$
Both bounds have strictly positive linear growth by the
choices of $\lambda,b$. These are
$1+\lfloor\lambda n\rfloor+\lfloor bn\rfloor$ distinct
terminals by simplicity. Eventually this exceeds $r_n$, so
some terminal survives, contradicting $\mathcal A(p)$.

## 8. Linear deletion and repetition

Assume the second range in (c) and $\mathcal A(p)$. Put
$\tau=B/p$. Since $1<p<s$,
$0<\tau<L(1-1/s)<1$ using $s<8/5$. Choose
$$
 0<\lambda<(s+1)(1-1/p)=\tau/g,\qquad
 0<b<\min(1,B/\eta),\qquad \rho<\lambda+b .
$$
Fix $K$ large enough that
$$
 c=1/K+g\lambda<\tau,\qquad B-s/K-\eta b>0,
 \qquad \delta=\frac{B-pc}{2(s-p)}>0 .
$$
For a large unit $x$ take the first sample $n\ge K a(x)$.
Then $n=O(a(x))$. Suppose the path is simple through
$\lceil(\lambda+3+\tau/\delta)n\rceil$ returns.

Every earlier endpoint $x_{n-m}$,
$1\le m\le\lfloor bn\rfloor$, is below $2\cdot3^n$ since
$a(x)+gn\le(1/K+g)n<sn$. If one survives, (8) gives
$$
 \log H_n(p)\ge (B-s/K-\eta b)n-o(n)
$$
by simplicity and $s-p>0$. Thus all these endpoints must be
deleted for large $n$. Fewer than $\lambda n$ deletions remain.

At $i=0$ begin testing $x_{i+n}$ as in Section 5. Advance one
return on a deletion and $n$ otherwise. While $a(x_i)\le cn$,
the terminal is in range by (1) since $c<1$. A surviving
advance gives by (3) and the harmonic bound
$$
 \log H_n(p)\ge Bn-p a(x_i)
 +(s-p)(a(x_{i+n})-a(x_i))-O(\log(n+1)).
$$
Here $0\le a(z)-\log z\le1$. By $\mathcal A(p)$ the advance
lowers $a$ by at least $\delta n$ for all sufficiently large
$n$. All tested endpoints are distinct from one another and
from the earlier ones. The single advances add at most
$g\lambda n$ in total. By induction $a(x_i)\le cn$ throughout.

The assumed length accommodates $\lfloor\tau/\delta\rfloor+1$
long advances and every single advance. Indeed before that
many long advances the next test still lies in the segment.
Their total decrease exceeds $\tau n>cn$, forcing a negative
height. This proves repetition within $O(a(x))$ returns for
large units. A nonrepeating small unit would visit arbitrarily
large units, so the finite set of small starts is covered by
enlarging the constant. For arbitrary positive starts discard
initial halvings and if necessary one return from an odd
multiple of three. These cost $O(1+\log x)$ shortcuts and leave
a unit of height $O(1+\log x)$. The duration bound in Section 1
completes the shortcut estimate.

For the final cycle conclusion assume
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang (2014), Theorem 1]].
Suppose there are cycles with odd minima $x\to\infty$, least
odd periods $l$ and shortcut periods $G$. We have
$l=O(1+\log x)$ by repetition, and $l\to\infty$ by (4).
The lap product gives
$$
 0<G-sl=\sum_{i<l}\log(1+1/(3x_i))\le\frac l{3x\ln2}.
$$
As in [[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_proof|L14033, Section 5 before (9)]],
apply the theorem to $0-G\ln2+l\ln3$ with tolerance $1/100$.
The height is $G\le2l$, tending to infinity. Division by
$\ln2$ gives $G-sl\gg l^{-4.13}$ since
$4.1163051+1/100<4.13$. Hence $x\ll l^{5.13}$, impossible
with $l=O(1+\log x)$. This uses only the linear form bound.
Finitely many minima give finitely many cycles, so Section 2
implies $k_*>g$.
