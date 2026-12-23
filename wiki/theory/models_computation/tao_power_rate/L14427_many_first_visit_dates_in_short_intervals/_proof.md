---
name: theory/models_computation/tao_power_rate/L14427_many_first_visit_dates_in_short_intervals/_proof
desc: |
  Place different first arrivals in one short interval.
  Bound the sum on a list of prescribed durations, and use
  merging affine words to bound the contribution at each
  actual visit from below.
tags: []
sources: []
created: 2026-12-23T03:05:37Z
updated: 2026-12-23T03:16:16Z
---

# theory/models_computation/tao_power_rate/L14427_many_first_visit_dates_in_short_intervals/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14427_many_first_visit_dates_in_short_intervals/_index|L14427]].
We apply two estimates of L13805. First we fix the duration
and odd count from an intermediate site $z$ to five. Then
we vary the duration and count to $z$. Distinct choices of
$z$ allow many different totals in the same short interval.
Sections 4 to 6 treat the sum over a list of durations and
its sharpness. Sections 7 to 9 give a lower bound at the
true duration and select a common list at both targets.

## 1. The final steps to five

Use the
[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/counts|single length estimate (1) of L13805]]
with absolute offset bound $A$. Choose a fixed large positive
integer $g\equiv3\bmod 6$ with $(1+3A)2^{-g}<1/4$. Then
$5\cdot2^g\equiv4\bmod9$ since $2^3\equiv-1\bmod9$. Thus
$$
                 a=(5\cdot2^g-1)/3
$$
is odd, congruent to one modulo three and greater than eight.
From $a$ it takes $g$ steps to five with one odd departure.

Put
$$
 H=2k+\lceil\sqrt k/200\rceil,\qquad W=2^{H+g}/3^{k+1}.
$$
We only need $k$ above a sufficiently large absolute constant
and $k\le\kappa d$ throughout this construction.
For large $k$ the excess $H-2k$ lies between
$\sqrt k/1000$ and $\sqrt k/50$. With terminal $a$ and one
prescribed trit, the estimate gives a set $Z$ of
$\gg 2^H3^{-k-1}/\sqrt k\gg W/\sqrt k$ distinct positive
odd integers $z\equiv1\bmod3$ such that
$$
 T^H z=a,\qquad J_H(z)=k,\qquad
 0<D_z=a-3^k2^{-H}z\le A .
$$
Consequently
$$
       \frac{19}{4}<\frac zW
          =5-2^{-g}(1+3D_z)<5 .                              \tag{1}
$$
Neither five nor one can occur on the way to $a$, since both
have forward orbits bounded by eight. The sites strictly
between $a$ and five are even multiples of five. Thus each
$z$ first visits five after $H+g$ steps with $k+1$ odd
departures. The next four steps follow $5,8,4,2,1$ and add
one odd departure.

## 2. The initial steps to each intermediate site

Let $c_*>0$ be the constant of the
[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|interval theorem of L13805]]
at $\epsilon=1/8$. Fix $0<\delta<1/4$, $0<\kappa<\delta/4$
and $0<\lambda<1$ with $\nu\lambda<c_*/4$. For every integer
$b\in[\delta d,(1+\lambda)\delta d]$ put
$$
 \begin{aligned}
 j&=b-k-1,\qquad h=h_b-H-g,\qquad R=X/W,\\
 M_b&=2^h3^{-j}=\frac{2^{h_b}3^{-b}}{W},\qquad
             2^{-1/2}\le M_b/R\le2^{1/2}.
 \end{aligned}                                                \tag{2}
$$
The last bounds follow from rounding $h_b$. Uniformly in
the stated range, $j\ge\delta d/2$ for large $d$ and
$$
 |h-2j|\le\nu\lambda\delta d+\lceil\sqrt k/200\rceil+g+3
                    \le c_*j .
$$
Also $\log_2 W=\nu k+\lceil\sqrt k/200\rceil+g-\theta$,
so $\log_2 M_b\ge\nu\delta d/2$ for large $d$. In particular
$h$ is positive.

For each $z\in Z$, apply the interval theorem at target $z$
with $j,h$ as in (2). Its threshold for $j$ is independent
of $z$. Taking zero shift and no multiplication of the start,
we get an interval
$$
 I_{b,z}\subset ((z-1/2)M_b,zM_b),\qquad V=|I_{b,z}|\ge M_b^{7/8}
