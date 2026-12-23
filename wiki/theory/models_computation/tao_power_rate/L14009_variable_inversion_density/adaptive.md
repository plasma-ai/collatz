---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/adaptive
title: "Two adaptive sweeps and the count of receivers"
desc: |
  The second duration depends on the first mark count. Testing several
  continuations on each endpoint gives exponents 25908 and 26102.
tags: []
sources: []
created: 2026-12-22T16:10:05Z
updated: 2026-12-22T16:11:01Z
---

# Two adaptive sweeps and the count of receivers

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [adaptive inputs](inputs.md) for L14009. Write $\rho$ for
the density of visits to one and $A(N)$ for the odd starts in
$(N/3,N)$ meeting both deadlines. We prove
$$
 \rho>2^{-25908},\qquad A(N)\ge\lfloor N2^{-26102}\rfloor\quad(N\ge1).
$$
The density clause uses the central mass and shape bounds.
The timed clause uses the [visit pack at level 135000](terminal.md).

There are two choices on each path. After the first sweep, shorten
the second sweep if we used more trits than planned. After both
sweeps and a fixed reset, try continuations in increasing order of
their cost to the final count. We can price this choice using only
the individual failure bounds, even if the failures are nested.

All logs below are binary except $\ln$. Put $L=1.58496$ and $U=1.585$,
so $L<\log 3<U$.

## A smaller displacement cost

Use the [p30 reverse law](comparison.md) at
precision $l$ with input $\mu$ uniform above $l$ trits. Denote the
stationary density on units by $w$. Run 60 steps to $A$, then
$t=\lceil U(l-1)\rceil+10$ steps to $V$. Write $J,K$ for their two
mark counts. As in [the count comparison](comparison.md)
we work conditional on $J$ in the comparison, with
$D_w(A\mid J)\le D_w(\mu)+.03$. Conditional divergences are averaged.

For the active mask define $N_t$ by $2^t A=3^K V+N_t$, and
$S=2^{-t}N_t$. Take $M_0=3^l$ and an independent uniform integer
$0\le W<2^{t-1}$. Use the single label
$$
 O=-2^t A-W\bmod M_0 .
$$
The pair $(O,W)$ recovers $A$ through $l$ trits and $W$. Since
$H(O\mid J)\le\log M_0$ and $H(W)=t-1$, we have
$$
 t-H(W\mid O,J)\le D_w(A\mid J)+\mathbb E\log w(A)+\log 3.
$$
Indeed there are $2M_0/3$ units. The input likelihood charge before
pricing the binary rules is $\log(2M_0/3)-\mathbb E\log w(A)$,
by the [same cylinder calculation](comparison.md).
Specifying $O,W$ fixes one unit cylinder and the unused higher
trits are uniform.

Use the [modulo-six comparison](comparison.md)
and shift to $W'=W+N_t$. For each candidate $k$ and $c$ marks
already read in forward order, the coefficient of the first mark
of a pair is now $3^{k-c-1}\equiv-3^{k-c-2}\pmod4$. The second
coefficient is twice an odd number. Thus the [two-bit rule](comparison.md)
applies, as does the singleton XOR. For candidates off the
compatible set the coefficients use modular inverses as usual.
The reference still generates $t$ bits. The actual deterministic
top bit is allowed by the singleton bias bound, with predictors
under the actual binary law given $J,O$ and the prefix. The
comparison does not restrict the reference to that top bit before
using uniformity.

Consequently, given the label, $J$ and reference endpoint, each
compatible shifted integer for count $k$ costs at most $2^{-t}/6$
in reference mass. It satisfies $O+W'\equiv-3^k V\pmod {M_0}$.
The factor six cancels the guess cost. The terminal
test may include the density of $V$ given $J,K$ relative to $w$,
since for each fixed $k$ it integrates to one.

