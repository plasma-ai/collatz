---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/deadline
title: "A shorter visit pack and the two deadlines"
desc: |
  A discrepancy at most 26119 turns a path from a receiver into a
  timed count under a weaker lower bound on its logarithmic size.
tags: []
sources: []
created: 2026-12-20T19:20:03Z
updated: 2026-12-20T20:10:44Z
---

# A shorter visit pack and the two deadlines

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

For a [receiver](receivers.md) $t\ge1024$ and $N\ge2^{399922}t$
assume the [visit pack](inputs.md) with the same weight, offset,
odd source and interval conditions, now with $2D-B\le26119$.
Assume this for every positive representative in the indicated
range. Only the existence of this pack is required. We derive
the deadline implication here. All logs are binary.

## From the pack to the two deadlines

Suppose $t$ is nonperiodic and reaches one with $r\le65536$ odd
departures before the first visit. It suffices that
$$
 \log t\ge26121+.41504r.
$$
Write $\theta=\log 3$, $\gamma=2-\theta$. The odd inputs $x$
before one are distinct and at least three. The ordinary length
of this path is at most $\log t+(1+\theta)r+3$, since the extra
logarithmic growth is at most
$$
 \sum_x\log(1+1/(3x))\le
 \sum_{i=1}^r\frac1{3(2i+1)\ln2}\le\tfrac16\log(2r+1)<3
$$
by integrating from $0$ to $r$. For an odd source $v=(t-Y)/w$
in the pack, $B\le\log(v/t)+\theta D+1$ since $0\le Y\le1$.
The discrepancy bound gives $\gamma D\le\log(v/t)+26120$.
Consequently the Syracuse length is at most
$D+r\le(\log v-1)/\gamma$, since $\gamma<.41504$.
The ordinary length is at most
$$
 \log v+(1+\theta)(D+r)+4 < (3/\gamma)\log v .
$$
Here $1+\theta>4\gamma$ and $3.47606\ln(4/3)>1$ by the
[series estimates](evidence/util/segments.py). Taking floors gives
both deadlines, as $3\cdot3.47606=10.42818$.

Because $t<wN\le2.5t$, each source satisfies $N/3<v<N$.
A source determines its forward path. Two different words from
the same source to $t$ would make $t$ periodic. Each word weighs
at most $2.5t/N$, so total weight at least $3/2^{266}$ yields
at least $N2^{-266}/t$ distinct starts.

## Origin of the shorter pack hypothesis

Use the [initial calculations](early.md) for the original or
revised calendar. From date 102 on the following argument is
common to both.
The pack remains an input to the timed result. The histogram,
projection, Fourier, deletion, seed and crossing laws used below
are external. The [scalar check](evidence/util/calendar_bounds.py)
only bounds the costs given these laws and the [calendar](evidence/assets/calendar.txt).
Row $j$, indexed from zero, gives $d_j,\ell_j,h_j$ from the
[calendar definitions][defs], $y_j$ from the [power ledger][power]
and the numerator of $f_j$ from the [scalar ledger][ledger].
The first three columns use 32-bit fields and the last two use
48-bit fields, least significant first. The power series starts at
date 30 and ends at 144. Missing fields are zero.

The working argument has two parts. At date 144 we need only control the mass arriving
too early. In the comparison leading up to that date the error can be
charged over a small subset of parent times. At larger dates we use the
whole window. In both parts a nonnegative test has a smaller Fourier
bound than a general complex test.

## Setup

Write $d_j$ for the mark count at date $j$, and $I_j$ for the window
$[2d_j-\ell_j,2d_j+h_j]$ of parent times. Use any allowed decreasing
weights agreeing with the qualifying seed weights. Write $M_j$ for
the total including bookings, $P_j$ for bookings alone and $B_j$ for
raw active mass. For $j\ge30$ put $m=d_{j+3}-d_j$ and $n=d_{j+4}-d_j$.
For $m\le q\le n$, a test $0\le F\le1$ and a set of times $V\subset I_j$,
put
$$
 A_j(q,F;V)=\sum_{S\in V}
 \langle H_{j,q,S},\operatorname{suffixLaw}(q,S,F)\rangle,
