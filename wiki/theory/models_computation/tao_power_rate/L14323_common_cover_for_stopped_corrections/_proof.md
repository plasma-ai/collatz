---
name: theory/models_computation/tao_power_rate/L14323_common_cover_for_stopped_corrections/_proof
desc: |
  Cut at a tilted minimum and count strict arrivals on each
  starting octave. Join intervals around the remaining large
  minima along their stopped paths. Visitors to a bounded
  site supply a full octave estimate even at the finest mesh.
tags: []
sources: []
created: 2026-12-23T00:38:24Z
updated: 2026-12-23T00:38:24Z
---

# theory/models_computation/tao_power_rate/L14323_common_cover_for_stopped_corrections/_proof

***

For [[theory/models_computation/tao_power_rate/L14323_common_cover_for_stopped_corrections/_index|L14323]]
we use strict arrival rows for the concentration bound,
inverse sections for the cover and fixed-target visitor
densities for the lower bound. Write $\theta=\log_2 3$.

## Cutting a stopped path

Write $x_i=T^ix$. The sites through the stopping time $t$
are distinct. A repetition would preclude a first exit or
give an earlier visit to the cycle minimum. For any subpath
the ratio of the initial site times its multiplier to the
final site is the product of $3u/(3u+1)$ over odd departures
$u$ on that subpath. In particular this gives $D(x)$ on the
whole path. By the elementary bound in
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
the number of sites through height $V\ge1$ is $O(V^{1-c})$
for some absolute $c>0$. Dyadic summation bounds the sum
of their reciprocals by an absolute constant. Thus all the
products lie in $[D_*,1]$ with $D_*>0$ absolute, as in
(1) of the proof of L14174. For a site above $B$ set its
stopping time to zero and its product to one.

Let $\ell$ be the earliest minimum time of $2^{i/16}x_i$
for $0\le i\le t$. Call $z=x_\ell$ the head. We have
$z\le x\le B$, and $z$ is its own head since the stopped
suffix is fixed by its initial site. The prefix is a strict
arrival at $z$, meaning
$$
       x_{\ell-i}>2^{i/16}z\qquad (1\le i\le\ell).
$$
This includes the empty arrival. With $j=J_\ell(x)$ and
$v=z-3^j2^{-\ell}x$ we have
$$
 D(x)=D(z)(1-v/z),\qquad
 0\le-\ln(1-v/z)\le\frac1{3z}\sum_{i\ge1}2^{-i/16}<8/z .
$$
The last inequality uses $2^{1/16}-1>(\ln 2)/16>1/24$.
In particular $0\le v\le8$. The bound on the prefix product
also holds for strict arrivals without a cutoff.

## Strict arrivals on one octave

Take $X=2^b$, $b\ge1$ integral. For any positive integer $z$
sum over all $x\in[X,2X)$ arriving strictly at $z$, with
their own durations $\ell$ and counts $j$. We claim
$$
 \frac1X\sum_x\left(1+\frac{|2j-\ell|}{\sqrt b}\right)
                       \ll \frac1z .                           \tag{2}
$$
Strictness gives $\ell\le M=16(b+1)$ and the prefix product
gives
$$
 \ell-\theta j=\log_2(X/z)+O(1),\qquad
                  3^j2^{-\ell}\gg z/X .
$$
Let $A_\ell(j)$ sum $3^j2^{-\ell}$ per strict arrival of this
duration and count, over all positive starts without the octave
restriction. Put $p_k(h)=2^{-k}\binom{k}{h}$, zero outside
$0\le h\le k$. Convolving in the count, set
$E_a=A_a-p_1*A_{a-1}$ with $A_{-1}=0$. On the constant test,
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_proof|L14169, proof (2)]]
and iteration give
$$
 \sum_{i=0}^a|E_a(i)|\ll(1+a)^{-2},\qquad
 A_\ell(j)=\sum_{a=0}^\ell\sum_{i=0}^a
                   E_a(i)p_{\ell-a}(j-i).
$$
These rows use tilt $1/16$ and include even starts and targets.
We sum the nonnegative rows on the displayed strip, bounding
the expansion by absolute values.