Set $z=(2^{t-1}-1-W')/2^t$. Give the half-open interval
$[-j/2,(1-j)/2)$ weight $\Phi(z)=2^{-c_j}$ with
$$
 (c_0,c_1,c_2,c_3,c_4)=(0,.09,.44,.919,1.32),
 \qquad c_j=2.99\log(1+j/2)-3.30\quad(j\ge5).
$$
Set $\Phi=0$ above the intervals. For fixed $S$, the mean of
$-\log\Phi$ over $W$ is the linear interpolation of the $c_j$ at
$S=j/2$. This is exact since $2^t S$ is integral. It is bounded by
$$
 .15y+.58(y-.5)_++ .76(y-1)_++1.5(y-1.5)_+,\quad y=\log(1+S).
$$
Check the half-integer knots and $S=\sqrt2-1,\sqrt8-1$, then use
concavity in $S$ between consecutive breakpoints. For $j\ge5$
the knots lie on the last formula. This is the hinge bound in [the joint comparison](comparison.md).
Its joint estimate with startup and $-.846\log w(A)$ still applies
after averaging over $J$.

The integral of $\Phi$ is bounded above by
$$
 \frac12\sum_{j=0}^{60}2^{-c_j}
 +2^{3.30}31^{-1.99}/1.99 <2.27451 .
$$
The one-sided lattice sum at spacing $M_0/2^t$ costs at most the
integral divided by the spacing plus one, by monotonicity up to
the support endpoint. Since $M_0/2^t\le3/1024$, use $2.27745/M_0$
after multiplying by $2^{-t}$. With $I=4/3+1/32$ a convenient comparison
cost is $3I/M_0$. Allowing for the new bit deficit, the saving is
$$
 \log(3I/2.27745)-.154\log 3 > .6018 .
$$

## Pricing the active count directly

For a stage with a specified maximum active duration $t_*$ let
$c=.00477935t/.016$, $r=\lfloor c\rfloor$ and $\theta=c-r$.
With parameters $\alpha,\beta$ from the table below take
$$
 q(j)=2^{-\alpha 2^{-.016j}-\beta 2^{.04j}},\qquad
 q_c(k)=q(k-r)^{1-\theta}q(k-r-1)^\theta.
$$
The sum over $k\in\mathbb Z$ is at most $\sum_j q(j)$ by the
arithmetic-geometric mean inequality. The [negative count moment](comparison.md)
and [positive count moment](comparison.md)
give
$$
 -\mathbb E\log q_c(K)\le
 1.00011\,(\alpha\,1.016\,2^{.00003905t_*}
             +\beta\,1.08\,2^{.000181625t_*})=:B_*.
$$
For the exact center this follows by substitution. For either
exponential the linear interpolation between neighboring centers
costs at most $1+.028^2\cdot1.03/8$ times its value by the
second derivative bound. These moments are uniform in the unit at
the start of the active steps, hence apply given $J$.

Use $b\ge B_*+\log(I\sum_jq(j))$. The [conditional count
argument](comparison.md)
with the preceding substitutions yields
$$
 D_w(V\mid J,K)\le
 .154(D_w(\mu)+.03)+.000226t_*+b
 +1+.662807+.098651-2.5337+8.11162-.846-.6018 .
$$

| Maximum $l$ | $t_*+60$ | $\alpha$ | $\beta$ | $b$ | Divergence bound |
|---:|---:|---:|---:|---:|---:|
|11748|18689|.33|.02|9.0096|187.0370746|
|6136|9794|.74|.107|8.5088|45.4085914884|

## Adapting to the first count

Take $n=11748$, $H=\log(24\cdot 3^n)$. In the [segment argument](segments.md)
use height cap $18632>H+6$, first height 270 and threshold 64.
Allow $J(x_0)\le20000$ at the first crossing. The tree parameter
$a$ satisfies $a-18w\ge6$, giving $J(s)\le20000+8H/3$ at the final
crossing $s$. With cap $11.02$ the discarded mass is at most
$$
 \frac{310}{.484\cdot20000}+.45+\frac1{64}+\frac{11763}{2^{19}}
 +\frac{.712}{11.02}\sum_{i=133}^{11763}1/i < .81.
$$
The [elimination](evidence/util/segments.py) takes at most 27 blocks.
It gives $m_s\le2^{62.011}s^{-.945}$ on a set of mass above $.19$.

Choose a crossing according to the retained mass, normalized to one.
Keep its first $n$ trits and supply independent uniform higher trits.
The [sum in one residue class](paired.md) bounds each residue probability
by $.873\cdot2^{62.011}3^{-.945n}/.19$. There are $2\cdot3^{n-1}$
unit classes and the minimum stationary density exceeds $.379$.
Thus the starting divergence is at most
$$
 62.011+.087175n+\log\frac{2\cdot.873}{3\cdot.19\cdot.379}
 \le 66.265+.087175n-1.236.
$$
The two rows above deliberately use the larger initial bound
$66.265+.087175n$. Carry the saving through both affine estimates.

Let $T=18689$, $a=6136$, $u=9794$. For total counts $L_i=J_i+K_i$,
project after stage one to
$$
 a'=\max(2500,\min(a,n-L_1))
$$
trits and resample higher trits uniformly. This cannot increase the
conditional divergence since $w$ uses only seven trits. Run stage
two for $u'=70+\lceil U(a'-1)\rceil$ steps. Condition first on the
two earlier counts and average the affine divergence bound. Thus
the second row bounds the average divergence given all four counts.
Write $y_*=45.4085914884-.154^2\cdot1.236=45.3792785124$.

