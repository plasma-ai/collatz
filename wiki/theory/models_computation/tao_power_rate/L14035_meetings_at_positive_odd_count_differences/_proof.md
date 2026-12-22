---
name: theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof
desc: |
  Stop inverse paths at a slope crossing and count odd
  sources in each maximal ternary class. Sum reciprocal
  squares by the first tilted minimum and prior odd count.
  At a finite stop group the last short paths by label.
tags: []
sources: []
created: 2026-12-17T06:12:26Z
updated: 2026-12-17T06:12:26Z
---

# theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_index|meeting and class bounds]].
The comparison uses inverse words stopped at a first slope
crossing. The power sums use one variable tilt and the
descent estimate of L13886. We give an elementary alternative
at a weaker exponent.

## Statement

Use binary logs, $\theta=\log 3$, the shortcut $T(2v)=v$,
$T(2v+1)=3v+2$ on positive integers and its odd return $S$.
Write $J_t(x)$ for the number of odd departures before date $t$ and
$G_t(x)=3^{J_t(x)}2^{-t}$. For $a\ge1$, $t\ge0$ and $d\ge1$ put
$$
 x_n=a+2^t3^d n,\qquad
 e_{t,d}(a)=\operatorname{dens}_{n\ge1}
 \{\exists\,0<v<x_n,\ l\ge0:\ T^l v=T^t x_n\},\qquad
 E_d(a)=\sup_{t\ge0}e_{t,d}(a).
$$
All inputs and dates are integers. Each natural density exists.
The limit in sample size precedes the supremum in $t$.

Group starts into components by intersection of their forward orbits,
allowing different dates. In each component $C$ without a cycle put
$$
 F(b)=b\prod_{\substack{i\ge0\\T^i b\ {\rm odd}}}
                 \left(1+\frac1{3T^i b}\right).
$$
Choose $a=a_C$ minimizing $F$, breaking ties by the smaller integer.
It is odd. No equality with the least integer of $C$ is assumed.
If $T^s b=T^t a$ put $D(b)=J_s(b)-J_t(a)$. For $d\in\mathbb Z$ set
$$
 W_a(d)=\sum_{\substack{b\in C\ {\rm odd}\\D(b)=d}}F(b)^{-2},
 \qquad K(D)=14+13D.
$$
Then for every $d\ge1$,
$$
 \frac{20}{9K(F(a)+6)}W_a(d)
 \ \le\ \frac{E_d(a)}{F(a)^2}\ \le\ W_a(d).                 \tag{1}
$$
Every other positive $a$, including every start in a component with
a cycle, has $E_d(a)=1$ for all sufficiently large $d$.

Put $\alpha=0.90679804$. Use L13886 (D) with zero corrections,
including the finite-place rational Subspace Theorem and the two
integer vector checks. For every $p>\alpha/2=0.45339902$,
$$
 \sum_{C\ {\rm escaping}}\sum_{d\ge1}
 \left(\frac{E_d(a_C)}{F(a_C)^2}\right)^p
 \le \sum_{C\ {\rm escaping}}\sum_{d\in\mathbb Z}W_{a_C}(d)^p
 \ll_p 1.                                                     \tag{2}
$$
Here escaping means that the component contains no cycle.
There is a separate estimate for arbitrary $a$. Call $t$ admissible
if $y=T^t a$ is nonperiodic and every $T^s b=y$ satisfies
$$
 G_s(b)\le G_t(a),\qquad G_s(b)=G_t(a)\ \Longrightarrow\ b\ge a.
$$
For $E_d^\circ(a)$ take the supremum over admissible dates only,
using zero for an empty supremum. For every $p>\alpha/2$ and $\epsilon>0$,
$$
             \sum_{d\ge1} E_d^\circ(a)^p
                        \ll_{p,\epsilon}a^{\alpha+\epsilon}.     \tag{3}
$$
At $a_C$ every date is admissible. No endpoint estimate at
$p=\alpha/2$ is asserted.

Throughout, $H_2$ denotes the entropy of a binary probability
in bits. An odd unit means a positive odd integer prime to three.

## Corrected sizes and odd counts

There is an absolute $K_0$ such that on any segment with no
repeated state, in particular one ending at a nonperiodic site,
$$
                 b\le T^s b/G_s(b)\le K_0 b .
