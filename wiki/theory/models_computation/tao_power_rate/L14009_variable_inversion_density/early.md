---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/early
title: "Two score thresholds for the initial forecast"
desc: |
  Overlap and a centered comparison give threshold 4.755. Revised
  arrival windows and direct prices lower it to 4.352.
tags: []
sources: []
created: 2026-12-20T20:10:44Z
updated: 2026-12-20T20:10:44Z
---

# Two score thresholds for the initial forecast

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

The [six-state comparison](six.md) uses the original calendar
and threshold $4.755$. For the [two preparations](native.md)
use two wider windows and threshold $4.352$. We explain the
early stage of the forecast for each. Both feed into the same
[late comparison and deadline argument](deadline.md).

Take the seed, projection, profile and active comparison laws
in the cited development as inputs, with the stated changes
to the calendar. The [scalar calculation](evidence/util/renewal.py)
checks the overlap, prices, intercepts and handoff to the
power ledger. Here $\log$ denotes the binary logarithm.

## Overlapping clock windows

Keep all the original [dates](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActiveDefs.lean) and write
$I_j=[L_j,R_j]=[2d_j-\mathrm{lo}_j,2d_j+\mathrm{hi}_j]$.
Starting at time $s\in I_j$, continue with fair bits. Write $T_i$
for the absolute time at which we reach $d_{j+i}-d_j$ further marks,
and $D_i=\{T_i\notin I_{j+i}\}$. Successive waiting times are
independent, each ending with its last required mark. The probability
of waiting $u$ bits for $k$ marks is $\binom{u-1}{k-1}2^{-u}$ for
$u\ge k$, zero otherwise.

At $j=0$ the two additional windows have total loss
$$
 .376\sum_{s\in I_0}\Pr_s(D_1\cup D_2)\le .639.                     \tag{1}
$$
This uses the probability of both windows passing, summed over
the first arrival time. For any active seed the proof of
[first_loss](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActivePair.lean) bounds the decrease from the unrestricted fine
law to the initial active total by the left side of (1). Indeed
the two-window suffix family has exactly the complement probability
by its definition. Thus, in [the entrance argument](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActiveClock.lean),
writing $M_j=\mathrm{total}(j)$ including booked mass and $B_j$
for the raw active mass, the same three raw projection upper
bounds imply
$$
 \mathrm{nativeScore}\ge 4.755
 \quad\Longrightarrow\quad M_0-\mathrm{forecastPenalty}(B)\ge 4.116.
                                                                    \tag{2}
$$
The coefficient signs, projection depths and family requirements
are unchanged.

For $0\le j<28$ the forecasts use two future windows, then the
next step adds the third. The left side of [window_debit](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorWindow.lean)
is exactly
$$
 .376\sum_{s\in I_j}\Pr_s(D_1^c\cap D_2^c\cap D_3).
$$
The original endpoint cost is at least
$.376\sum_s\Pr_s(D_3)$ by [window_excess](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorExcess.lean) applied to the
unconditional waiting time to the third mark count. We can therefore
subtract any lower bound $g_j$ on
$$
 .376\sum_{s\in I_j}
 \big[\Pr_s(D_2\cap D_3)+\Pr_s(D_1\cap D_2^c\cap D_3)\big].          \tag{3}
$$
The two terms are disjoint. The [deletion estimate](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorTotal.lean)
uses the same parent histogram cap, so its endpoint cost decreases
by at least $g_j$. All old spectral and discarded-mass estimates
remain available.

Here are details of the arithmetic for (1) and (3).

* For the $k$th-mark waiting time let $C_k(u)$ be the number of
  $u$-bit strings reaching $k$ marks by time $u$. These counts are
  zero below $k$ and satisfy
  $C_k(u)=2C_k(u-1)+\binom{u-1}{k-1}$. The function `cdf` uses this
  recurrence. Write $H_k(u)=C_k(u)/2^u$, with value zero for
  $u<0$.
* `before` computes the sum over all starting times in $[A,B]$
  of the probability of arriving at $t$. This is
  $H_k(t-A)-H_k(t-B-1)$. The function `miss` gives the probability
  from time $t$ of missing $[A,B]$, equal to
  $1-H_k(B-t)+H_k(A-t-1)$. Both functions return lower bounds in
  units of $1/Z$, $Z=2^{44}$, after rounding down.
* For (1) the script sums over $t\in I_1$, multiplying `before`
  from $I_0$ by the probability of success from $t$ to $I_2$.
  For this second factor, $\max(0,Z-1-\texttt{miss})/Z$ is a lower
  bound.