Let $M=a'-L_2$. We use no continuation unless $M\ge2964$, so
the lower clamp on $a'$ cannot affect a success. On these paths
the output agrees with the integer path through $M$ trits. Each
mark consumes one trit and all transition probabilities depend
only on the available seven-trit classes.

## Trying several continuations on the same endpoint

Choose uniformly among three fixed legal reset words of length
17 with six marks for each seven-trit class. To count such words
with $j$ marks, start at duration zero with one choice at $j=0$
on units and zero elsewhere. At each duration add the count at
$2x$ to the count for $j-1$ at $(2x-1)/3$ when the mark is legal.
The [minimum count](evidence/util/adaptive.py) is at least three.
Each word maps uniform extensions to uniform extensions of one digit
by the affine bijection. Thus under $w$ followed by the reset, a
[cell](evidence/assets/continuations.txt) $(q,C,e)$ with $q+6\le M$ fails with probability
at most $2^{-e/65536}$ by the [continuation bound](continuation.md).
Here $e=\mathrm{dp}[C/31][q]$. A success gives a length-$C$
continuation with $q-q_0$ marks for a receiver test at $2230\le q_0\le2400$.
The test is valid on every lift. The rows do not have to use the
same $q$.

Put $P=20909$, $r_0=7/107$ and order available rows by increasing
$$
 c=C+17-L(q+7-2400).
$$
The seven in this expression accounts for six reset marks and the
three choices of reset. Select the first successful row, with a fixed
tie rule and a fixed successful continuation for it. Set
$B=2^{P-c}$ on this event and $B=0$ if all rows fail.

Let $\alpha_0=1$ and let $\alpha_j$ be the minimum of the first
$j$ failure bounds. With $h$ rows available, under the reference law
$$
 \mathbb E_w 2^{-52B^{r_0}}
 \le \alpha_h + \sum_{j=1}^h
       (\alpha_{j-1}-\alpha_j)2^{-52\cdot2^{r_0(P-c_j)}}.
$$
Indeed the probability of no success through $j$ is at most
$\alpha_j$. The test increases with the first successful index,
taking value one on failure, so summation by parts gives the bound.
This only uses marginal probabilities.

The [integer check](evidence/util/adaptive.py) bounds the right hand side by
$2^{-X_M}$ with
$$
 X_M=46.682-.883\,2^{.04(3100-M)}-1.75\,2^{.016(3100-M)}.
$$
There are 110 distinct ranges of integer $M$, including no available
row. Check just below each threshold $q+6$ and use $46.682$ for the
last range. Apply the entropy inequality to $2^{X_M-52B^{r_0}}$
for each set of four counts. The reset uses the same kernel under
both laws, so its conditional divergence cost is zero. Averaging gives
$$
 52\,\mathbb E B^{r_0}\ge \mathbb E X_M-y_* .
$$

## Averaging the two losses together

For $(b,k,f)=(.04,.01213,1.08)$ or $(.016,.0048184,1.03)$ define
$$
 h_b=f2^{k(u+1)-b(a-3100)},\qquad d_b=b-Uk.
$$
Put $x=L_1-(n-a)$. We have $a-a'\le x_+$ and
$u'\le u+1-U(a-a')$. The uniform moments for the entire second
stage, conditional on the first, give
$$
 \mathbb E[2^{b(3100-M)}\mid\text{first stage}]\le h_b2^{d_b x_+}.