$$
Indeed the ratio to $b$ is the product above through the first $s$
departures. On a simple path count sites at most $2^m$ with at least
$m$ steps remaining. The binary entropy bound gives at most
$2^{mH_2(3/5)}$ such sites with more than $3m/5$ odd departures
in those $m$ steps. Each parity word occurs once modulo $2^m$, since adding
$2^j$ preserves the first $j$ parities and changes the next state by
an odd integer. The other sites have distinct images after $m$ steps
at most $3^{3m/5}$. In fact, from $x\le2^h B$ with $h,B$ positive
integers, a step gives at most $2^{h-1}B$ on even input and
$3\cdot2^{h-1}B$ on odd input. Add at most $m$ final sites. Both
exponents in base two are below one, so the reciprocal sum over
dyadic shells is bounded. This proves the product bound, also on
an entire escaping orbit by passage to the limit.

Thus $b\le F(b)\le K_0 b$ on escape. The minimum exists and
$F(2b)=2F(b)$ rules out an even minimizer. Canceling the common
future at a meeting gives
$$
 \frac{F(b)}{F(a)}=\frac{G_t(a)}{G_s(b)}
                 =2^{s-t}3^{-D(b)}.                            \tag{4}
$$
The differences $s-t$ and $D(b)$ are unique. Extend both meetings
to the later reference date. Unequal dates from $b$ would make that
target periodic. This argument applies to all nonperiodic reference
targets even on a path eventually entering a cycle. At the selected
minimum (4) gives admissibility and, for $D(b)=d>0$,
$s-t\ge\lceil\theta d\rceil$. The reference path itself has only
nonpositive labels.

For any other start in an escaping component, a meeting with the
minimizer gives a larger multiplier from the minimizer, or a tie
from a smaller integer. On a path reaching a cycle use the first
entry and the same site one lap later. A lap has multiplier strictly
below one by the positive additive correction. In either case
choose the comparison $T^s b=T^t a$ at these fixed dates. For
$d\ge\max(1,J_s(b)-J_t(a))$ the start
$$
             b+2^s3^{J_t(a)+d-J_s(b)}n
$$
reaches $T^t x_n$ at date $s$ and is smaller than $x_n$ for large $n$.
This proves the assertion about the other starts.

## Natural density with no visitor deadline

Fix $a,t,d$ and abbreviate $y=T^t a$, $g=G_t(a)$,
$Q=J_t(a)+d$. Then $T^t x_n=y+3^Q n$. In reverse order use the
letters $E(z)=2z$ and $O(z)=(2z-1)/3$. For a word $u$ of length
$s$ with $q$ letters $O$, write its forward identity as
$$
        z=G_u b+C_u,\qquad G_u=3^q 2^{-s},\quad R_u=C_u/G_u.
$$
It is legal on one class of targets modulo $3^q$. Each $O$ tests
one more ternary digit since the numerator coefficient is a power
of two. Every legal inverse at a positive integer remains positive.
Thus at fixed word the test for a smaller start is eventually a
ternary residue test in $n$, possibly empty. On legal targets it
passes eventually exactly if $G_u>g$ or $G_u=g$ and $C_u>y-ga$.

At an admissible $t$ we may restrict the projected sources as follows.
No smaller witness with $q\le Q$ exists for large $n$. Such a word
would be legal at $y$, so the preceding comparison fails by
admissibility. Only finitely many words need consideration here since
$T^l v\le4^Q2^{-l}v$ for them and $T^t x_n\ge g x_n$.
For a witness with $q>Q$ cut its reverse word just after the $Q$th $O$.
The cut word $u$ is legal at $y$ with an odd source $b$, its
**projection**. The actual cut site is $b+2^s n$. We may require
$b$ to belong to any fixed set $B$ of odd integers. Write
$e_{t,d}(a;B)$ for the density with this restriction.

For either test its density equals the supremum for finite lists
of words. Keep only witnesses of duration $l<t+m$, $m\ge1$.
For any success lost by this truncation choose a shortest witness $v$.
Every positive-time site through its arrival is at least $x_n$,
since restarting lower gives a shorter witness. In the restricted
test this keeps the same cut whenever more than $Q$ odd steps
remain. The other case was excluded for large $n$. Thus $v\ge x_n/2$
and $T^{t+m}v\ge x_n$.

Among integers through $X$ the upper limiting fraction satisfying
$T^h w\ge w/2$ for fixed $h$ is at most
$$
             \sqrt2\left(\frac{1+\sqrt3}{2\sqrt2}\right)^h .
