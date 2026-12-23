---
name: theory/g2_divergence/L14314_first_hits_of_exit_and_cycle_labels/_proof
desc: |
  Subtract each visit at its next visit. Bound the remaining
  large minima by parity counts. To control an earlier label
  on the way to a small minimum, use both the climb to the label
  and the time needed to descend from it.
tags: []
sources: []
created: 2026-12-23T00:40:47Z
updated: 2026-12-23T00:40:47Z
---

# theory/g2_divergence/L14314_first_hits_of_exit_and_cycle_labels/_proof

***

Use the notation of
[[theory/g2_divergence/L14314_first_hits_of_exit_and_cycle_labels/_index|L14314]].
Write $\log$ for the binary logarithm, $\theta=\log 3$,
$\beta=\theta-1$ and $\sigma=1/128$. We may assume $A_X$
nonempty. We first approximate the whole row by summing signed
terms. The bound for one label will instead count a disjoint
family of actual arrivals.

## 1. The signed terms

An arrival $T^h x=z$ is strict if $T^i x>2^{\sigma(h-i)}z$
for $0\le i<h$. Let $G_z(h)$ sum $z/x$ on these arrivals,
with $G_z(0)=1$ and $G_z(h)=0$ for $h<0$. Write
$\Delta G_z(h)=G_z(h)-G_z(h-1)$.

For all positive $z$ we have
$$
 \sum_{h\ge0}(1+h)|\Delta G_z(h)|\ll1,\qquad
 \kappa_z=\lim_{h\to\infty}G_z(h).                             \tag{3}
$$
Indeed in
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Section 1]]
take both departure costs equal to one. The generating factor
$2/(2-u-u)$ is $1/(1-u)$, so $\Delta G_z$ is the sum over odd
counts of the signed errors in (5) there. The bound includes
even and periodic targets. Thus $G_z$ is uniformly bounded and
both $|G_z(h)-\kappa_z|$ and the variation strictly after $h\ge0$
are $O((1+h)^{-1})$.

Let $l_z$ be the last date through which
$2^{\sigma i}T^i z\ge z$ holds without interruption from time
zero. Write $D=\{z:l_z=\infty\}$. A finite $l_z$ is less than
$128\log z$, since the inequality is automatic from that
threshold onwards. For $z\in D$, equation (6) of the same proof
gives
$$
                        \kappa_z/z=c\pi(z).                    \tag{4}
$$
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]],
$\pi$ is supported on the members of $D$ prime to three and
$\pi(z)\asymp1/z$ there. Indeed an even $z$ fails the test at
the first step.

For each positive $z$ keep its first visit to $A_X$ in
$[0,l_z]$ with positive sign if one exists. Only in that case
and if $l_z<\infty$, keep also its first visit after $l_z$
with negative sign if one exists. For these dates $t$ with
signs $\varepsilon_{z,t}$ we have
$$
 F_n=\sum_{z,t}\frac{\varepsilon_{z,t}}z G_z(n-t)
                                     \delta_{T^t z}.           \tag{5}
$$
Here $\delta_y$ is a unit mass. To see the cancellation in
L14006 (7), start with all visits. Split each at the first
tilted minimum through that visit. This gives a strict arrival
at $z$ followed by a visit at $t\le l_z$. Conversely every
such concatenation has the indicated minimum. Now subtract each
visit at the date and site of its next visit if one exists.
Each nonfirst visit is subtracted once. For a given strict
prefix the visits within the allowed interval cancel except
for the first, and its last visit can leave one subtraction
beyond the interval. This proves (5) even when the two sites
differ. For fixed $n$ the original visits used through that
date have bounded starts, so the cancellation is finite.

## 2. Small minima and large minima

For any $u\ge1$,
$$
                  T^i u+1\le (3/2)^i(u+1).
$$
For $z\le B$ this precludes exit above $X$ by $128\log z$
for large $X$, since $(1+128\beta)/100<1$. A positive term
in (5) at a cycle minimum implies that $z$ belongs to $D$.
The test has held through the hit and subsequent states are
at least that minimum. Thus every retained $z\le B$ lies in
$D$ and has only a positive term.

The first label seen from such a $z$ is exactly its own outcome
when retained. It cannot visit a contained cycle before an
exit. On staying inside it can visit only the minimum of its
own cycle among the labels. If that cycle contains one it
has no label. Exit or first repetition occurs by date $X$ by
distinctness of the preceding sites, so the first label also
occurs by then. By (3) and (4), for $n\ge2X$ the contribution
from $z\le B$ differs from $cP_X$ by $O((1+\log X)/X)$ in
$\ell^1$ norm. Its total variation after $2X$ has the same bound,
by summing $O(1/(zX))$ over $z\le B$.

For $V=2^j\le z<2V$, suppose the tilt test holds through
$m=j$ or $m=\lfloor j/2\rfloor$. Each of the first $m$ inputs
is at least $V^{1-\sigma}$. With $J$ odd departures,
$$
 2^{-\sigma m}\le T^m z/z
       \le 3^J2^{-m}\exp\big(m/(3V^{1-\sigma})\big).
$$
Here each odd departure contributes a relative factor
$1+1/(3T^iz)$. Thus $J\ge (313/500)m$ for large $j$, since
$(1-\sigma)/\theta>313/500$.