* For the first term in (3) use only the first 136 times just outside
  either end of $I_{j+2}$. At each such time $r$, multiply `before`
  with $d_{j+2}-d_j$ marks by `miss` to the third window.
  For the second term use times $t$ among the first 136 just outside
  either end of $I_{j+1}$ and $r$ among the first 136 times **inside**
  the corresponding end of $I_{j+2}$. Multiply `before` for $t$
  by the waiting-time probability for $r-t$, then by `miss` from
  $r$ to the third window. The two choices of end give disjoint
  events by the value of $t$. The script checks the 136 inside times
  fit the second window. It rounds the waiting-time probabilities
  down in the same units, and rounds the resulting $g_j$ down to
  multiples of $10^{-12}$.

## Centering the retained error

Write $E_j,F_j$ for the first two columns of the [scalar ledger](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastLedger.lean)
after dividing by $10^{12}$. Let $W_j=.376|I_j|$, $f_j=F_j-g_j$
and $\psi_j(b)=\sqrt{b-b^2/W_j}$. For $j<28$ we have
$$
 |M_{j+1}-M_j|\le E_j\psi_j(B_j)+f_j.                             \tag{4}
$$
To see this, use the same band decomposition as [error_step](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorBase.lean).
For each time $s$ let $A_s$ be the parent histogram between zero
and .376 and $G_s$ the retained detail, of mean zero and second
moment at most the common band budget $e$. Thus
$\sum_s\mathbb E A_s=B_j$ and
$\sqrt{W_j e}\le E_j$. Replace $A_s$ in the retained pairing by
$A_s-B_j/|I_j|$, leaving it unchanged. By Cauchy–Schwarz the
absolute value of the summed pairing is at most
$$
 \sqrt{(.376B_j-B_j^2/|I_j|)\,|I_j|e}\le E_j\psi_j(B_j).
$$
Use the original discarded-part estimate from `pair_discarded`
and the smaller deletion estimate proved above. This gives (4)
by the same subtraction as [error_total](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorTotal.lean).

## Restarting the comparison at stage 28

For $p>0$ define
$$
 J_j(p)=\max_{0\le b\le W_j}(\psi_j(b)-p b)
       =\frac{1}{2(p+\sqrt{p^2+1/W_j})}.
$$
The identity follows by putting $b=W_j(1+u)/2$ and maximizing
a linear functional of $(u,\sqrt{1-u^2})$.

Take $x=3.132$ and $(z_0,z_1,z_2)=(.604,.686,.798)$.
For $k=0,1,2$ set $t_j=1$ when $j<k$ and $t_j=1-z_k$ otherwise.
The script checks
$$
 \sum_{j=0}^2\frac{f_j+E_j J_j(.19t_j)}{t_j}\le4.116.
$$
It also checks $x+\sum_{j=0}^2(f_j+E_jJ_j(.19))\le4.116$.
Since $\mathrm{forecastPenalty}(B)=.19\sum_{j=0}^2 E_j B_j$,
(2) and (4) imply $M_3\ge x$ and $M_3\ge z_k M_k$.
For the latter, write
$$
 \frac{M_3-z_k M_k}{1-z_k}
   =M_0-\sum_{j=0}^2\frac{M_j-M_{j+1}}{t_j}.
$$

Initialize $Y_j=x/z_j$ for $0\le j<3$ and $Y_3=x$.
For $3\le j<28$ take the computed positive value
$$
 Y_{j+1}\le Y_j-f_j-E_j\psi_j(Y_{j-3}).
$$
Square roots in $J_j$ round down to multiples of $10^{-12}$,
and those in this recurrence round up, then $Y_{j+1}$ rounds
down. The replay verifies $Y_{j-3}\le W_j/2$ at each step.

Inductively $c=M_j/Y_j\ge1$ and $M_i\le cY_i$ for $i\le j$
through $j=28$. The base case is the bound at stage 3. For the
step, [the delay inequality](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActivePair.lean) gives $0\le B_j\le M_{j-3}$.
Hence
$$
 \psi_j(B_j)\le c\psi_j(B_j/c)\le c\psi_j(Y_{j-3}).
$$
The first inequality follows by squaring, and the second uses
monotonicity up to $W_j/2$. Thus (4) and $f_j\ge0$ give
$M_{j+1}\ge cY_{j+1}$, so the scale can only increase.

Write $y_j$ for [ForecastPower.lower](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastPower.lean). Up to stage 29
these values come from the original scalar ledger. The checks give
$$
 Y_{28}=.347257064082\ge y_{28}=.344918099840,\qquad
 Y_i y_{28}\le Y_{28} y_i\quad (25\le i\le27).