$$
Indeed words of slope below $1/2$ contribute only finitely many
starts. Average the square root of twice the slope over parity words.
Apply this bound at $h=t+m$ to $v$ and discard also the $x_n$
satisfying this inequality. Each $v$ can then serve at most $m$
remaining $x_n$. At its earliest assigned arrival $l$ it has
$T^{l+m}v=T^{t+m}x_n<x_n/2\le v$, precluding any assignment
at or after $l+m$. Each duration determines $x_n$ uniquely.
Thus among $x_n\le X$ the upper limiting fraction lost is at most
$$
        2^t3^d(m+1)\sqrt2
           \left(\frac{1+\sqrt3}{2\sqrt2}\right)^{t+m}.
$$
This tends to zero as $m\to\infty$ for fixed $t,d$.
This proves the density assertion.

The densities increase weakly with $t$, in the restricted case
between consecutive admissible dates. Continue the meeting one
step and replace $n$ by $2n$ in the old tests. This preserves
finite ternary densities and the projected source, since the
additional step increases the cut count by exactly its parity.

## The reverse inequality

At an admissible $t$ let $\mathcal B_{t,d}$ be the odd $b$ reaching
$y$ at some $s$ with $J_s(b)=Q$. There is one cut word per such
$b$ by nonperiodicity. For $\lambda_b=g/G_s(b)>1$ put
$$
        U_{t,d}(B)=\sum_{b\in B\cap\mathcal B_{t,d}}\lambda_b^{-2}.
$$
Equality of slopes would require equal odd counts. We prove
$$
 \frac{20U_{t,d}(B)}{9K(y/g+6)}
       \le e_{t,d}(a;B)\le U_{t,d}(B).                         \tag{5}
$$

Give independent reverse letters $O,E$ probabilities $3/4,1/4$.
Stop at the first slope strictly above $\lambda\ge1$. This occurs
almost surely by positive log drift. The final slope is at most
$3\lambda/2$. A word with $j$ odd letters has probability
$3^{-j}G_u^2$, so the sum of $3^{-j}$ over stopped words is at
most $\lambda^{-2}$. At least $5/(18\lambda^2)$ remains if we
retain only stopped words with $R_u\le6$. Indeed if $\tau$ is
the stop and $G_i,C_i$ the successive slopes and intercepts,
then the conditional next mean slope is $5G_i/4$. Hence
$$
 \mathbb E\sum_{i<\tau\wedge N}G_i
           =4(\mathbb E G_{\tau\wedge N}-1)\le6\lambda .
$$
The intercept increases by $G_i/2$ at an $O$ and by zero at
an $E$. Its conditional mean increment is $3G_i/8$. Passing
to the limit by monotone convergence gives
$\mathbb E C_\tau\le9\lambda/4$ and $\mathbb E R_\tau\le9/4$.
Thus $R_\tau\le6$ on a set of probability at least $5/8$.
Since $G_\tau\le3\lambda/2$, this gives the stated mass.

After a cut from $b$, the variable site $b+2^s n$ has uniform
ternary digits at every finite precision. For each fixed word,
success at arbitrarily large $n$ requires crossing $\lambda_b$
in the continuation, and a stopped continuation
already gives a smaller witness for large $n$ in its class.
By admissibility no prefix through the cut exceeds $g$. Within
each finite list truncate every eventually successful word at the
first strict crossing of $g$. The truncated word retains the cut
and its projection. Its legality class contains that of the full
word, and it gives a smaller witness for all sufficiently large
$n$ in its class. Count each distinct stopped word once. Applying
the preceding bound and the finite-list approximation proves the
upper half of (5).
Each stopped word has just one cut at its $Q$th odd letter.
For the lower half the retained mass counted with multiplicity
is at least $5U_{t,d}(B)/18$. Each retained full word $uv$ with
cut $u$ and continuation $v$ satisfies
$$
         R_{uv}=R_v+R_u/G_v\le6+y/g=:D_0
$$
since $C_u\le y$ and $G_uG_v>g$.