$$
in which at most $V M_b^{-c_*}$ integers fail to have
$t_z(x)=h$ and $J_h(x)=j$.

Set $\eta=\min(c_*,7/8)$ and fix $\sigma>0$ with
$\sigma\log_2 6<\eta\nu\delta/4$. By the Chinese remainder
theorem the two prescribed classes combine to one class
modulo $q=6^\ell\le M_b^{\eta/2}$. An interval of length $V$
contains at least $V/q-1$ integers of this class.
Even charging every failure to this one class leaves at least
$$
      V/q-1-V M_b^{-c_*}\ \ge\ V/(2q)\ \ge\ M_b^{7/16}/2
$$
successes for large $d$, since $q M_b^{-c_*}=o(1)$ and
$V/q\ge M_b^{7/16}$. This is exponential in $d$. The count
works in the same interval for every class.

By (1), $z>8$ for large $d$. A prior visit to five or one
would prevent reaching $z$. Appending the steps of Section 1
gives first arrival at five at $h+H+g=h_b$ with $j+k+1=b$
odd departures. The first visit to one follows four steps
later with one more odd departure.

## 3. One interval for many totals

Give the pair $(b,z)$ index $i=\lfloor zM_b/R\rfloor$.
Equations (1) and (2) give
$$
        \frac{19}{4\sqrt2}X < zM_b < 5\sqrt2 X .
$$
There are $O(W)$ possible indices. All intervals of index $i$
lie in
$$
                       I_i=((i-1)R,(i+2)R),
$$
since $M_b/2<R$. Take $k_0$ large enough that $W\ge10$
for $k\ge k_0$. Every point of $I_i$ is within $2R\le X/5$
of $zM_b$. Since $19/(4\sqrt2)-1/5>3$ and $5\sqrt2+1/5<8$,
we have $I_i\subset(3X,8X)$. For fixed $i,b$ the possible
$z$ lie in an interval of length $R/M_b\le\sqrt2$, so there
are at most two.

There are $\gg dW/\sqrt k$ pairs. Indices carrying fewer than
$c_1 d/\sqrt k$ distinct counts $b$ contribute at most
$O(c_1 dW/\sqrt k)$ pairs. Choose $c_1>0$ small enough to
leave at least half the pairs. Each index contributes $O(d)$,
so $\gg W/\sqrt k$ indices remain. Retain a most frequent
class of these indices modulo three. Their open intervals
$I_i$ are disjoint, each of length $3X/W$. As $W\ge2^{\nu k}$,
this gives the required number and length of intervals.
Use the counts at each retained index for its list, taking
one $z$ per count. None of these choices uses the prescribed
classes. Taking $c$ small enough gives all three lower bounds.

## 4. A sum over integer durations