$$
Consequently $M_{28}/y_{28}\ge1$ dominates $M_i/y_i$ for the three
preceding stages. This is sufficient to resume the original
[scale_step](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastPower.lean) from stage 28 since it needs only the parent
three steps back. Equivalently keep the assertion for the three
most recent predecessors in each induction step. The original
endpoint check then gives $M_{144}\ge.031$ and
$M_i\le1.2M_{144}$ for $141\le i<144$.

These are the two conclusions of [ForecastSetup.start](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastClockStart.lean).
The original upper bound and delay hold independently of the score.
In [ForecastTerminal](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastTerminal.lean) use the two conclusions directly for
`floor` and `start`, adding the same nonnegative `extra` for
normalization. All uses in `controls` and `forecast_terminal`
then follow unchanged. In [ForecastApply](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastApply.lean), (2) applies
to each permitted weight extension by equality on the seed family.
Thus the intermediate and late conclusions follow as before,
including the unchanged upper estimate for the all-ones reset.
This gives the offer at $4.755$ under the stated comparison laws.

## Pricing the comparison directly

Use [the same notation](deadline.md) with $M_j$
including bookings and $B_j$ raw. Set $m=d_{j+3}-d_j$ and
$n=d_{j+4}-d_j$. For each $j<67$ take the [renewal certificate](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastRenew.lean)
row $117+j$ and the [listed atoms](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActiveAtoms.lean). Write $e$ for the
sum of $(a.e/2^{60})^2$ over its atoms, and $b$ for the row fee
divided by $2^{96}$. Use the following reveal count $k$ in the fee.
$$
 k=\begin{cases}
 d_{\min(30,j+2)}-d_j & j<30,\\
 d_{j+1}-d_j & 30\le j<67.
 \end{cases}
$$
In detail, the fee is
$$
 2^{48}\left(\sum_a\operatorname{omission}(a)
    +\left\lceil2^{48}\Pr(\operatorname{Bin}(h,1/2)<k)\right\rceil\right)
 +\left\lceil(n-m)/320\right\rceil
     \operatorname{weight}(\operatorname{hit}(c),m),
$$
where $h$ is the first atom's bit length. Use $c=4$ before date 30
with omissions $a.b$, then $c=12$ with omissions 16. The
[hit weight](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastHit.lean) is evaluated from its packed digits and decrements.

Only the reveal term changes from the pinned row. All conductor
intervals, energies, omissions and the first-hit estimate are the same.
In [priced](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastRenew.lean), validity of the atom path does not depend on
$k$ except that the reveal estimate needs $k\le h+1$.
The [checker](evidence/util/renewal.py) verifies this and $k\le\lfloor .67m\rfloor$.
Thus [priced_bound](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorChain.lean) applies to the suffix family ending at
the $k$th mark and satisfying the indicated windows. As in
[priced_law_of_verify](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorChain.lean), this family is prefix-free and
either empty-word only for $k=0$, or each word ends at its last mark.
Use the same [verification of the mixed profile estimates](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorRenew.lean).
The resulting spectral comparison has retained second moment at
most $e$ and mean absolute discarded detail at most $2b$.

Set $W_j=.376|I_j|$, $E_j\ge\sqrt{W_je}$ and
$f_j\ge W_j b+\delta_j$ with the deletion charge $\delta_j$ below.
The [centering argument](early.md)
gives for all $j<67$
$$
    |M_{j+1}-M_j|\le E_j\sqrt{B_j-B_j^2/W_j}+f_j.              \tag{5}
$$

## Deletion at the lower precision

For $j<28$ use exactly the
[overlap saving](early.md)
on the endpoint cost from $j$ to $j+3$. At 28 and 29 no window
is added, so $\delta_j=0$.

For $30\le j<67$ write $F_{q,S}$ for the $q$-trit suffix law with
the first $d_{j+1}-d_j$ marks required to end in $I_{j+1}$, starting
at time $S$. By [M_next_hist](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActivePair.lean), $M_{j+1}$ less the bookings
already present at $j$ is precisely the pairing of $F_{n,S}$ with
the date-$j$ histogram. Dropped weights at $j+1$ enter these bookings,
so the pairing uses the full parent weights. The spectral comparison
above projects this law to $m$ trits, giving $F_{m,S}$ by
[law_proj](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActivePair.lean). Its difference from the unrestricted $m$-trit
pairing is a nonnegative loss from missing $I_{j+1}$.