Consider any finite retained list. Keep the maximal ternary classes
of $n$ by inclusion, once each. They are disjoint. For one such
class take a representative word of length $l$ with $q$ odd letters
and slope $G\in(g,3g/2]$. Its class fixes $q-Q$ trits of $n$.
Any word giving a subclass, including an equal class, therefore has
at least $q$ odd letters. Cut this word at the $q$th odd letter.
This prefix has length $l+j$ and slope $G2^{-j}$. Here $j=0$
for another crossing with $q$ odd letters since the slope interval
has ratio below two. A proper prefix has $j\ge1$ since its slope
is at most $g$.

Put $\gamma=G/g\in(1,3/2]$. The prefix intercept is at most
the full intercept, hence at most $3gD_0/2$. Fix a common positive
target in the representative class. All these prefixes are legal
there, since they require just its first $q-Q$ free trits. Their
sources are odd, as the last inverse letter was $O$. For $j=0$
the prefix is the full word, its intercept divided by its slope
is at most $D_0$, and its source lies in an interval of length
$D_0$. For $j\ge1$ the analogous length is at most
$(3D_0/(2\gamma))2^j$. A fixed length and source determine the word.
Count at most one plus half the interval length in either case.

For $j=0$ there is no continuation. Otherwise increasing $n$
by $3^{q-Q}$ increases the inverse site by $2^{l+j}$, so its
remaining ternary digits are uniform within the class. The
remaining relative mass for this prefix is at most
$(G2^{-j}/g)^2=\gamma^2 4^{-j}$ by the stopping bound.
The sum of word densities inside the maximal class divided by
the density of that class is therefore at most
$$
 \begin{aligned}
 1+\frac{D_0}2+\sum_{j\ge1}
 \left(1+\frac{3D_0}{4\gamma}2^j\right)\gamma^2 4^{-j}
 &=1+\frac{D_0}2+\frac{\gamma^2}3+\frac{3D_0\gamma}4\\
 &\le\frac{14+13D_0}8=\frac{K(D_0)}8 .
 \end{aligned}
$$
This bounds the mean multiplicity within the class. Summing over
the disjoint maximal classes and exhausting by finite lists gives
the lower bound in (5), since $(5/18)\cdot8=20/9$.

In an escaping component with the chosen $a$, the sets of projected
sources increase to the full odd label class, by extending meetings.
Now $y/g\le F(a)$ and $\lambda_b=F(b)/F(a)$. Taking suprema gives
(1), also with any restriction $b\in B$ on both sides. In particular
$E_d(a)\asymp_a\sum_{b\ {\rm odd},\,D(b)=d} b^{-2}$.
The explicit constant in (1) uses $F(b)^{-2}$.

## A bound for strict arrivals

For $0<\sigma\le1/128$ take the first minimum of
$2^{\sigma i} T^i b$ on the entire orbit or through a specified
finite date. It exists since the tilted values tend to infinity.
Write $h$ for its time, $z=T^h b$ and $j=J_h(b)$. For each
$z,j$ the sources giving these values satisfy
$$
 \sum_b b^{-2}\ll_\sigma z^{-2}2^{-\lambda j},
 \qquad \lambda=\frac{\sigma\theta}{1-\sigma}.               \tag{6}
$$
Count each source once. Even arbitrary choices of the final date
are allowed.

For $h>0$ each suffix from $i<h$ has slope
$w_i=G_{h-i}(T^i b)<2^{-\sigma(h-i)}$ by the strict comparison
with $z$. With $w=w_0$,
$$
             z=w b+\tfrac13\sum_{i<h:\,T^i b\ {\rm odd}}w_i
                         =w b+O_\sigma(1).
$$
The path through $z$ is simple, since any repeat would give an
earlier occurrence of $z$. Thus $b\ge z/(K_0w)$ by the simple
path product bound. For fixed $h,j$ the interval for $b$ contains
$O_\sigma(1/w)$ integers. They contribute $O_\sigma(w/z^2)$.
Sum $w=2^{\theta j-h}$ over $h>\theta j/(1-\sigma)$ and add
$b=z$ for $h=0$. This proves (6).

## Summing over components

It suffices to prove (2) and (3) for $\alpha/2<p\le1/2$.
The densities are bounded by one and every $W_a(d)$ is bounded
by the absolute sum of reciprocal squares. Choose
$$
 \alpha<q<\min(2p,\alpha+\epsilon).
$$
For (2) take $\epsilon=1$. The only counting input is that for
$0<u<1$ and $\delta>0$ some $A\ge1$ gives
$$
 \#\{z\le Y:\ T^i z\ge z^u\ (0\le i\le\lceil A\log z\rceil)\}
            \ll_{u,\delta} Y^{1-(1-\alpha)u+\delta}
