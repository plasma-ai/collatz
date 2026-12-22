---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/eighteen
title: "An entropy comparison on the eighteen units modulo 27"
desc: |
  A single bound controls exclusions across opening counts. The
  limiting and timed exponents are 42608 and 42802 respectively.
tags: []
sources: []
created: 2026-12-20T20:10:44Z
updated: 2026-12-20T20:10:44Z
---

# An entropy comparison on the eighteen units modulo 27

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

## Starting estimates

Use binary logs. Keep the [failure convention and integer lift](six.md)
and the same six receiver precisions $q=2230,2260,2280,2300,2340,2400$.
A mark is the inverse shortcut $x\mapsto (2x-1)/3$ on legal units,
and an unmarked step doubles. At $(n,C)$ a success needs exactly
$C$ steps with $n-q$ marks to one of the tests at $q$. Write $X(n,C)$
for a lower bound on minus the log of the failure fraction on each
unit digit. The successful word must work on every positive lift.

Take the union of two receiver tests at each precision.
Both use [threshold 4.352](early.md) and the same calendar,
including the wider first two arrival windows. Keep the same
score operator and three penalties. Here is the exact scope of
the two counting inputs.

* For density assume the [prefix shape and central mass](inputs.md)
  for every $t\ge1024$ lifting any accepted residue.
* For the timed count assume the [pack with discrepancy at most
  26119](deadline.md) on the same set for $N\ge2^{399922}t$.
  The deduction from the pack to the two deadlines is local.

The [preparation estimates](native.md) and [calendar argument](early.md)
explain how the working proof obtains the estimates from the cited
external laws. Start with the [address, support and expansion
inputs](receivers.md). Apply the [quantile transfer](quantiles.md)
separately, with the score moment hypotheses there changed as
follows. In these formulas $\rho_0=.88521066643466$.

* At 600 trits use the [same preparation](receivers.md) ending
  at time 1028 with 450 through 519 marks. Keep $A_0,m_0,\sigma,\eta$
  and both binary cuts. Use threshold $(8.2/8.475)(4.352+v_q)$.
* At [456 trits](coarse.md) end the preparation at time 800 with
  335 through 405 marks. Put $m_0=\rho_0(8.077-10^{-12})$,
  $A_0=.751\rho_0\sum_{i=335}^{405}p(800,i)$,
  $\sigma=.143852$, $\eta=3\cdot10^{-9}$. Use threshold
  $4.352+v_q$ without rescaling. Use the same $v_q$ at $q\ge2276$.
  For $q=2230,2260$ use one binary cut,
  $v_q=(1-\beta)D_{80}(q,2400,3881)+\beta D_{80}(2276,2400,3881)$
  with $\beta=.19\cdot.190096599398$.
  Indeed $(1-P_q)\mathcal D=(1-\beta)(1-P_q)+\beta(1-P_{2276})$
  on the underlying forecast since the two earlier projections
  are fixed. Use the same [tilted growth rule](tilted.md) with
  the address lift of 415 trits and minimum precision 570.
  The width for the last window is at least 192, and below 1152
  only the untilted variance is used.

The tables give 115,374 and 89,897 entries. Use the best available
deficit at each cell. There is no addition of success probabilities.
Each witness only needs the forecast for its own actual receiver.
Keep the previous padding by up to 12 marks per 31 shortcuts.

## Entropy comparison on 18 classes

Use the [one-sweep comparison](six.md)
with $2500\le n\le4500$, $M=3^{n-1}$, $T=\lceil317(n-1)/200\rceil+15$
and $C_0=C-31\lceil(T+5)/31\rceil$. After five doublings write the input as $I=i+3Z$.
Use the [six-state convention](six.md) for the spare
$s=C-5-T-C_0$ doublings. Spend them after the comparison
and before the continuation. Use a
uniform subset of the failures on one digit. Write $\delta=\log M-H(Z)$.
The opening has length $b$, leaving $d=T-b$ active bits.
For independent uniform $W\in[0,2^T)$ put
$$
 O=2^T Z-W\bmod M,\qquad J=W\bmod 2^d,\qquad
 P_b=H(2^bZ+U_{2^b}\bmod M)-H(Z)
$$
where the noise in $P_b$ is independently uniform on $[0,2^b)$.