$$
Write $A=.883 h_{.04}$, $B_1=1.75 h_{.016}$. For every integer $x$,
$$
 A(2^{d_{.04}x_+}-1)+B_1(2^{d_{.016}x_+}-1)
 \le .0145\,2^{.04x}
     +.3252(2^{.016x}-.56+.28^2\,2^{-.016x}).
$$
The parenthesis is a square. For positive $x$ through 320 check
each value. Beyond 320 divide the two positive exponentials by
$2^{.04x}$ and use monotonicity to pay both with $.0145$.

Apply the same two positive moments and the negative $.016$
moment to the first stage of length $T$. For $b=.04,.016$ this
bounds $\mathbb E 2^{bx}$ by $f2^{kT-b(n-a)}$, and bounds
$\mathbb E 2^{-.016x}$ by $1.016\cdot2^{-.00474030T+.016(n-a)}$.
The result is
$$
 \mathbb E X_M>45.48381,\qquad
 \mathbb E B^{r_0}\ge p>.00201040 .
$$
The check uses the unrounded rational lower bound $p$.

## Counting the receivers

Write $D$ for the product of the forward mask probabilities for
both sweeps, $T'=T+u'$ and $Z=2^{T'}D$. The [uniform product moment](comparison.md)
applied first to the second stage and then to the first yields
$$
 \mathbb E Z^{.07}\le d=1.09^2\,2^{.00908(T+u)}.
$$
Here $.00908=.07-.06092>0$, so replacing $u'$ by its upper bound
is valid. By Hölder applied to $(B/Z)^{7/107}(Z^{.07})^{100/107}$,
$$
 \mathbb E[B/Z]\ge p^{107/7}d^{-100/7}.
$$

For an integer crossing $s$, each successful pair of masks and
specified reset has probability at most $5.238\cdot3^{L_1+L_2}D/3$
by telescoping the stationary densities. The intervening projection
preserves seven trits, and the ratio of extreme positive weights
in the [stationary table](evidence/assets/stationary.txt) is below $5.238$. The artificial lifts do
not affect a successful word, its probability factors or the chosen
continuation. Its receiver satisfies
$$
 v\le 2^{T'+17+C}3^{-L_1-L_2-q-6+2400}s .
$$
Consequently $1/v$ is at least the word probability times
$2^{-P} B/(5.238sZ)$. Comparable receivers would have comparable
crossings, hence the same crossing. From there the first $T$ bits
fix $u'$, the next $u'$ bits fix $M$, and the next 17 fix the reset.
The selected row and word are then fixed. Thus distinct outcomes
are incomparable, even though the lengths vary.

Since $s<1536\cdot3^n$, summing with the crossing masses gives
$$
 \sum_v1/v >
 \frac{.19}{5.238}\,2^{-P-62.011-.6-.087175n}p^{107/7}d^{-100/7}.
$$
Indeed $1/s\ge m_s 2^{-62.011}(1536\cdot3^n)^{-.055}$.
Including the [limiting cost](limit.md) of 72, the exponent is bounded by
$$
 P+62.011+.6+.087175n+72+\log(5.238/.19)
 +\frac{100}7\log d-\frac{107}7\log p<25908.
$$
The [timed count](terminal.md) replaces 72 by 266.

There are at most $n-2230$ marks between crossing and receiver,
and $n-2230+20001+8H/3<80000$ bounds all odd departures. The
[odd-site correction](deadline.md) stays below three since
$160001<2^{18}$. For the lower receiver size, every inverse mark
at $z$ multiplies it by $(2/3)(1-1/(2z))\ge1/2$. Thus throughout
the segment $z\ge24\cdot3^n2^{-(n-2230)}>2^{8000}$. The product of
the correction factors $1-1/(2z)$ exceeds $1/2$, so
$$
 \log v>T+u'+17+C+3+2230L>13121+.41504\cdot80000 .
$$
Here $a'\ge2964$ on success and $C\ge21731$. The upper bound
$\log v<T+u+17+22258+11+U(n-2964+2400)$ permits the visit clock
for $\log N\ge203498$. Indeed $N/v>2^{135002}$ leaves two
bits for the factor $9/4$ in the clock level. The [direct count](band.md)
costs at most $.0852\log N+14<17353$ bits for $2000\le\log N\le203498$.
Below that range the required floor is zero.