$$
by [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886 (D)]] with zero corrections. Take $u$ close to one, then $\delta$ small enough
to make this exponent below $q$. Choose $\sigma$ small enough
that $\sigma(A+1)<1-u$. Each first tilted minimum $z\ge2$
with at least $\lceil A\log z\rceil$ steps remaining satisfies
the counting condition since $T^i z\ge2^{-\sigma i}z$ through
those steps. There are $O_{p,\epsilon}(Y^q)$ such sites through $Y$.

In fact let $\mathcal D$ range over the classes of **all** positive
odds for the relation $b\sim b'$ when $S^j b=S^j b'$ for some
common $j\ge0$. For $p>\alpha/2$,
$$
                \sum_{\mathcal D}
                \left(\sum_{b\in\mathcal D}b^{-2}\right)^p
                        \ll_p1.                                \tag{7}
$$
Use the global first minimum. It is odd since a halving decreases
the tilted value. Thus $S^j b=z$ and the pair $(z,j)$ determines
one class. Subadditivity of the $p$th power and (6) bound the sum
by a constant times
$$
                  \sum_z z^{-2p}\sum_{j\ge0}2^{-p\lambda j}.
$$
The outer sum is over global tilted minima. It converges by the
site count and $q<2p$. The bound for larger $p$ follows since
each class has bounded total weight. In an escaping component
each nonempty label on odd sources gives one class. Indeed
extend two meetings to a common odd site on the reference path.
The sources have the same label exactly when they reach that
site in the same number of odd returns. Conversely a meeting at
equal odd dates persists to a common odd site on the reference path.
Since $F(b)\ge b$, (7) proves (2) via (1).
Classes on cycles are permitted in (7) even though the signed
integer label is ambiguous there.

## Stopping at the last admissible date

Admissible dates form an initial interval. A larger slope or a
smaller source at equal slope persists by continuation, and
periodicity persists too. Assume the interval nonempty. If it is
infinite we are at the chosen minimum of an escaping component.
Use the full component and put $F_*=F$. Otherwise let $t_*$ be
its last date, $y_*=T^{t_*}a$ and use all $b$ reaching $y_*$.
Their durations $s_b$ are unique. Put
$$
              F_*(b)=y_*/G_{s_b}(b),\qquad
              D(b)=J_{s_b}(b)-J_{t_*}(a).
$$
Take the tilted minimum through $s_b$ in the finite case and
over the whole orbit in the infinite case. In the finite case a
cut reaching $T^t a$ at $s$ reaches $y_*$ at $s_b=s+t_*-t$.
Thus $G_t(a)/G_s(b)=F_*(b)/F_*(a)$ and the label stays $d$.
For $z=T^h b$ one has $s_z=s_b-h$, even if $z$ is even.

In both cases $b\le F_*(b)\le K_0 b$ and $F_*(b)\ge F_*(a)$
by admissibility. Every resulting minimum $z$ belongs to the
same domain, so $z\ge a/K_0$. Continuing the meetings in (5)
to the last date if finite gives
$$
 E_d^\circ(a)\le F_*(a)^2
     \sum_{\substack{b\ {\rm odd}\\D(b)=d}}F_*(b)^{-2}.
$$
For a minimum after $j$ odd departures one has $D(b)=D(z)+j$.
With $B(r)=\sum_{z:\,D(z)=r} z^{-2}$ over the distinct minima,
(6) bounds the density by
$$
        E_d^\circ(a)\ll_\sigma a^2
                \sum_{j\ge0}2^{-\lambda j}B(d-j).
$$
Taking powers and summing costs $O_{p,\sigma}(a^{2p}\sum_r B(r)^p)$.

For minima with enough remaining steps for the site count,
subadditivity and dyadic summation over $z\ge a/K_0$ give
$O_{p,\epsilon}(a^{q-2p})$ for their contribution to
$\sum_r B(r)^p$. For the others the last date is finite.
When $Y\le z<2Y$, fewer than $\lceil A\log z\rceil$ steps
remain to $y_*$. Hence $D(z)$ differs from $-J_{t_*}(a)$ by
an integer between zero and $\lceil A\log(2Y)\rceil$. These
$O_{p,\epsilon}(\log(2Y))$ labels share $O(1/Y)$ total mass.
By concavity their contribution in this shell is
$$
              O_{p,\epsilon}((\log(2Y))^{1-p}Y^{-p}).
