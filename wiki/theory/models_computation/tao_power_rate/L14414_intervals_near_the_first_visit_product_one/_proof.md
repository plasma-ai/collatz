---
name: theory/models_computation/tao_power_rate/L14414_intervals_near_the_first_visit_product_one/_proof
desc: |
  Refine one ternary class to prescribe many different inverse
  lists with nearly equal spacings. Count disjoint strict
  arrivals. A second inverse calculation with addition seven
  forces a large tail sum on other scales. Replacing a common
  target copies a finite family with one translation.
tags: []
sources: []
created: 2026-12-23T03:03:49Z
updated: 2026-12-23T03:03:49Z
---

# theory/models_computation/tao_power_rate/L14414_intervals_near_the_first_visit_product_one/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14414_intervals_near_the_first_visit_product_one/_index|L14414]].
The interval estimates use the first-visit law at one and
strict odd arrivals. Only the comparison with a component
without a cycle needs the other three inputs.

## 1. Inverse steps and the mass near one site

On $B$ the product $q$ is the first-visit product of
[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]].
Thus $\nu_B$ exists, has no atoms and is carried by the
compact null set $\overline{s(B)}$. Also $q\ge\kappa$ on $B$
for an absolute $\kappa>0$. In any component $E$ without a
cycle, the same floor holds after decreasing $\kappa$, by
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]].
Initial halvings do not change the product.

On a step from $u$ before stopping, the ratio
$\Delta(Tu)/\Delta(u)$ is $2$ for even $u$ and $2/3$ for odd
$u$. The difference $s(u)-s(Tu)$ is zero for even $u$ and
$\Delta(u)$ for odd $u$. In particular, at an odd site $z$
the inverse odd gap $g\ge1$ gives
$$
       v=\frac{2^g z-1}{3},\qquad
       \Delta(v)=3\cdot2^{-g}\Delta(z),\qquad
       s(v)=s(z)+\Delta(v) .                                  \tag{8}
$$
Here $v$ must be an integer greater than one. It is odd and
reaches $z$ in $g$ shortcuts. The same calculation holds for
even $z$ if we use the indicated $g$ shortcuts, consisting
of the odd step and $g-1$ halvings.

Put $p_a=(4^a-1)/3$ for $a\ge1$. When $a\ge2$,
$$
                       s(p_a)=\Delta(p_a)=4^{-a}.             \tag{9}
$$
Indeed the only odd departure is $p_a$ itself.
Modulo $3^k$ the values $p_a$ run once through all classes as
$a$ runs through a complete period of length $3^k$. To see
this, $v_3(4^d-1)=1+v_3(d)$ for $d>0$. The valuation is one
for $3\nmid d$ by reducing modulo nine, and cubing a number
congruent to one modulo three increases the valuation of its
difference from one by exactly one. This also shows that $p_a$
is prime to three exactly when $3\nmid a$.

Call a site a unit when it is prime to three. Let $z>2$ be a
unit in $B$. For any integer $G\ge3$, choose $G\le g\le G+5$
with $2^g z\equiv4\bmod9$, possible since $2$ has order six
modulo nine. Then $v$ in (8) is an odd unit comparable to
$2^G z$ with absolute constants. Use as a family all positive
odd starts arriving strictly at $v$, including $v$. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) with both digit counts zero]]
this family has natural density comparable to $1/v$ among all
positive integers. All its members $x$ lie in $B$. By strictness,
$$
        0\le s(x)-s(v)
          \le \frac1{3v}\sum_{d\ge1}2^{-d/128}.
$$
Indeed an omitted odd departure $d$ steps before $v$ adds at
most $2^{-d/128}/(3v)$. Using the floor on $q(z)$ and (8),
the family therefore has
$$
 \begin{aligned}
   \text{density}&\ge c_0\,2^{-G}\Delta(z),\\
   s(z)\le s(x)&\le s(z)+C_0\,2^{-G}\Delta(z)
 \end{aligned}                                                \tag{10}
$$
for absolute $c_0,C_0>0$. We will use many such families at
fixed scales before taking any limit in the scale.

## 2. Several lists at one root

Fix $N,D\ge1$. Take $h=2a$, $z=p_a$ and $b=2^{-h}$.
We prescribe a unit class for $z$ modulo $3^P$, initially
$P=N$, and refine it $D$ times. Each refinement gives a list
of inverse odd gaps starting at $z$. For any such list write
$W_0=1$ and $W_i=3^i2^{-H_i}$ with $H_i$ the sum of its first
$i$ gaps. By (8) and (9) the increment at site $i$ is $bW_i$
and its deficit is $b\sum_{l=0}^iW_l$.