Expand this loss over parents at date $j-1$. The branch to date $j$
has $d_j-d_{j-1}$ marks. The additional suffix has $m$ marks,
so only $d_{j+3}-d_{j-1}=\operatorname{nextQ}(j-1)$ trits are needed.
Increase the date-$j$ weights to their date-$(j-1)$ values, and
drop the requirement of arriving in $I_j$. Both changes increase
the bound on the loss. The [histogram cap](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActivePair.lean) at date $j-1$
now bounds it by
$$
 .376\sum_{S\in I_{j-1}}
    \Pr(S+T_{d_{j+1}-d_{j-1}}\notin I_{j+1}).
$$
This compares a nonnegative sum directly, with no independence
assumption on the actual parent distribution. The fair waiting time
appears by averaging the restricted suffix law over all trit addresses.

For the cost from date $i$ to date $v$ put $u=d_v-d_i$,
$A=\min I_v-\min I_i$ and $B=\max I_v-\max I_i$.
By [window_excess](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorExcess.lean) the displayed type of loss is bounded by
$$
 .376\{D(A-u,A)+D(u,B)\},\qquad
 D(k,t)=2^{1-t}\sum_{r<k}(k-r)\binom tr .
$$
This supplies $\delta_j$ with $i=j-1,v=j+1$ on dates 30 through 66
and the cost before the overlap saving for $i=j,v=j+3$ on dates
0 through 27. For either calendar use the endpoints of that
calendar throughout the computation.

## Entering the power induction on the revised calendar

Use the preceding comparison with the changes to $h_1,h_2$
specified below. In the intercept calculation replace $.19t_j$
inside $J_j$ by $.19t_j E_j^{\rm old}/E_j$ to preserve the
coefficient of $B_j$ in the native penalty. Here $E_j^{\rm old}$
is the first column of the original scalar ledger divided by
$10^{12}$. Apply (5) in place of (4). For $j<3$ set
$y_j=x/z_j$, then $y_3=x$. Round the next entry down after
subtracting $f_j+E_j\sqrt{y_{j-3}-y_{j-3}^2/W_j}$ from $y_j$.
As before $y_{j-3}\le W_j/2$ and $B_j\le M_{j-3}$. Hence
$M_j/y_j$ for $j\ge3$ is nondecreasing and at least one.

In the [calendar](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActiveDefs.lean) keep all mark counts $d_j$ and lower
endpoints. Replace $h_1=157$ and $h_2=180$ by $174$ and $189$.
These are the upper displacements from $2d_j$. Keep every other
window unchanged. The revised upper displacements are nondecreasing,
and all widths are still at most $2^{23}$. The other grid conditions
use only the lower displacements and dates. The active families,
windows tested in the suffix laws and booking weights throughout
use this same revised calendar.

The [first-loss calculation](early.md)
on the wider windows gives
$$
 .376\sum_{S\in I_0}\Pr_S(D_1\cup D_2)<.424273 .
$$
Here $D_i$ is failure to land in $I_i$. The checker uses the
same lower sum for passing both windows with the new endpoints.
The seed, its fine law and the three projections used to bound the raw
masses are unchanged. In particular the [initial cap and projections](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActivePair.lean)
use only the seed window, the dates and monotonicity of the weights.

Apply the preceding calculation with the revised widths and
endpoint charges, including the overlap savings for the new windows.
The renewal rows, reveal counts and fees do not depend on the widths.
In the four intercept tests use $4.352-.424273$ for the available
budget, $x=2.887$ and $(z_0,z_1,z_2)=(.577,.657,.781)$.
The [exact checker](evidence/util/renewal.py) gives
$$
 y_{67}=.059737582228>.059530095072=Y_{67},\qquad
 y_iY_{67}\le Y_i y_{67}\quad(64\le i<67).
$$
Here $Y$ denotes the original power ledger.
The [original induction](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastPower.lean) therefore resumes at date 67 with
the required three predecessors.

For the late reset with all weights one, the revised totals still
obey the cap of 78 at dates 141 through 144. Indeed $M_0\le52$
and $B_0,B_1,B_2\le100$ by [the initial cap](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActivePair.lean).
Since $B_j\le M_{j-3}$ thereafter, it suffices to add $10E_j+f_j$
at each step of the [scalar comparison](early.md),
using the original power prices starting at date 67. The checker
bounds the final sum including 52 by 77. Induction gives the cap
through date 144.

This supplies the [visit clock](deadline.md). In particular the
changes in the first two arrival windows cost no extra bits in
the visit pack.

The later calculations use only the unchanged dates, the
original power induction from date 67 on and the reset bound.
In particular the estimates from date 102 in the [shorter
pack argument](deadline.md) need no change. We keep the
discrepancy $26119$ and the sufficient scale $N\ge2^{399922}t$
for both calculations.