$$
Sum over dyadic $Y\ge1$ with $2Y\ge a/K_0$ and multiply by
$a^{2p}$. The bound is $O_{p,\epsilon}(a^p(\log(2a))^{1-p})$,
which is $O_{p,\epsilon}(a^q)$ since $p\le1/2<q$. This proves
(3) using just the descent statement of L13886.

**Elementary range.** Equations (2), (3) and (7) also hold with
$\alpha$ replaced by $H_2(1/\theta)$ without L13886, for
$p>H_2(1/\theta)/2$. In the
site count take $2^m\le z<2^{m+1}$ with at least $m$ steps left.
Through $m$ the sites are at least $2^{(1-\sigma)m}$ by the tilt.
The product correction through $m$ therefore has log $o(1)$,
even if there are repeats. Thus $\theta J_m(z)\ge(1-\sigma)m-o(1)$.
For any $q>H_2(1/\theta)$ choose $1/2<r<1/\theta$ with
$H_2(r)<q$, then $\sigma$ with $\theta r<1-\sigma$.
The parity count gives at most $2^{mH_2(r)}$ possible sites
for large $m$. Those with fewer than $m$ steps left have only
$O(1+m)$ possible labels as above.

## Which sources supply the meetings?

There are two distinct sampling questions. Keep the selected $a$
in one escaping component $C$ and set
$$
 B_*=\{b\in C:\ b\ {\rm odd},\ D(b)\ge8\log b\}.
$$
Under L13848 (1), including its finite-place Subspace Theorem
input, uniformly from the first odd return onward,
$$
  0\le1-\frac{e_{t,d}(a;B_*)}{e_{t,d}(a)}
                \ll_a 2^{-d/168}\qquad(d\to\infty).            \tag{8}
$$
The difference of densities is at most the density using the
complement, even with overlapping events. By (5) its upper bound
is $F(a)^2\sum_{b>2^{d/8}}b^{-2}\ll_a 2^{-d/8}$.

For the denominator take $u=Sa$, an odd unit modulo three.
Set $j=d+1$, $h=\lceil23j/14\rceil$. The inequality
$23^{23}>3^{14}14^{14}9^9$ gives
$(23/14)H_2(14/23)>\theta$, as required in L13848.
For every sufficiently large $d$ there is a positive
odd $b$ reaching $u$ in $j$ odd returns and $h$ shortcut steps.
It has $D(b)=d$ and $F(b)=2^h3^{-j}F(u)$. It reaches every
later target, so (5) gives $e_{t,d}(a)\gg_a 2^{-2(23/14-\theta)d}$.
Now $3^{12}>2^{19}$ gives $2(23/14-\theta)<5/42$ and
$1/8-5/42=1/168$.

Yet $B_*$ has relative natural density zero among odd
members of $C$ under L13778 and L13822 (3). Write $P$ for the
global first tilted minimum at $\sigma=1/128$. By L13778 each
component has positive density. Indeed it contains $P(Sa)$,
an odd unit in the support of the limiting law $\pi$. Its
relative density among odds is the same by removing even inputs
using $T(2b)=b$. Thus for uniform odd $b$ in $C$ in $(X/5,X)$,
$z=P(b)$ is tight by L13778, first on the full sample then
by restriction to a positive fraction. In particular $D(z)$
is tight, without a pointwise estimate on the label.

With $L=\log X$ and $h$ the time of this minimum, L13822 (3)
at binary precision one, ternary precision zero and error
parameter $L^{2/3}$ gives $h=2J_h(b)+O(L^{2/3})$ outside a
vanishing fraction. The identity
$\log z=\log b+\theta J_h(b)-h+O(1)$ and
$D(b)=J_h(b)+D(z)$ give
$$
                D(b)/\log b\ \longrightarrow\ 1/(2-\theta)<8
                \quad\hbox{in probability}.
$$
Summing over a fixed number of successive factor-five intervals
then dropping the remaining initial fraction proves the natural
density claim. The rare projected sources in (8) are ordinary
integers $b$ at the fixed reference targets. The density in (8)
samples $n$ in the progression. It imposes no sampling law on
the smaller witness $v$.

## A collision test and the remaining question