For a fixed shift $(a,i)$ write $k=\ell-a$ and let $S_k$
count ones in the first $k$ bits of a fair independent
sequence. The strip asks that
$k-\theta S_k$ belong to one interval of bounded length,
translated by the shift. Up to time $M$ the expected number
of visits is $O(1)$ uniformly in that translation. Indeed
after first entry the probability of a visit at lag $d$ is
$O(e^{-c_1 d})$ by positive drift $1-\theta/2$ and the
binomial tail for the fresh increments.

Weighting visits by $|2S_k-k|$ gives $O(\sqrt b)$.
Stop the martingale $(2S_k-k)^2-k$ at the earlier $\tau$ of
first entry and $M$. We get
$\mathbb E(2S_\tau-\tau)^2=\mathbb E\tau\le M$, so the first
absolute moment on entry is at most $\sqrt M$. At lag $d$ the
absolute value increases by
at most $d$, and the same conditional return bound applies.
Finally $|2i-a|\le a$. The shifted rows with weight
$1+|2j-\ell|/\sqrt b$ therefore sum to at most a constant
times
$$
 \sum_{a=0}^M (1+a)^{-2}(1+a/\sqrt b)\ll1 .
$$
Dividing by the lower bound for each arrival weight proves (2).

## The two kinds of heads

A head $z\in[Z,2Z)$, $Z=2^m$, is early if it exits in fewer
than $m$ steps. Otherwise call it late. We use the fact that
the first $m$ parities run through all words once on this
octave. Adding $2^i$ preserves the first $i$ bits and changes
$T^i$ by the odd integer $3^{J_i}$, which proves the fact
by successive lifts.

An early head exceeds $\sqrt B$ since $Tu\le2u$.
At its exit date $i$ we have $3^{J_i(z)}2^{-i}>D_*B/(2Z)$.
For fair parities these multipliers form a nonnegative
mean-one martingale. Its maximal inequality gives $O(Z^2/B)$
early heads on the octave. In a starting octave $[X,2X)$
the fraction of starts with early heads is $O(X/B)$,
since (2) costs $O(1/z)$ per head and we sum $O(Z/B)$
over dyadic $Z\le2X$. Fractions use denominator $X$ even
if we restrict starts to $x\le B$. Hence all early heads
together account for $O(1)$ reciprocal mass.

A late head has $T^m z\ge2^{-m/16}z$. If the path already
stopped at a cycle minimum at date $s<m$, the later sites
are at least $T^s z\ge2^{-s/16}z$. Even with repetitions,
expanding the affine steps gives
$$
 T^m z\le3^{J_m(z)}(z/2^m+1),
$$
since the additive terms after division by $3^{J_m(z)}$
sum to at most $\sum_{i=1}^m2^{-i}$. Thus
$J_m(z)\ge15m/(16\theta)-O(1)$. The coefficient exceeds
$1/2$, so the binomial tail and dyadic summation give, for
some absolute $0<\eta<1/2$,
$$
 \sum_{\substack{z\ge U\\z\ \mathrm{late\ head}}}\frac1z
                        \ll U^{-\eta}\qquad(U\ge1).            \tag{3}
$$

## Counting intervals at the starting scale

In $[X,2X)$ keep starts through $B$ with late heads and $D(x)$
in any $L$ intervals of length $1/X$. Their fraction is
$$
               O(q^\eta),\qquad q=L\sqrt b/X .                \tag{4}
$$
It suffices to treat $q<1$. For each head $z\le1/q$ put
$K=(qz)^{-1/2}\ge1$ and keep $|2j-\ell|\le K\sqrt b$.
The strip for $\ell-\theta j$ leaves $O(K\sqrt b)$ pairs,
since adding the two linear forms gives $(2-\theta)j$
and each $j$ allows $O(1)$ durations. At fixed $z,\ell,j$
we have $D(x)=D(z)3^j2^{-\ell}x/z$, of slope at least
$D_* /(2X)$ on any nonempty class. Each interval takes
$O(1)$ integers. Including the omitted tail by (2), this
head costs a fraction
$$
             O(qK+1/(zK))=O(\sqrt{q/z}).
$$
By (3) the sum on $[Z,2Z)$ is $O(\sqrt q\,Z^{1/2-\eta})$,
giving $O(q^\eta)$ through $1/q$. Larger heads contribute
$O(q^\eta)$ by (2) and (3).

## The common cover