Start one refinement at precision $P$ with any large positive
odd representative of the current unit class. Take $P$ inverse
gaps in $[3,8]$ keeping units by the rule modulo nine in
Section 1. Then
$$
              (3/256)^P\le W_P\le(3/8)^P .
$$
Append gaps of one until $W$ first reaches $[1,3/2)$.
This requires $1\le t\le11P+1$ gaps since
$(3/2)^{11}>256/3$. This prescription and the following
ones are for a refinement of the class. They need not work
at the representative itself. Append $N$ more gaps
$$
     g_i=\lfloor i\log_2 3\rfloor-\lfloor(i-1)\log_2 3\rfloor
                       \qquad(1\le i\le N).
$$
They are one or two. The weight after $i$ of them is
$W_{P+t}3^i2^{-\lfloor i\log_2 3\rfloor}$, hence belongs
to $[1,3)$. The deficit just before these $N$ steps is below
$7b$. In units of $b$ the root contributes one, the first
$P$ steps contribute at most $\sum_{l\ge1}(3/8)^l=3/5$,
and the $t$ steps contribute less than
$(3/2)\sum_{l\ge0}(2/3)^l=9/2$.

To impose the entire list, give its final site residue one
modulo three. Propagate toward the root by $u\mapsto(3u+1)/2^g$
using the gaps in reverse order. Each step fixes one more
trit and gives a unit. The resulting root precision is
$$
                   P'=P+t+N+1\le15P,
$$
since $N\le P$. The first $P$ inverse gaps chosen at the
representative force the original root class. Indeed the
composition back to the root multiplies differences in the
site after $P$ gaps by $3^P/2^{H_P}$, which vanishes modulo
$3^P$ on ternary integers. Thus this is a refinement.
At every lift of that class each inverse step is integral
and consumes one trit, so all the sites are units.

Use $P'$ for the next refinement. At the end there are
$P_*\le15^D N$ prescribed trits. By Section 1 the root
condition gives a progression of even $h$ of period
$2\cdot3^{P_*}$. For sufficiently large $h$ in this progression
every prescribed site is greater than two. Each is affine in the
root with positive slope, and there are only finitely many.
Hence the paths reach one for the first time after reaching
the root, with all the stated increments.

## 3. Simultaneous interval estimates

In each list use as centers the deficits of the $N$ sites
just reached by the last $N$ gaps. The first center is below
$10b$, their consecutive spacings lie in $[b,3b)$, and the
last is at least $Nb$. At every center use (10) with $G=3$.
Within a list the side gap is at least three while any
continuing gap is one or two. Between lists, at position
$P+1$ of the earlier list the gap is one and the later list
still uses a gap at least three. Here $P$ is the precision
before the earlier refinement. Thus no two reverse words
through their side gaps agree up to the end of the shorter
one. No start can occur in two families.
Its forward path visits the root only once and fixes the
successive odd gaps going back from that visit.

Each family gives density at least $c_1b$ with deficits
between its center and $C_1b$ above it, for absolute
$c_1,C_1>0$. In $I\subset[0,Nb]$ keep the open interval
left after removing $C_1b$ at the right. If it contains $k$
centers of a given list its length is at most $(10+3k)b$,
by the first center and the spacing bound. The retained
families have all their deficits in $I$. Add their densities
over all $D$ lists. Since $\nu_B$ has no atoms, the natural
limit gives $\nu_B(I)$ for any choice of endpoints. This proves
(1), for example with $c=c_1/3$ and $C=C_1+10$.

For (2) choose an integer $l\ge0$ with $2^l\lambda\ge2C$.
Take $N\ge R2^{l+K}$ and $D\ge2F/c$. Then each
$r=2^{l+i}b$, $0\le i<K$, has $rI\subset[0,Nb]$ and
$r|I|\ge2Cb$ for every tested interval. Equation (1) proves
(2), with block starts $h-l-K+1$ on the indicated progression.

For (3) take $D=N\to\infty$, $l=\lceil(\log_2 N)/2\rceil$
and $r=2^lb$, taking $h$ sufficiently late each time that
$r$ decreases to zero. For any fixed bounded interval $I$
of positive length in $[0,\infty)$, the length $Nb/r$ tends
to infinity and $Cb/r$ tends to zero. Thus
$\nu_B(rI)/r\ge cN|I|/2$ eventually. Each test $f$ is bounded
below by a positive constant on some such interval, giving
(3) without choosing the scales in terms of $f$.