$$
using the [parent histogram][pair] and normalized average modulo $3^q$.
Omit $V$ for the entire window. Write $W_kF(S)=\mathbf E F(S+T_k)$
for the convolution by the time $T_k$ to $k$ marks with fair bits,
so $W_iW_k=W_{i+k}$. The mean of the nonnegative suffix law is $W_qF(S)$.

Here are the identities and bounds from the [active comparison][active].

* $P_j+A_j(m,1)=M_j$. Also $0\le H_{j,q,S}\le .376$, and the sum of
  its means over all $S$ is $B_j\le M_{j-3}$.
* Projecting the suffix law to $m$ trits in $A_j(q,F;V)$ yields
  $A_j(m,W_{q-m}F;V)$, by projection of the law and the histogram.
* For a full step, $A_{j+1}(d_{j+4}-d_{j+1},F)\le A_j(n,F)$.
  Restricting to the next window and decreasing weights can only
  lower this nonnegative sum. This is the direction used for an
  upper estimate on bad arrivals.
* For a lower estimate on good arrivals, apply the preceding bound
  to $1-F$. At $144\le j<253$ this gives
  $P_j+A_j(n,F)\le P_{j+1}+A_{j+1}(d_{j+4}-d_{j+1},F)+f_j$.
  Here $f_j$ is the second column of the [scalar ledger][ledger]
  divided by $10^{12}$. This uses precisely the deletion estimate
  in [forecast_laws][apply].

Normalize by $z=M_{144}/.031\ge1$. Use the scale induction resumed at date 28 or 67 to obtain $M_i/M_{144}\le y_i/y_{144}$ for $99\le i<144$, where $y$ is
the [power ledger][power].
The checker verifies $31y_i\le33y_{144}$ in this
range. In particular $B_j\le .033z$ from $j=102$ through $146$.

## Cost of comparing the two precisions

Let $c=34$ before date 144 and $c=48$ thereafter. Split $(m,n]$
at $m+\lfloor i(n-m)/10\rfloor$, $0\le i\le10$. For a band $(l,u]$
set
$$
 h=\lceil317u/200\rceil,\quad
 w=\lfloor\sqrt{7(c+1)h/20}\rfloor+1,\qquad
 a=\lceil h/2\rceil-w,\quad b=\lfloor h/2\rfloor+w .
$$
The checker verifies $0\le a\le b$ and $l-b\ge1158$. Use the
[good heads][clip] of length $h$ with barrier $2^c$ and radius $w$.
Their complement has mass at most $2/2^c$. For $q<n$ intersect each
band with $(m,q]$, retaining its original $h,w$ and omitting empty
bands. We still have $3^{\min(u,q)}\le2^h$ and all retained counts
are less than $q$.

At primitive depth $s\ge1158$, the magnitude of the Fourier coefficient
of a law marked by a test $G$ with values in $[0,1]$ is at most
$$
 \frac{\sqrt{2.5}+\sqrt{10^5}}{2s^{5/2}}< \frac{159}{s^{5/2}}.
$$
Indeed $G=\tfrac12(1+(2G-1))$. For $1$ use
[primitive_of_mixed][scalar] with the same mixed profile as in
the original forecast. For $2G-1$ use the [marked bound][marked],
which allows any complex mark of magnitude at most one.

In the [head decomposition][head] at conductor $p\in(l,\min(u,q)]$,
a retained head with $d$ marks leaves primitive depth $s=p-d$.
The test at this depth is the shifted $F$ averaged over the
remaining independent waits, still in $[0,1]$. The sum over $d$
of the squared tail bounds is at most
$$
 159^2\sum_{d=a}^b(l+1-d)^{-5}
 \le \frac{159^2}4\left((l-b)^{-4}-(l+1-a)^{-4}\right).