For this same $C,a$ put, at fixed $0<\sigma\le1/128$,
$$
 A_\sigma(r)=
 \sum_{\substack{z\in C,\ (z,6)=1,\ D(z)=r\\
            2^{\sigma i}T^i z\ge z\ (i\ge0)}} z^{-2}.
$$
For every signed $d$ one has
$$
 K_0^{-2}A_\sigma(d)\le W_a(d)
       \ll_\sigma\sum_{j\ge0}2^{-\lambda j}A_\sigma(d-j).       \tag{9}
$$
For the upper bound apply (6) first to odd $b$ prime to three.
Their global minima are odd units, and $D(z)=d-j$. For the
remaining odd $b$, the next odd site $v=Sb$ is a unit with
$D(v)=d-1$. All its parents $(2^g v-1)/3$ together cost
$O(v^{-2})$ in reciprocal squares by geometric summation.
This adds at most a constant times the same convolution shifted
one place. The lower bound uses the source $b=z$.

Consequently for every $p>0$, without the descent estimate,
$$
 \sum_{d\ge1}E_d(a)^p<\infty
       \quad\Longleftrightarrow\quad
 \sum_{r\ge1}A_\sigma(r)^p<\infty.                             \tag{10}
$$
For $p\le1$ apply subadditivity to the positive labels in (9).
The nonpositive labels contribute $O_\sigma(2^{-\lambda d})$
before taking powers since $\sum_r A_\sigma(r)$ is bounded.
For $p>1$ both sums converge by ordinary summability.
At $\sigma=1/128$ take independent draws $Z,Z'$ from $\pi$
in L13778. Then $A_\sigma(r)$ is comparable to
$$
       \Pr(Z=Z'\in C,\ D(Z)=r)
             =\sum_{z\in C:\,D(z)=r}\pi(z)^2 .
$$
The square is taken at each site. Squaring a label's total mass
would count pairs at different sites.

At $p=0.454$ we have $2.2p<1$, so (2) implies
$\liminf_{d\to\infty}d^{2.2}E_d(a)=0$. Indeed an eventual
positive lower bound for $d^{2.2}E_d(a)$ would make the sum
in (2) diverge for this component. The same contradiction
would follow from $E_d(a)\gg_a M^{-2.2}$ on a positive fraction
of the labels $M\le d\le 2M$ for arbitrarily large $M$. Even a
single such block costs $\gg_a M^{1-2.2p}$.

Small individual sources cannot supply such a block at a
positive fraction of the labels. For any $q>\alpha$ take a
sufficiently small tilt in the site count above. For $b\le Y$
with first tilted minimum $z$ at time $h$ after $j$ odds,
$$
 z\le b\,2^{-\sigma h}\le Y\,2^{-\sigma j},
 \qquad D(b)=D(z)+j.
$$
For each $j$ the site count gives $O_q((Y2^{-\sigma j})^q)$
possible pairs of component and label across escaping components.
Their sum over $j$ is $O_q(Y^q)$. In particular $q=0.907$
and $Y=C M^{1.1}$ with fixed $C>0$ allow only $O_C(M^{0.9977})$
labels. The required lower bound would have to control aggregate
weight from other sources. No such lower bound follows here.

## Comparison

* L3907 gives the common-future ratio for escaping starts. Its
  limit uses $T^i b+1$ in the numerator, which gives the same
  $F(b)$ since $T^i b\to\infty$. L13889 gives a sharper explicit
  bound on the product for distinct odd departures greater than one.
* L3903, L6080 and L8255 concern ternary guards and first crossings.
  The last gives two-sided bounds counting formal words. In (5)
  one conditions on $Q$ trits and bounds the union with overlaps.
  L11810 treats a numerical first passage with a fixed initial
  height. L13878 studies smaller starts on prescribed rises.
  L13914 and L13915 require smaller visitors prime to three.
* L13824 groups reciprocal norms by ordinary components. [[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_index|L13833]]
  uses the same equal-return classes as (7) for an offset event.
  In L13835 the escape coefficient sums $F(b)^{-2}$ over all
  escaping odds, with its $F$ denoting the product alone.
  Here (7) takes the power separately on each equal-return class.
* [[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_proof|L13905, proof (5) and (6)]]
  gives the tilted site count and fixed-duration interval in
  its estimates for first entries and competing parents. L14003
  sums powers of differences of harmonic first-visit rows.
  The grouping in (6) fixes the odd count to a tilted minimum
  and sums reciprocal squares over all shortcut durations.