Conditional on $O=o$, let $P$ be the true law of $J$. For each
row $(\lambda,g,a,\sigma)$ take $t=2^{-\lambda}$. Use the reference
experiment on a uniform 3-adic unit, reading bits from low to high,
with state update $x\mapsto(3^u x+u)/2$ for mask bit $u$. The XOR
of the new bit and the mask bit is fair given the initial unit and
all preceding pairs. Discount the mass by $t$ per mark. At word $j$
and final unit $A$ the resulting density relative to uniform units
dominates
$$
 m(j)c_j(A)/C_*,\qquad m(j)=2^{-d(a+1-g)}P(j)^g.
$$
Here $c_j$ is constant on the 18 unit classes modulo 27. We use
both inequalities
$$
 C_*/\operatorname{mean}_x c_j(x)\le 2^\sigma,\qquad
 6\max_x c_j(x)\le\sum_x c_j(x).                                      \tag{1}
$$

Use the [same flow construction](six.md) at three trits.
Order the units as $a+3b+9c$ in lexicographic order of
$a\in\{1,2\}$ and $b,c\in\{0,1,2\}$. The mark masses
$\kappa_h$ may now depend on $x\bmod9$. For each vertex $c_i$
and branch $h$ check, at every unit $x$ modulo 27,
$$
  \sum_j v_{h,j}c_j(x/2)\le c_i(x)/2-\kappa_{1-h}(x)
       +3t\,\mathbf1_{x\equiv4,7\bmod9}\kappa_h((x-1)/3).
$$
As before the masses are nonnegative and the skip term
$c_i(x)/2-\kappa_{1-h}(x)$ must be nonnegative. The last term
is zero outside the indicated classes. The factor three accounts
for the three lifts mapped to the same class. These conditions,
with the check of the scale ratio, suffice regardless of how
the [proposals](evidence/util/moves.cpp) were found.
The [six-coordinate families](evidence/assets/vertices.txt) lift by repeating
each coordinate three times. In each case the feasible branch masses
at each vertex contain
$2^{-a-1+g}(s^g,(1-s)^g)$ at every conditional probability $s$.
This follows by comparing the support function with the dual power
norm at every breakpoint, then using convexity between breakpoints.
Iteration with the true conditional probabilities gives $m(j)$.
[The exact test](evidence/util/moves.py) checks the second inequality in (1) on every
integer vertex in the same move files. It persists under convex
combinations since it is a family of linear inequalities.

## Opening multiplicities

For an assigned opening with $r$ marks prescribe its final class $x$
modulo 27. Its validity and class are decided by $I\bmod 3^{r+3}$,
so its list may be fixed on each $Z\bmod 3^{r+2}$. For fixed $j,Z,r,x$
each such word maps the free high trits bijectively to a cylinder
of unit measure $3^r/(2M)$ at $A$. At fixed $(j,A)$ the multiplicity
for $F_r$ assigned words per class is at most $3^{r+2}F_r$.
There are $3^{r+2}$ initial slices and each word on one slice
determines the input. Thus before any exclusions the lower bound
contains the factor
$$
 \frac{3^r}{2M\,3^{r+2} F_r}\sum_x F_r c_j(x)
      =\frac{\operatorname{mean}_x c_j(x)}{M}.
$$
If some words must be removed on particular high input extensions,
apply the same bound with their contributions omitted, integrating
over those input extensions first. The reference density $c_j$ is
common to all opening counts at this $j$.

For a prefix of length $l$ with cumulative count $k_l$, let
$h_l=3^{k_l}2^{-l}$ and $S_l=\sum_{\nu\le l,\ \nu\text{ marked}}h_\nu/3$.
The positive integer reached is $(I-S_l)/h_l$.

### Long openings at small deficits

Use any row of the following table, all counts $1\le r\le R$,
and one assigned word per class.

| $b$ | $R$ | deficit cap $D$ |
|---:|---:|---:|
| 88 | 24 | 40 |
| 110 | 33 | 56 |
| 125 | 39 | 67 |
| 155 | 51 | 89 |

[openings.cpp](evidence/util/openings.cpp) does the [previous induction](six.md)
at modulus $2187$ with terminal target modulo 27. It requires
$l\ge11+1.585k_l$ at each opening mark. Remove inputs where any
assigned word has a legal continuation with $h_{b+l}>2^{-22}$
for some $0\le l\le d$.