$$
The last inequality integrates the decreasing function $x^{-5}$.
Thus by [head_sum_energy][sum] and [head_collision_dyadic][collision],
the retained detail on the band has second moment at most the right
side times $(6716+7000c)/2616$. Let $E_j$ be the sum of these bounds
over the ten full bands. Retained details on disjoint conductor bands
are orthogonal, even with different heads.

For each band the omitted law has mean absolute value at most $2/2^c$
by [markedLeaf_loss][omit]. Its detail, the difference of two projections,
has mean zero and mean absolute value at most twice that. Pairing the
detail with the histogram centered at $.188$ costs at most $.376(2/2^c)$
per time. Cauchy–Schwarz on the retained part gives, exactly as in
[error_step][step],
$$
 \left| A_j(q,F;V)-A_j(m,W_{q-m}F;V)\right|
 \le \sqrt{.376|V| E_j B_j}+.376|V|\cdot10\cdot 2/2^c. \tag{1}
$$
When $B_j\le Rz$ the checker uses $z$ times the right side with
$R$ in place of $B_j$, rounding the square root upward in units
of $10^{-12}$.

## The low end at date 144

Put $X=26000$, $D=d_{147}=943393$ and $U(t)=1_{\{t<2D-X\}}$.
Follow the active contribution
$$
 L_j=A_j(m,W_{D-d_{j+3}}U)
$$
from date 102 through date 144. For $102\le j<144$ let
$k=D-d_j$, $r_j=\lfloor\sqrt{72k}\rfloor+1$, and
$$
 V_j=\{S\in I_j:S<2d_j-X+r_j\}.
$$
This set is empty at date 102. Its size is $\max(0,\ell_j-X+r_j)$
as checked against the window width.

The full step upper estimate bounds $L_{j+1}$ by
$A_j(n,W_{D-d_{j+4}}U)$. On $V_j$ use (1) with $R=.033$.
The projected sum is at most $L_j$. On the other times the unprojected
sum is at most $.376\sum_{S\notin V_j,\ S\in I_j} W_k U(S)$.
For $x=S-2d_j+X\ge r_j$ the event requires $T_k<2k-x$.
The fair binomial tail bound is at most $\exp(-x^2/(4k))$,
by Hoeffding on $2k-x$ bits, with zero probability for a nonpositive
time. Summing over integer $x\ge r_j$ costs at most
$$
 .376(1+2k/r_j)e^{-18}<.376(1+2k/r_j)/50000000
$$
including the histogram factor, by integrating the tail after its
first term. The date 102 estimate thus bounds $L_{103}$ directly,
with no initial $L_{102}$ cost. The remaining steps telescope
to an upper bound on $L_{144}$.

At date 144 the high end $t>2D+70854$ costs at most
$.376|I_{144}|/10^{12}$. Indeed $h_{144}=66354$ and
$D-d_{144}=124641$, so the waiting time would exceed its mean
by more than $4500$. The [upper binomial tail][clock] is at most
$\exp(-4500^2/(2(2\cdot124641+4500)))<e^{-32}<10^{-12}$.

The total of both losses divided by $z$ is at most $.018634$.
Writing $C$ for the indicator of $[2D-X,2D+70854]$, we obtain
$$
 P_{144}+A_{144}(D-d_{144},C)\ge(.031-.018634)z .
$$
No booked contribution is lost in either tail estimate.

## Terminal count

Use $J_K$ for the indicator of $[2K-X,2K+170000]$.
For $D\le K\le400000000$ the [same median argument][clock] gives
$W_{K-D}J_K\ge.49C$. Indeed for $k=K-D>0$ the probability of
$2k\le T_k\le2k+99000$ is at least $.5-.01$, and $k=0$ is immediate.

Sum (1) for all parent times with $R=.035$ plus $f_j$ over
$144\le j<253$. The cost divided by $z$ is at most $.001374$.
This raw mass assumption follows by induction. With $F=1$, the upper
estimate for $M_{j+1}$ follows from (1) and nonnegative deletion
(the absolute bound $f_j$ also suffices). Thus
$M_{j+1}\le(.031+.001374)z$ whenever the assumption holds through
date $j$. Together with $B_i\le M_{i-3}$ and the initial three
bounds this closes the induction.