First take heads $z\le\sqrt R$. They are late since $R\le B$.
Read the prefix backwards, with bit $b_i$ the parity of
$x_{\ell-i}$, and put
$$
 k_i=\sum_{h=1}^i b_h,\qquad w_i=3^{k_i}2^{-i},\qquad
 Y(i)=\tfrac13\sum_{h=1}^i b_h w_h .
$$
Then $z=w_i x_{\ell-i}+Y(i)$, so
$Y(i)\equiv z\bmod 3^{k_i}$ in the ternary integers and
$w_i<2^{-i/16}$ for $i>0$. Padding with zeros preserves
these conditions and gives limiting offset $v=Y(\ell)$.
For $3\mid z$ only doublings are possible backwards and
$v=0$. Otherwise $v$ lies in the unrestricted section
$F(z)$ with the weaker test $w_i<2^{-i/128}$. By
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, proof Section 2, (3)]]
its closed $2^{-n}$ neighborhood has length $O((1+n)^{-1/2})$
uniformly in the ternary unit.

Take $r=z/R$ and $n=\lfloor\log_2(1/r)\rfloor$. Every
mesh-$r$ cell meeting the section lies in this neighborhood.
Since $r\le R^{-1/2}$, at most $O(R/(z\sqrt{\ln R}))$
such cells occur. Each maps under $v\mapsto D(z)(1-v/z)$
to an interval of length at most $1/R$, meeting at most
two cells of the prescribed grid. The same count suffices
for the singleton offset at a multiple of three. Summing
by (3) costs $O(N_R)$ cells.

For an early head the suffix stays at or above $z^{15/16}$
through its exit by minimality and its length is at most
$\log_2 z$. Consequently
$$
 1-D(x)\le-\ln D(x)\ll z^{-1}+(\ln z)z^{-15/16}\ll B^{-1/3}.
$$
Include this interval reaching one, whether or not there are
early heads. Its cost $O(1+R B^{-1/3})$ is $O(N_R)$.

For all remaining heads use intervals of radius $9/z$ around
$D(z)$. These cover the corrections from these heads and have
total length $O(R^{-\eta/2})$ by (3). Each connected
component meets the cover already constructed, by the
following finite version of the argument after (7) in
the proof of L13826.
Indeed a terminal head gives $D(z)=1$. Otherwise
$|D(Tz)-D(z)|\le1/(3z)$ by the one-step product. At an exit
$D(Tz)=1$. Inside the box $D(Tz)$ either belongs to the
previous cover or to the interval for the head of $Tz$,
which is then in the same component. Taking this next head
advances along the stopped path, so the process terminates.

Components shorter than $1/R$ thus need only the immediate
neighbors of cells already counted. Longer ones use in total
$O(R^{1-\eta/2})$ cells by their lengths. This proves the
common bound.

## Concentration at coarser resolutions

We prove (1) for the entire set of starts, which suffices by
positivity. Discard those with early heads and those with
$x\le2R$ at total reciprocal cost $O(\ln R)$. In a remaining
starting octave $[X,2X)$, paths above $R$ throughout the stop
account for a fraction $O(R^{-\eta})$ by (2) and (3).

For the others let $v$ now denote the site just before the
first entry into $[1,R]$. We have $R<v\le2R$. Take the first
minimum of the tilted path through $v$, at a site $u>R$.
This minimum occurs at or before the original minimum, since
the latter either lies within this shorter prefix or comes
later. Thus $u$ has the same late head and terminal as $x$.
The strict arrival at $u$ costs $O(1/u)$ of the starting
octave by (2) and gives $|D(x)-D(u)|\le8/u$.

Group these $u$ by dyadic octaves $[U,2U)$, $U>R/2$. Enlarge
each interval of $I$ by $8/U$ on both sides and subdivide
into intervals of length $1/U$, using $O(LU/R)$ in total.
By (4) the contribution from this octave to the original
fraction is
$$
                 \ll (L\sqrt{\ln(2U)}/R)^\eta .
$$
Indeed the number of admissible $u$ is bounded by $U$ times
the fraction in (4), and each costs $O(1/U)$.