## 4. Wide annuli at every small scale

Fix $0<\alpha<1/13$. Choose $\epsilon>0$ small enough and an
integer $K$ large enough that
$$
     \sum_{i=0}^K(3/16)^i>16(1+\epsilon)\alpha,\qquad
                   (5/2)\alpha<1/(1+\epsilon).
$$
The infinite sum is $16/13$. For small $r$ choose the largest
$b=4^{-a}\le r/(1+\epsilon)$ with $p_a$ a unit. At most one
consecutive exponent is skipped, so $b\ge r/(16(1+\epsilon))$.

Starting at $p_a$ take $K$ inverse odd gaps, keeping units.
A gap at most four always works. Of the two choices of the
required parity between one and four, at most one gives
$2^g z\equiv1\bmod9$ at a current unit $z$. All sites exceed
two for small $r$ since $K$ is fixed. At depth $i$ the
increment is at least $b(3/16)^i$. Hence some deficit is
at least $\alpha r$. The first such deficit is at most
$r/(1+\epsilon)$, since the root satisfies that bound and
the next increment is at most $3/2$ times the preceding
increment, itself at most the preceding deficit.

At this first crossing site $z$, $\Delta(z)\gg_\alpha r$
and $\Delta(z)\le s(z)$. Choose a fixed $G\ge3$ with
$C_0 2^{-G}\le\epsilon$. Equation (10) puts the whole family
in $[\alpha r,r]$ with density $\gg_\alpha r$. This proves (4).

## 5. Scales requiring a large remaining sum

Take $P,a,r$ as in (5). The order calculation in Section 1
shows that $4^a$ runs through the units congruent to one
modulo three, modulo $3^P$, with period $3^{P-1}$. This
includes the inverse of seven.

The interval in units of $4^{-a}$ is $[3/20,6/25]$.
A positive deficit requires a last odd departure before one.
It must be $p_{a+j}$ for some integer $j$, since its odd
step is followed by halvings to one and the total exponent
is even by reduction modulo three. By (9) its deficit already
contributes $4^{-j}$ in these units, so $j\ge2$.

Let $g_i=H_i-H_{i-1}$ and $W_i=3^i2^{-H_i}$ as in Section 2.
In particular $W_0=1$ and
$$
         4^a s(x)=4^{-j}\sum_{i=0}^m W_i .                    \tag{11}
$$
Any initial halvings before the first odd departure of $x$
leave this unchanged. For $i\le\min(m,P-1)$ define
$$
     y_0=(4^j-7)/3,\qquad y_i=(2^{g_i}y_{i-1}-7)/3
                      \quad(i\ge1).
$$
These are odd integers with
$y_i\equiv7u_i\bmod3^{P-1-i}$. Indeed the starting congruence
follows from $7\cdot4^a\equiv1\bmod3^P$ and each subsequent
division consumes one trit.

All these integers are positive. We have $y_0\ge3$. From a
multiple of three no integral next inverse is possible, and
from a site at least five positivity persists. A first value
one would, on following the odd part of $3y+7$ forward, go
through $y_0$ and back to one since $3y_0+7=4^j$. The given
gaps are exact because all the preceding $y_i$ are odd.
This is impossible since one follows $1,5,11,5,\ldots$.

Multiplying the recurrence by $3W_i$ and summing gives
$$
            7\sum_{l=0}^i W_l=4^j-3W_i y_i<4^j .
$$
Combine this at $i=\min(m,P-1)$ with (11) and
$3/20-1/7=1/140$ to get (5). In particular $m\ge P$.

If the path up to $u_l$ is a strict arrival for some $l<P$,
then for every $i>l$,
$$
 \frac{W_i}{W_l}
   =\frac{q(u_i)u_l}{q(u_l)u_i}
   \le 2^{-(H_i-H_l)/128}\le2^{-(i-l)/128}.
$$
The left side of (5) is at most
$W_l 2^{-(P-l)/128}/(1-2^{-1/128})$. For bounded $l$ this
vanishes uniformly since $W_l\le(3/2)^l$. More generally,
if $W_l\le3$ then $l\ge P-O(1)$ is necessary. This last
condition on the weight holds throughout the lists in Section 2.