Now use the lower estimate with $F=W_{K-d_{j+4}}J_K$ on each full
step up to the desired date. For $d_{j+3}\le K\le d_{j+4}$ use
(1) once more with $q=K-d_j$ and $F=J_K$ without deletion.
For $144\le j<253$ this gives
$$
 P_j+A_j(K-d_j,J_K)\ \ge\
 \big(.49(.031-.018634)-.001374\big)z > .004.
$$
This exceeds the $.0035$ required for [Mid.Terminal][mid] and
supplies $.004$ at $j=246,\ K=d_{249}$ for the [late reset][apply].
For the latter use inherited weights, so bookings vanish. The
original upper estimate for the reset with weights one does not
depend on the new terminal test.

## How the terminal count supplies the limiting input

For the [central mass](inputs.md) use just $j=246$ and $K=d_{249}$.
Under the shape and suffix identities of the [late reset][apply],
the initial words end at $d_{246}=211308591$ marks. The window
has displacements $1158976$ and $1172892$, and the reset supplies
the stated offset bounds. The remaining block has
$d_{249}-d_{246}=38539885$ marks. With zero bookings the terminal
estimate gives more than $.004$ in the interval
$[2K-26000,2K+170000]$. This interval is contained in
$[2K-70380,2K+170000]$. The weights are nonnegative, so enlarging
the interval proves the required lower estimate. This argument
does not use an upper bound on the step count from a visitor to
its receiver.

## From the terminal count to the visit pack

In the [mid proof][mid] take
$K=\lceil(L+X+1)/\gamma\rceil$, where $L$ is clockLevel and
$\gamma=2-\log_2 3$. The same range $399920\le L<149999998$ gives
$d_{147}\le K\le d_{256}$. The low end of $J_K$ gives
$2K-X-(\log_2 3)K\ge L+1$ as needed at the final crossing.
All earlier and final [paddable crossings][cross] with $D'$ marks
and duration $B'$ obey $\gamma D'\le L+X+2$ and
$B'-(\log_2 3)D'\ge L-68$. Hence $2D'-B'\le X+70$.
The [padding][pad] adds two marks, increasing discrepancy by
at most four. Thus the argument by contradiction with no visit pack
works with the bound $X+119$ throughout. All upper time limits,
credit losses and the required pack mass $3/2^{266}$ are unchanged.

For $L\ge149999998$ take $H=\lceil(L+X+118)/\gamma\rceil$ in the
[late proof][late]. The [seed inequalities][seed] use $H>d_{249}$,
$L+X+118\le\gamma H$, and the new central interval $J_{d_{249}}$.
In particular the full time at $d_{249}$ plus $2(H-d_{249})$
is at least $2H-X\ge L+(\log_2 3)H$, sufficient even with ceiling.
The other late estimates requiring $\gamma H\le L+70499$ remain
true. A [final word][room] has $D'\le H$ and
$B'=\lceil L+(\log_2 3)D'\rceil$, giving $2D'-B'\le X+119$.

[defs]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActiveDefs.lean
[pair]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActivePair.lean
[active]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActiveClock.lean
[ledger]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastLedger.lean
[apply]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastApply.lean
[power]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastPower.lean
[clip]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Five/HeadClip.lean
[scalar]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastPowerGrid.lean
[marked]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Five/PrefixCrestFinal.lean
[head]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorClock.lean
[sum]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Five/HeadBoundSum.lean
[collision]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Five/HeadCollision.lean
[omit]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorMark.lean
[step]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorBase.lean
[clock]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastClockLaw.lean
[mid]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/MidInput.lean
[cross]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/MidRate.lean
[pad]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/MidPad.lean
[late]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/Late.lean
[seed]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/LateSeedLower.lean
[room]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/LateRoom.lean