A second bound for this contribution is $O((U/R)^{-c_2})$
for some $c_2>0$. For $U\ge4R$ reaching $v$ from $u$ takes
at least $m=\lfloor\log_2(U/(2R))\rfloor$ steps because
$Tw\ge w/2$. Minimality through $v$ gives
$T^m u\ge2^{-m/16}u$. The same affine estimate as for (3)
forces $J_m(u)\ge15m/(16\theta)-O(1)$. The whole octave
is a union of complete residue systems modulo $2^m$, so
the binomial tail gives the bound. For smaller $U$ the
trivial bound suffices.

Sum the geometric means of the two bounds. The factors
$(U/R)^{-c_2/2}(\ln(2U)/\ln R)^{\eta/4}$ have bounded
dyadic sum starting at $U>R/2$. The fraction on the starting
octave is therefore $O((L/N_R)^{\eta/2})$, absorbing also
$R^{-\eta}$. This bounds its reciprocal mass as well.
There are $O(\ln B)$ starting octaves, proving (1) with
$\delta=\eta/2$.

## Entropy

Let $p_i$ be the probabilities of the occupied cells in a
group of mass at least $\epsilon\ln B$. The common cover
gives $H(p)\le\ln N_R+O(1)$. For $s\ge0$ at most $N_R e^{-s}$
cells have $p_i>e^s/N_R$. If there are any, (1) bounds
their total probability by
$O_\epsilon(e^{-\delta s}+\ln R/\ln B)$. Hence
$$
 \ln N_R-H(p)
 \le\sum_i p_i\max(0,\ln(N_Rp_i))
 =\int_0^{\ln N_R}\sum_{p_i>e^s/N_R}p_i\,ds
 \ll_\epsilon 1+\frac{\ln R\ln N_R}{\ln B}.
$$
This gives the asserted estimates for $R=\lceil\ln B\rceil$
as $B\to\infty$.

## A full group at every resolution

For $w(G)\ge\epsilon\ln B$ and large $B$, the group contains
a head $z\le H_0(\epsilon)$ prime to three. Indeed the early
heads cost $O(1)$ in reciprocal mass and the late heads above
$H_0$ cost $O(H_0^{-\eta}\ln B)$ by (2) and (3). Choose
$H_0$ large enough. For each remaining multiple of three
only initial halvings can lead to it, giving bounded total
mass on this finite list. A head shares the label of every
start giving that head.

Fix a finite list of targets prime to three. For each $z$
on the list we show that for large $B$, on every dyadic
octave with $X_0\le X\le c_3B$, a positive fraction of starts
have late heads and the same label as $z$. The constants are
uniform over the list. By
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
the visitors to each target have positive natural density.
Subtracting the counts below $X$ from those below $2X$
gives a common lower fraction $d>0$ for all $X\ge X_0$.
Choose $H$ large and then $0<c_3\le1/2$ small so that omitting
late heads above $H$ and all early heads loses at most $d/2$,
using $O(H^{-\eta}+X/B)$.

A remaining visitor reaching $z$ by the stop has its label.
If the visitor stopped first on an internal cycle, $z$ lies
on that cycle and again has the same label. If it exited
first, the path from its head $u\le H$ to the first visit
to $z$ would contain a site above $B$. Among the two fixed
lists of $u,z$ there are only finitely many such first-visit
segments whenever the visit occurs. Their maximum heights
are bounded independently of $B$. This rules out the last
case for all sufficiently large $B$.

Apply this result to the targets through $H_0(\epsilon)$
prime to three. For $R$ large enough take a dyadic $X$
with $c_3R/2<X\le c_3R$.
At least $dX/2$ starts in this octave belong to $G$ and have
late heads. Enlarge its $C_R(G)$ occupied cells to intervals
of length $1/X$. By (4),
$$
          d/2\ll \left(C_R(G)\sqrt{\log_2 X}/X\right)^\eta .
$$
This proves the lower bound uniformly through $R=B$. Bounded
$R$ or bounded $B$ require only one occupied cell after
adjusting the constant.

Finally, for any single fixed $z$ prime to three the same
octave argument gives reciprocal mass $\gg_z\ln B$ to its
group, by summing over all $X_0\le X\le c_3B$. Take $z=1$
for the ordinary group. On an unbounded orbit choose $z$
just after an odd departure, hence prime to three. Its
group always exits for $B\ge z$. On an additional cycle
choose such a $z$ on the cycle. Its group has a cycle label
other than one once $B$ contains the cycle. Applying the
lower bound at $R=B$ proves both implications.