## 6. Exact copies of finite families

Fix an escaping component $E$. Take any finite collection
of paths ending at an odd unit $z$ in $E$, and bound the
number of odd departures on each by $L$. By Section 1 we can
choose arbitrarily large even $h$ with $z'=(2^h-1)/3$ equal
to $z$ modulo $3^{L+1}$. Copy every inverse shortcut. Doubling
preserves the congruence and $(2u-1)/3$ loses one trit,
so all sites are integral with the original residue modulo
three. Each copied site tends to infinity with $h$ on these
lifts. For large $h$ the copied paths reach one only after
$z'$. Distinct original sites have distinct copies. A copied
site determines its unique forward path to the nonperiodic
$z'$ and hence the original inverse word from $z$.

The ratios of successive $\Delta$ values depend only on
the branches. At the root, $\Delta(z')=s(z')=2^{-h}$ and
$\Delta(z)=s(z)-s(Sz)$. This gives (6) at the root and then
at every copied site by the step formulas in Section 1.

To see that $\nu_E$ exists, take successive odd sites $z_i$
of one forward path in $E$ after its first odd departure.
They are units. Their visitor sets $V_i$ increase to $E$.
For $x\in V_i$ write $D_i(x)$ for the product up to first
arrival at $z_i$. Then $s(x)=1-q(z_i)D_i(x)$. At each fixed
$i$ the empirical measures over $V_i$ with divisor $X$ have
a weak limit by
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158, correction measure]].
The state at the first minimum of $2^{d/128}T^dx$ over $d\ge0$
has a limiting probability law $\pi$ in total variation by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]].
If $x\in E\setminus V_i$, this state also lies in
$E\setminus V_i$. Thus the omitted upper density is at most
$\pi(E\setminus V_i)$, which tends to zero as $i$ increases.
The fixed-target limits determine a unique weak limit on the
compact deficit range.

## 7. Mass on the scales of the copies

For each sufficiently large integer $X$, include all starts in $E$
through $2X$, and for every odd $x\in E$ with $X<x\le2X$
include $u=Tx$. Take a common downstream odd unit $z$
so late that $s(Sz)<1/X$. This is possible by coalescence
and convergence of the infinite product to a positive value.
Copy the resulting family by Section 6, choosing $h$ large
enough that the scales $r$ in (6) decrease to zero with $X$.
For any point in $\overline{s(E)}$, its distance to the
finite set of original deficits through $2X$ tends to zero.
The common shift in (6) tends to zero too, giving the claimed
approximation.

For the indicated odd $x$, the sites $u$ are distinct units,
possibly even. By (6) and the product floor,
$$
             u'\asymp X/r,\qquad
             s(u')/r=s(x)+O(1/X).
$$
Here the step from $x$ costs just $\Delta(x)\le1/(3X)$.
Apply (10) with $G=3$ at each $u'$. The family has density
$\gg r/X$ and all its rescaled deficits are within $C_2/X$
of $s(x)$ for an absolute $C_2$.

These families have bounded multiplicity. Indeed the side
site $v=(2^g u'-1)/3$ with $3\le g\le8$ is greater than
$2^{g/128}u'$, since $v/u'\ge7/3$. The intermediate values
are doublings of $u'$ read backwards. Thus strict arrival at
$v$ implies strict arrival at $u'$, by multiplying the height
inequalities. If a start occurs for two targets reached $d$
steps apart, the earlier target exceeds $2^{d/128}$ times
the later one. Since all targets are distinct and comparable
to $X/r$ by absolute constants, the span of their visit
times for one start is bounded absolutely.

Let $\omega_f$ be the modulus of continuity of $f$. For a
fixed copy take the natural limit over starts in $B$. Adding
the family estimates with the multiplicity bound gives
$$
 \frac1r\int f(s/r)\,d\nu_B(s)
 \ \ge\ \frac{c_2}{X}
    \sum_{\substack{X<x\le2X\\ x\in E,\ x\ {\rm odd}}}
         \bigl(f(s(x))-\omega_f(C_2/X)\bigr)_+
$$
with absolute $c_2>0$. Only now let $X$ increase. The sum of
$f(s(x))$ on the whole shell in $E$, divided by $X$, tends
to $\int f\,d\nu_E$ by subtracting two initial segments.
The even terms give half that limit since $s(2x)=s(x)$ and
$2x\in E$ exactly when $x\in E$. The modulus error tends to
zero, proving (7).