The [first-crossing proof](six.md) changes by
a factor of three. On a fixed initial slice, conditional on the chosen
class, the remaining trits are uniform under uniform input. For a mask
of $m$ active marks and a prescribed final digit the active starting
point is specified modulo $3^{m+1}$. Summing over the consistent
classes modulo 27 and the two terminal digits therefore costs at most
$18\cdot3^{-m}$. The trits exist since at the first violation
$3^{r+m}\le3\cdot 2^{T-23}<M$. The prefix-free sum for each $r$
still has $\sum 3^m/4^l\le1$. At a violation
$3^{-m}<(3^m/4^l)9^r2^{-2(b-22)}$. Summing over $r$ gives
$$
 E_b=(81/4)9^R2^{-2(b-22)}
$$
as an upper bound for the deleted fraction on the full digit.
[The rational check](evidence/util/exclusions.py) verifies $-\log(1-2^D E_b)<48/65536$.
On the remaining inputs $S_T\le R/(3\cdot2^{11})+7200/(3\cdot2^{22})$.
The log of $1+S_T/3+M/2^T$ is less than .005.

### A common exclusion bound at 57 positions

This opening works even for a very sparse set of failures. For
$r=6,\ldots,15$, [short.cpp](evidence/util/short.cpp) verifies the following counts
per prescribed class, in order,
$$
 (F_r)=(1668,3605,6477,9793,12690,13975,13223,10489,6772,3570).
$$
Use [the budget recursion](discard.md)
with eight trits of working precision, target modulo 27,
and $S_{57}\le9/64$. Each doubling sends the remaining budget
$z$ to $2z$, each legal mark to $(2z-1)/3$. Round down to a grid
value and take minima on the three possible lifts after a mark.

At a fixed input extension, discard an opening if **any** legal
continuation of up to $d$ active steps has $S_l\ge B=1/2$ or
$h_l/B\ge1/2$ at a subsequent position. Apply the
[simultaneous exclusion bound](discard.md)
with horizon 7200, $s=9/64$ and $r_{\max}=15$.
[The rational check](evidence/util/exclusions.py) re-evaluates that sum with these exact
parameters. At most **13,009** words are lost in total over
all opening counts and classes. The argument counts distinct odd
endpoints at each time and total mark count. It applies to the
finer prescription because the sets of assigned words remain
disjoint. It applies on every high extension by taking a sufficiently
precise common positive representative.

Choose $r_0\in\{6,7,8,9\}$, use all $r_0\le r\le15$, and take
$z\le t$ positive. For a parameter $u>0$ replace the normalized
opening weight $t^{r-r_0}$ by
$$
 w_r=\min(z^{r-r_0},u F_r).
$$
Relative to the full mean at fixed $j$, each excluded word costs
at most $w_r c_j(x)/(F_r\sum_x c_j(x))\le u/6$ by (1).
We may thus use the following lower bound for the retained factor,
uniformly in the input extension and in $j$,
$$
 G=\sum_{r=r_0}^{15}w_r-13009\,u/6.                                    \tag{2}
$$
This charges the exclusions once across counts. The cap $uF_r$
prevents the smallest lists from setting the loss for all the
others. [The weight calculation](evidence/util/moves.py) takes the best of the breakpoints
$u=z^{r-r_0}/F_r$, with $z$ the lower approximation to $t$.
For the upper estimate the weights multiplied by $t^{r_0}$
are at most $t^r$. The displacement factor is at most
$1+1/6+2^{-15}$.

## Sweep and replay

For a long opening take $r_0=1$ and $G=\sum_{r=1}^R t^{r-1}$.
Write $E$ for the displacement factor, bounded above by $2^{.005}$
there. For a short opening use (2) and $E=1+1/6+2^{-15}$.
Define
$$
 Z_t(l)=(1-t)\sum_{j\ge0}t^j 2^{-X(l-j,C_0)}
$$
using zero for any unavailable deficit. Then
$$
 (1-g)\delta\ge
 -\log Z_t(n-r_0)+\log((1-t)G/E)-\sigma-ad-gP_b .                         \tag{3}