In any $2^m$ consecutive starts the first $m$ parities run
through all words once. Adding $2^i$ preserves the first $i$
bits and adds $3^k$ to the state at date $i$, where $k$ is
their odd count. This toggles the next bit, proving the assertion
by induction. Giving each odd bit weight $5/3$ bounds the number
of allowed words by
$$
        (8/3)^m(3/5)^{313m/500}\le 2^{477m/500}.
$$
For the two numerical comparisons the integer inequalities
$3^{971}<2^{1539}$ and $2^{1023}<3^{187}5^{313}$ suffice,
each by repeated squaring. In particular
$127\cdot971\cdot500-128\cdot313\cdot1539=4$.
The interval $[V,2V)$ contains whole parity periods, so the
reciprocal cost of surviving through $m$ is $O(2^{-0.046m})$.

This costs $O(V^{-0.046})$ for all $z\in D$ and all other
retained $z$ with positive term at $t\ge j$. Any remaining
positive term hits an exit label at $t<j$, so
$X<T^tz\le 2^t z<2V^2$. For $t\ge\lfloor j/2\rfloor$ the
shorter parity count costs $O(V^{-0.023})$. For smaller $t$
each of at most $B$ labels has at most $2^t$ preimages at
date $t$. Summing over those $t$ costs $O(BV^{-1/2})$ in
reciprocal weight. Hence
$$
 \sum_{\substack{z>B\\z\text{ retained}}}\frac1z
  \ll B^{-0.046}+X^{-0.0115}+BX^{-1/4}
  \ll X^{-0.00046}.                                            \tag{6}
$$
We used the whole first interval meeting $z>B$ and summed
the two exit bounds only for $V>\sqrt{X/2}$.

By (3), both signs in (5) together cost $O(1/z)$ in supremum
and in total variation, regardless of shifts. This and (6)
prove the bounds involving $F_n$ in (1). For each fixed $X$,
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
for the ordinary shortcut gives the densities and
$F_n(y)\to c r_X(y)$ on the finite set $A_X$. Taking this
limit in the uniform estimate proves the rest of (1).

## 3. An earlier exit on the strict prefix

Fix $n\ge2X$ and a $z\le B$ with $\pi(z)>0$ and retained
outcome $y$. Write $d$ for the first date at $y$ from $z$.
Strict arrivals at $z$ at time $n-d$ followed by that suffix
have reciprocal mass
$$
             G_z(n-d)/z=c\pi(z)+O(1/(zX)).
$$
These families are disjoint for different $z$ because $z$
is the earliest global tilted minimum.

A path in the family is lost only if it hits a label strictly
before $z$. Take the earliest such hit at $a$. A cycle minimum
would be at most $z$, contradicting strictness at $z$. Hence
$X<a\le2X$. The remaining time $r$ from $a$ to $z$ is fixed
by $a,z$ since this is the first visit to $z$. The inequality
$T(u)\ge u/2$ gives
$$
                         r\ge\log(a/z).                        \tag{7}
$$

Split the path to $a$ at the first tilted minimum $v$
through that hit. Let $s$ be the number of steps from $v$ to
$a$. Then $v$ determines $s,a$ by its own first hit of $A_X$.
Its prefix arrives strictly at time $n-d-r-s$, costing
$O(1/v)$ by (3). For $v>X^2$ the tilt through $a$ implies
$s\ge128\log(v/a)>\log v$ for large $X$. Counting each such
$v$ once by the full parity estimate of Section 2 costs
$O(X^{-0.092})$ in total.

Otherwise strictness at $z$ gives $s+r<256\log X$. For a
site $u$ with $k$ steps left to $a$ between $v$ and $a$,
use strictness, (7) and the growth bound of Section 2 to get
$$
 \frac uz\ge 2^{(k+r)/128}\ge 2^{k/128}(a/z)^{1/128},
 \qquad
 \frac uz\ge \tfrac12\,2^{-\beta k}(a/z).
$$
Take the geometric mean with weights proportional to
$128\beta$ and $1$. The dependence on $k$ cancels, giving
$$
 u\gg z(a/z)^{(1+\beta)/(1+128\beta)}
      \ge z X^{0.0206}.
$$
Indeed $a/z>X^{0.99}$ and
$0.99(1+\beta)/(1+128\beta)>0.0206$ by $\theta<1539/971$.

At fixed $a,s$ and count $J$ of odd departures between $v$
and $a$ put $W=2^s3^{-J}a$. The same product formula as
before gives
$$
              W\exp(-Cs/(zX^{0.0206}))\le v\le W .
$$
If occupied, the interval has $W\gg zX^{0.0206}$ and all
members are comparable to $W$. Counting integers, including
one for rounding, gives reciprocal cost
$O((1+s)/(zX^{0.0206}))$ even for $s=0$. Summing over at most
$B$ labels and $O((1+\log X)^2)$ pairs $(s,J)$ bounds the
whole loss at $z$ by
$$
 O\left(X^{-0.092}+\frac{(1+\log X)^3}{zX^{0.0106}}\right)
       =O(X^{-0.0105}/z).
$$
Since $\pi(z)\gg1/z$, subtracting this loss before summing
over the disjoint families at $y$ proves (2) for $F_n/c$.
The same bound passes to $r_X$ by the fixed-set limit.