Use the pointwise density $f$ and inverse steps of the
[[theory/models_computation/tao_power_rate/L14427_many_first_visit_dates_in_short_intervals/_index|statement]].
The equality $Lf=f$ of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
normalizes the transition probabilities. Starting at an odd
integer $z$, after $i$ inverse steps the state is $u_i=q_i/3^i$
for an odd positive integer $q_i$. The successive gaps $g_i$
and their partial sums $J_i'$ satisfy
$$
 2^{g_i}q_{i-1}=q_i+3^{i-1},\qquad
 D_{z,i}=2^{-J_i'}q_i
      =z-\sum_{r=1}^i3^{r-1}2^{-J_r'}\pmod{3^i}.               \tag{3}
$$
Thus the labels reduce consistently to lower depths. In
particular $D_{y,d}$ is a unit when $3\mid y$.

For each positive odd $q$ start at $q/3^d$ and take $d$
forward odd returns, with the valuation at two read on
rationals of odd denominator. Write $z(q)$ for the resulting
odd integer and $J(q)$ for the total duration. Indeed in (3)
the inverse of a given step is unique, since the gap is the
valuation at two of the right side. Always keep the displayed
denominator even if the fraction reduces.

Abbreviate $D=D_{y,d}$. Use a single sample of $D$ in the sum
over the schedule. The normalized value on its $b$th cell is
$$
 \begin{aligned}
 &F^{x,y}_{d+b}(3^b v2^{-h_b})\\
 &\quad=\frac1{f(x)}\,\mathbb E_D
       \sum_{\substack{q>0\ {\rm odd},\ S^b z(q)=x\\
        q\equiv 2^{J(q)+G_b(z(q))-h_b}vD\pmod{3^d}}}
                   f(q/3^d).
 \end{aligned}                                                 \tag{4}
$$
In fact divisibility of the numerator label by $3^b$
requires an integer site $z$ after the first $b$ inverse
gaps from $x$. Its prefix has probability
$3^{-b} f(z)/f(x)$. The following $d$ inverse steps have
probability $3^{-d} f(q/3^d)/f(z)$ for each endpoint with
$z(q)=z$. These factors telescope against the normalization.
The label of the whole word is $3^b 2^{-G_b(z)}D_{z,d}$
modulo $3^{b+d}$, proving (4).

Discard $q>3^{3d}$ in (4). Since $f(t)\ll(1+t)^{-2}$,
the total discarded cost is $O_{x,K}(d3^{-d})$. For a
remaining term write $z=z(q)$ and use (3) for the last
$d$ inverse steps from $z$, so $q_d=q$, $J_d'=J(q)$.
Successive forward divisions give $q_i\le3^{3d}$, whence
$J_i'=O(d^2)$ by (3). Also
$$
              2^{G_b(z)}\le z4^b/x
$$
by $3u+1\le4u$ on the integer path. Thus $G_b(z)=O_K(d)$.
Reducing the congruence in (4) gives
$$
        q_i\equiv 2^{J_i'+G_b(z)-h_b} vD\pmod{3^i}.            \tag{5}
$$
All trial exponents in (5) belong to one interval of
length $O_K(d^2)$, wherever the prescribed durations lie.

## 5. Bounding all contributing durations at once

We show that, outside an event in $D$ of probability
$O_K(\exp(-c_2\sqrt d))$, all retained terms have
$J_d'=O(d)$. Constants here are uniform in $y$.

At every real state $u>0$ the first two admissible gaps
have opposite parity and each has probability bounded
below by an absolute $\eta_0>0$. Their output states are
$O(1+u)$, so this follows from $f(u)\asymp(1+u)^{-2}$.
In (3), after any fixed prefix, prescribing the next $l$
trits has conditional probability at most $(1-\eta_0)^l$.
The first trit fixes the parity of the next gap. Condition
on the full gap and repeat for the remaining trits.

Call date $i$ small if $u_i<1$. Starting at any small
$i\ge\sqrt d$, test for a later small $j\le d$ such that
$$
          j-i\le\epsilon i,\qquad T'=J_j'-J_i'\ge i ,
$$
where $0<\epsilon<1/100$ will be chosen below. For the
first such $j$, let $r$ be the preceding small date.
Then $J_r'-J_i'<i$. The telescoping product gives
$$
 2^{J_j'-J_r'}=\frac{3u_j+1}{u_r}
            \prod_{r<s<j}(3+1/u_s)
                  \le 4^{j-r}3^r ,
$$
since $u_r\ge3^{-r}$. Consequently $T'\le3i$.

Fix $i$, a trial exponent in (5) and the intervening gap
list. The condition $0<u_j<1$ puts $u_i$ in an interval
of length $3^{j-i}2^{-T'}\le 3^{\epsilon i}2^{-i}$.
For $u_i<1$ equation (5) specifies it as the least
nonnegative residue divided by $3^i$. After exposing the
first $i-l$ denominator gaps with $l=\lfloor i/2\rfloor$,
the possible remaining trits give distinct points on a
translated grid of mesh $3^{-l}$, since $2$ and $v$ are
units. At most one point fits. Thus the probability is
at most $(1-\eta_0)^l$. We did not condition on any future
gap total of the denominator.

The number of lists is at most
$\sum_{s\le\epsilon i}\binom{3i}s$ by specifying partial sums.
Choose $\epsilon$ with
$\epsilon\ln(3e/\epsilon)<-\ln(1-\eta_0)/4$.
Using $\binom{3i}s\le(3ei/s)^s$ for $s>0$ and summing over
the polynomial number of dates and exponents gives the
claimed exceptional probability for any such pair.

Off this event we have
$$
 J_d'\ln2=\ln(q/z)+\sum_{i=1}^d\ln(1+1/(3u_i))=O(d).
$$
Indeed nonsmall dates contribute $O(d)$ in total, as do
dates below $\sqrt d$ by $u_i\ge3^{-i}$. Split each dyadic
range $[R,2R)$ starting at $\sqrt d$ into $O_\epsilon(1)$
parts of length at most $\epsilon R$. If $i,j$ are the
first and last small dates in one part, $J_j'-J_i'<i$.
The sum from $i+1$ through $j$ is at most
$(J_j'-J_i')\ln2+\ln(u_i/u_j)\le i\ln2+j\ln3$. Date $i$
itself costs $O(R)$. Sum over the parts and geometric ranges.

Now group (4) by the integer $t=J(q)+G_b(z)-h_b$. There
are $O_K(d)$ possibilities off the exceptional event and
$O_K(d^2)$ on it. At fixed $t$, the $q$ belong to one class
modulo $3^d$, so $\sum_q f(q/3^d)=O(1)$ without repetitions.
For fixed $q,t$ there are at most $M$ choices of $b$, since
$z(q)$ and $J(q)$ are fixed. Taking expectations proves
the bound $O_{x,K}(Md)$, with the case $M=0$ immediate
from (4). Five never returns to five. After first reaching
one, $G_b(z)-2b$ is constant, proving the two stated
multiplicity bounds.

## 6. Sharpness from repeated visits to one

Use $p(t)=3^d\Pr(D_{3,d}=t)$ on the residue ring with
uniform probability. Write $I(r)=\int p(t)p(2^rt)\,dt$.
We first prove, for $0\le l\le d$,
$$
                 \sum_{r=0}^l I(r)\ll l+\sqrt d.              \tag{6}
$$
On positive odd $q$ put $\pi_d(q)=2\cdot3^{-d}f(q/3^d)$.
By L13786 (2) and (3) above, a forward return sends this
law to $\pi_{d-1}$. Conditional on $z(q)=3$, of probability
$2f(3)$, the label $2^{-J(q)}q$ has density $p$.

Under $\pi_d$ one has $\|J(q)-2d\|_4\ll\sqrt d$. To see
this, a single gap from any level $m\ge1$ has
$\Pr(g\ge a)\ll2^{-a}$ uniformly. For $2^a\le2\cdot3^m$
sum the envelope on $q\equiv-3^{m-1}\bmod 2^a$ to get
$O(2^{-a}+3^{-m})$. Otherwise sum $O(3^m/(j2^a)^2)$
over $q=j2^a-3^{m-1}$, $j\ge1$. Thus each gap has bounded
eighth moment. For $s=\lfloor d/2\rfloor$ the first $3s+1$
parity bits have law bounded by a constant times fair bits
starting with one. Indeed $2^{3s+1}\ll 3^d$, the same
progression estimate applies and the parity word determines
one residue modulo $2^{3s+1}$ by successive toggling.
For fair bits the first $s$ gaps are independent with
masses $2^{-g}$ and have total of mean $2s$ and centered
fourth moment $O(s^2)$ by expansion. Failure to finish
them by $3s$ has exponentially small probability by the
geometric exponential moment. The eighth norm bound $O(s)$
for the actual total and Cauchy-Schwarz absorb that event.
The remaining $d-s$ gaps start with law $\pi_{d-s}$.
Minkowski and iteration down to level one give the claim.

In (6) use independent grid numerators $q,q'$ conditioned
on both ending at three. A term requires
$$
             q'\equiv2^{J(q')-J(q)+r}q\pmod{3^d}.
$$
The weight is at most a constant times
$3^d\pi_d(q)\pi_d(q')$. For a fixed exponent its two
marginals are bounded by constant multiples of the grid law
since a full residue class has mass $O(3^{-d})$. Each pair
contributes for at most one $r$, since $q$ is a unit under
the conditioning and $2$ has order $2\cdot3^{d-1}>d$
modulo $3^d$ by successive cubing from $4=1+3$.
Group by the larger absolute departure from $2d$ of the
two durations, first through $\sqrt d$, then from $R/2$
to $R=2^j\sqrt d$ for $j\ge1$. Each group has $O(l+R)$
exponents and costs $O(2^{-4j})$ per exponent by the
fourth moment, with $j=0$ for the first group. Summing
proves (6).

Take $L=\lfloor d/4\rfloor$. The $L+1$ functions
$p(2^jt)$, $0\le j\le L$, each have integral one and are
supported on the units of mass $2/3$. Squaring their sum,
using Cauchy-Schwarz and dividing by $L+1$ gives
$$
 I(0)+2\sum_{r=1}^L(1-r/(L+1))I(r)\ge3(L+1)/2 .
$$
By (6), removing $r\le\gamma d$ for a sufficiently small
fixed $\gamma>0$ leaves $\sum_{\gamma d<r\le L} I(r)\gg d$.
For $b=\lfloor d/2\rfloor+r$ the orbit $3,5,1,1,\ldots$
under $S$ gives $G_b(3)=2b+1$. Take $h_b=2b+1-r$.
The prefix through $z=3$ in (4) alone contributes
$f(3)I(r)/f(1)$, by conditioning the two remaining labels
on this prefix. Hence the sum is $\gg d$, and Section 5
gives the matching upper bound since $2b-h_b=r-1$.
These prefixes use repeated visits to one.

## 7. A lower bound at the true duration

For a real initial site $v>0$ take the same inverse steps.
For a word of $n$ gaps write
$$
 A_w=\sum_{r=1}^n3^{r-1}2^{-J_r'},\qquad
 W_w=3^n2^{-J_n'},\qquad u=(v-A_w)/W_w.
$$
The word is admissible exactly when $u>0$, and has probability
$3^{-n} f(u)/f(v)$ by telescoping. Read $A_w$ modulo $3^n$
and set
$$
 P_{v,n}(t)=3^n f(v)\Pr_v(A_w\equiv t\bmod3^n),\qquad
 E_n(v)=\mathbb E_v P_{v,n}(A_w).
$$
Thus $E_n(v)$ is $3^n f(v)$ times the probability of a
collision of two independent labels. It is nondecreasing
in $n$ by Cauchy-Schwarz on the three children of each cell.
For a prefix of $i$ steps ending at $u_i$, restrict the
second word to this same prefix. The trits thereafter are
translated and scaled by the prefix, whose multiplier is
$3^i$ times a unit. The prefix probability cancels the
normalization, giving
$$
                  E_n(v)\ge\mathbb E_v E_{n-i}(u_i).           \tag{7}
$$
This holds also for a bounded stopping time $i\le n$, by
partitioning the first word according to the stopped prefix.

We show that for some $\epsilon_0>0$,
$$
 E_d(y)\gg\sqrt d\qquad(1\le y\le\exp(\epsilon_0d)).           \tag{8}
$$
Only a lower bound for the mean is needed. We first find
many words of different durations contributing to a common
cell when the root is sampled from $f$. We then transfer
that bound to every bounded root and use (7) to reach the
full range.

**An average over roots.** Take $v$ with density $f$ and
then $n$ inverse steps. Equivalently take $u$ with density
$f$, choose $n$ independent gaps of masses $2^{-g}$ in
forward order and form $v=A_w+W_wu$ using the reversed list.
Indeed $dv=W_w\,du$ on a fixed word. In forward order the
letters act by $X\mapsto(3^e X+e)/2$, $e=0,1$. Each gap
is a one followed by zeros. The first bit is one and the
following bits are fair until completion. The letters act
on real numbers without any parity condition.

Choose $K_0$ large enough that $\Pr(u>K_0)$ is less than
a quarter of the $f$ mass of $[1,2]$. For each integer
$1\le r\le L=\lfloor c_3\sqrt n\rfloor$ let $a_r$ be the
unique odd integer with $0<u'=2^r u+a_r\le2$.
From $u'$ take the first $r$ letters of the shortcut path
of the signed integer $a_r$. If their odd count is $s$,
this puts the new site at $Y=3^s u+T^r a_r$. For $u\le K_0$
we have $|T^r a_r|/3^s\le K_0+3$, since each odd letter
adds at most $1/2$ before division by its cumulative power
of three and these powers are distinct.

Align this site with $X=u$. Let $j$ be the number of ones
used on the first path minus the number on the second, so
initially $j=-s$. The difference
$I=3^{(-j)_+}X-3^{j_+}Y$ is initially integral. At each
step take the actual first letter and use the same second
letter for even $I$, the opposite for odd $I$. Substitution
keeps $I$ integral and gives precisely the transition of
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]].
For fair first letters the probability of failing to hit
$(j,I)=(0,0)$ by time $t$ is at most a constant times
$$
       (1+|j|+\sqrt{|I|/(1+3^{|j|})})/\sqrt{1+t}
$$
in terms of the initial state. Conditioning the first bit
to be one costs at most a factor two. At $t=\lfloor n/4\rfloor$
these bits are available before the end of the word. For
each $u\le K_0$ the failure probability is $O_{K_0}((1+r)/\sqrt n)$.

On success copy all remaining letters. The second word
starts with one, has $n$ ones and $r$ more steps than the
first, and ends at $v$. Its offset is
$A_w-3^n2^{-J_n'-r}a_r$, in the same cell modulo $3^n$.
It contributes $f(u')\gg1$ to $P_{v,n}(A_w)$.
Distinct successful $r$ give distinct words.

Retain the event $v\in[1,2]$, $u\le K_0$, $J_n'\le4n$,
with at least $L/2$ successful choices. For sufficiently
small fixed $c_3>0$ this has probability bounded below
by a positive constant. Indeed $v$ has law $f$, the duration
tail is exponentially small and the expected number of
failures on $u\le K_0$ is $O_{K_0}(L(1+L)/\sqrt n)$.
Use Markov's inequality. On this event
$P_{v,n}(A_w)\gg\sqrt n$.

**A lower approximation.** Let $\Psi_n(v)$ be $f(v)$ times
the conditional probability of the retained event given $v$.
There is a continuous $0\le F_n\le \Psi_n$ supported on $[1,2]$
with $\int F_n\gg1$, $\|F_n\|_\infty\ll1$ and
$\operatorname{Var} F_n\le2^{C_1 n}$ for an absolute $C_1$.
Indeed replace $f(u)$ in each word's contribution
$3^{-n}f(u)$ by a positive constant lower bound on $(0,K_0]$.
The integral retains a constant fraction. For fixed word
the success tests depend on $u$ only through the integers
$a_r$, since these determine the starting states $(j,I)$.
They cut $(0,K_0]$ into $O_{K_0}(1+\sum_{r\le L}2^r)$
pieces. The map to $v$ is affine, and there are at most
$2^{4n}$ words by coding partial sums. Replace each interval
indicator by a continuous function with linear ramps inside
its endpoints retaining half its integral and of variation
at most two. This proves the assertion. We have obtained
$$
                 f(v) E_n(v)\gg\sqrt n\, F_n(v).              \tag{9}
$$

## 8. Transfer to a prescribed root

Write $\mathcal L F(t)=\frac13\sum_{g\ge1}F((2^g t-1)/3)$,
with zero extension. We need
$$
       \|\mathcal L^m F_n-f\textstyle\int F_n\|_\infty=o(1)
       \qquad(m=C_2 n)                                        \tag{10}
$$
for a sufficiently large fixed integer $C_2$. The fixed
function limit alone would be insufficient. We give the
uniformity argument using the
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|proof of L13786, Sections 2 to 4]].

Normalize $F_n$ to have integral one. For a continuous
probability density $F$ on $[1,2]$ bounded by a fixed
constant we claim
$$
 \|\mathcal L^j F-\mathcal L^{j+1}F\|_\infty\ll j^{-2}
 \quad\text{if }\operatorname{Var}F\le 2^{\beta j}
$$
for some absolute $\beta>0$. Here are the two places
where variation enters. Set $l=\lfloor j/4\rfloor$.

* In Section 2 take the first norm bound (6) there with
  power eight for the difference at $l,l+1$. For either
  inner length $s$ retain totals $|b-2s|\le\epsilon s$.
  The smoothing proof through frequency $2^{(\nu+2\epsilon)s}$
  uses only unit mass and the bounded half moments, taking
  the power in its squared integral (4) large and then
  $\epsilon>0$ small. Above that frequency the transform
  of the initial density at $3^s2^{-b}\xi$ is bounded by
  $O(2^{\beta j}/(3^s2^{-b}|\xi|))$. The denominator is
  at least $2^{\epsilon s}$. Thus for $\beta<\epsilon/10$
  the first partial period still costs exponentially little
  after squaring, since the other factor has squared integral
  at most one per period $2^{b-1}$. The later periods sum by
  inverse squares. The discarded totals use the geometric
  tail. This gives $O(j^{-8})$ in first norm uniformly.
* In Section 4 truncate those inner totals at $j$.
  The first norm bound still holds up to an exponentially
  small error. The variation of the truncated difference
  is $O(2^j3^{-l}2^{\beta j})$ by the partial sum count.
  At a fixed outer total the mesh comparison multiplies this
  by $3^{-(j-l)}$, giving $O((2/3)^j2^{\beta j})$.
  Choose also $\beta<\log_2(3/2)$. The terms with inner
  total above $j$ use only the supremum bound and support
  of $F$ in the discarded-word count there. Section 3 gives
  $O(j^3)$ possible totals at each argument. These bounds
  give the claimed summable difference.

Choose $C_2$ so the normalized variation bound holds for
all $j\ge C_2 n$. With $F$ held fixed throughout this sum,
the limit is $f$ by L13786 (1). Summing proves (10).

For $0<v\le4$ we now have $\mathcal L^mF_n(v)\gg f(v)$
since $f$ is bounded above and bounded away from zero there.
From (7), (9) and the inverse transition law,
$$
 E_{m+n}(v)\ge\mathbb E_v E_n(u_m)
         \gg\sqrt n\,\mathcal L^m F_n(v)/f(v)\gg\sqrt n .
$$
Take $n=\lfloor d/(2(C_2+1))\rfloor$. From $y>4$ stop at
the first inverse site $u\le4$, allowing $\lfloor d/3\rfloor$
steps. Compare with independent gaps of masses $3/4^g$.
Until the stop the trajectory is positive, and the logarithm
to base two is bounded above by the walk with increments
$g-\theta$ of negative mean $4/3-\theta$. For sufficiently
small $\epsilon_0$ the tilted probability of stopping by
the deadline is at least half uniformly in
$4<y\le\exp(\epsilon_0 d)$, by Chebyshev's inequality at
the deadline. At the stop after $i$ gaps, $7/3<u\le4$.
The ratio of the actual to the tilted word probability is
$$
    \frac{f(u)}{f(y)}(2^{J_i'}/3^i)^2
          \ge\frac{u^2 f(u)}{y^2 f(y)}\gg1
$$
since $u\le2^{J_i'}y/3^i$. Sum over the disjoint stopping
prefixes. With at least $m+n$ steps left, (7) and
monotonicity prove (8), also for $y\le4$ by the compact
bound.

For odd integer $y$, (3) translates and reflects the offset
label without changing collisions. If $S^b y=x$, the prefix
through $z=y$ in (4) gives
$$
              F^{x,y}_{d+b}(3^b2^{-G_b(y)})
                          \ge E_d(y)/f(x).                     \tag{11}
$$
Indeed the remaining labels must coincide and are independent
samples at $y$. This proves the required uniform diagonal
estimate without a fixed-root asymptotic.

## 9. Choosing one list for five and one

Fix $\delta$ in Section 2 small enough that
$8X\le\exp(\epsilon_0 d)$ for large $d$. For each selected
interval and pair of classes take one start per count in
its list. There are $N\gg d/\sqrt k$ starts. Both lists
of first arrivals have odd counts at most $d$ and durations
at most $4d$ by $\delta<1/4$, $\lambda<1$. Write $b_j,h_j$
for these counts and durations at the target in question.
At five the values $2b_j-h_j$ differ by at most $1/2$
from $\nu(b_j-\delta d)$. At one they shift by $-2$.
Their multiplicities are at most three since $\nu>1/3$.

For either target form the matrix in the statement.
By (11) every diagonal entry is at least $c_0\sqrt d$ for
an absolute $c_0>0$. Section 5 with $K=4$ bounds every row
sum by $O(d)$. Sample $r=\lfloor c_4 N/\sqrt d\rfloor$
indices uniformly without replacement. The expected sum of
off-diagonal entries of both restricted matrices is
$O(r^2d/N)$ by the inclusion probability of a pair.
Take a sample attaining this bound. Delete indices whose
combined incident off-diagonal sum exceeds $c_0\sqrt d/8$,
counting rows and columns at both targets. For fixed $c_4$
small enough this deletes at most half the sample. We can
decrease $\kappa$ to ensure $c_4 N/\sqrt d\ge2$, as the
lower constant for $N$ in Section 3 is uniform in
$\kappa<\delta/4$. This leaves $\gg\sqrt{d/k}$ indices.

The off-diagonal part and its transpose have operator norm
at most $c_0\sqrt d/8$ on every $\ell^p$, by the row and
column bounds. The designated cells for one target are
disjoint since their valuations are the distinct $b_j$.
Each has mass at least $3^{-2d}$ and averaging the histogram
at depth $2d$ over that cell gives the corresponding matrix
entry, by consistency in (3). Apply Jensen's inequality
on each cell to a linear combination. The vector of averages
is the transpose matrix applied to its coefficients, so the
diagonal lower bound and the triangle inequality give the
claimed norm estimate.