$$

Indeed fix $o$ and use the [compatibility events](six.md)
for retained openings. The lower mass bound summed with normalized
opening weights is
$$
 \frac{G2^{-\sigma}}{M}
 2^{H(W\mid O=o)-H(P)-[ad+(1-g)(d-H(P))]} .
$$
This uses the cylinder multiplicity above and Jensen on the uniform
support of $(J,Z)$ given $o$. For the upper bound group by total
mark count $k$. A given reference trajectory determines its opening
count if $k$ is fixed, so its discount is at most $t^{k-r_0}$.
For $k<n$ the initial unit $U$ of the reference experiment
must have $2^sU$ failing at $(n-k,C_0)$, and $k\ge n$ has the trivial bound one. The shifted
integer of the earlier proof still has one residue modulo $M$ and
uniform low $d$ bits before restricting to compatible paths, by the
same fair XOR. Thus the total is at most
$2^b E Z_t(n-r_0)/(M(1-t))$. Taking logs and averaging over $o$,
use
$$
 T-H(W\mid O)=\delta-\delta_O,\quad
 d-H(J\mid O)=\delta-P_b-\delta_O,\quad
 \delta_O=\log M-H(O)\ge0
$$
to obtain (3).

Use [the opening tests](variance.md)
at clocks 31, 62 and $b+5$, omitting the third test for $b=57$
since the second already ends at $b+5$. Insert their upper bound
$P_b\le s\delta-p$ into (3). With $H_*$ the terms before $-gP_b$
we obtain $\delta\ge(H_*+gp)/(1-g+gs)$. Use the same tick cap and
the applicable long-opening cap. Subtract $48/65536$ after capping,
also on the short rows for convenience. The deletion estimate makes
the bound valid on the original failures by the
[same contradiction argument](six.md).

[The integer replay](evidence/util/whole.cpp) uses the [previous directed arithmetic](six.md).
It rounds losses up, probabilities up and deficits down.
For (2) the lower approximation is used in $G$ and the upper
approximation to $t$ in $1-t$. All 61 transfer rows are checked.

## Counting

The [result](evidence/main.py) is $n=4091$, $C=44795$ and
$$
 X(n,C)\ge27444615/65536=418.7715911865234375
     >62+.055\cdot1.585n=418.632925 .
$$
Put $Q=3^n$ and $H=\log(24Q)$. The [paired tree](segments.md)
at $319<H<9000$ gives incomparable digit-two crossings
$24Q\le u<1536Q$. A subset of mass greater than $.16$ has
$m_u\le2^{60}u^{-.945}$ and at most $6000+8H/3$ secondary edges.
As in the [previous count](six.md),
the failed residues cost less than $.873/12$ in mass, leaving
more than $1/12$. Choose one successful receiver $v$ per retained
crossing. The fixed clock keeps them incomparable and nonperiodic.
The number $R'$ of new marks lies between 1691 and 1861, and
$2^{C-2R'}u\le v\le 2^C3^{-R'}u$. Thus
$$
 \sum_v 1/v > 2^{-C}3^{1691}Q^{-.055}2^{-60}/18.
$$
The total odd count $r\le1861+6001+8H/3<25500$. Since
$$
 26121+.41504r<36705<47561<\log v<C+3815,
$$
the [visit pack and deadline argument](deadline.md) give
$A(N)\ge N2^{-266}\sum_v1/v$ for
$\log N\ge C+3815+399922=448532$. The exponent is less than
$$
 44795-1.58496\cdot1691+.087175\cdot4091+60+4.17+266
 =42801.635565 .
$$
For $2000\le\log N<448532$ the [direct tree count](band.md)
costs less than $.0852\cdot448532+14<38230$ bits. Below 2000
the desired floor is zero. Thus the timed count is at least
$\lfloor N/2^{42802}\rfloor$ for every positive integer $N$.
The [limiting argument](limit.md) uses $72$ in place of $266$.
It saves 194 bits, giving $\rho>2^{-42608}$.

The choice of transition allows two bits for converting scales.
The [level calculation](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Tree/Range.lean)
uses the ratio $N/((9/4)t)$. The scale used here already gives
level at least 399920. We need no change to the later windows
or to the discrepancy in the [shorter pack](deadline.md).
