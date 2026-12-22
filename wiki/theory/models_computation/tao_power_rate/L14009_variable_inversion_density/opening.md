---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/opening
title: "Keeping five trits by starting with doublings"
desc: |
  The sweep reaches 690.953125 bits at 7073 trits and 147436 shortcuts.
  Pairing the branches gives exponents 140795 and 140989.
tags: []
sources: []
created: 2026-12-20T04:37:24Z
updated: 2026-12-20T04:37:24Z
---

# Keeping five trits by starting with doublings

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

The [previous calculation](sweep.md) used five odd
inversions to start each sweep, spending five ternary digits. We
can keep all five digits. The key is to **test** short inverse paths
using the original law on failures, while the main construction
starts with five doublings. The tests constrain how much entropy the
main construction can gain at the very beginning. This leaves more
digits for the main rows where spending them is most effective.

Three other changes contribute. We use ten levels of information about
the starting set, charge for very small sets only once in a sweep and
allow an additional mark even when a few headers fail. For the final
count we compare two branches using the same unknown trit.

## The starting table

Let $T$ halve even inputs and take odd $x$ to $(3x+1)/2$. Write
$\log=\log_2$, $\theta=\log 3$, $U=65536$. At precision $n\ge2400$
and clock $C$, a success is a sequence of $C$ inverse shortcuts with
$n-2400$ odd inversions, ending in $F$ modulo $3^{2400}$. Take $F$
to be all fine residues in the native 41-trit cylinder scoring
at least $5.765$, with the preparation in the [seed proof](nested.md).
This contains the successful extensions of the earlier selection.
Assume, as in [BothForecasts](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/Offers.lean),
that the 41-trit address and the score suffice for both forecasts at every
positive representative.

For each unit digit $i=1,2$ write the input as $i+3X$. A bound $X(n,C)$
means that at most $2^{-X(n,C)}$ of the free residues fail, separately
for each digit. Thus every law on those failures has deficit
$\delta=(n-1)\theta-H(X)\ge X(n,C)$. If a proposed positive bound $D$
is false, the uniform law on failures has $\delta<D$ and density
at most $2^D$ relative to uniform on the free group. Every allowed
prefix leads to failures for the remaining clocks.

Take the union of two tables of bounds, retaining the maximum at a
given pair of clocks.

* The [fine ledger entries](sweep.md)
  still hold by inclusion.
* At 600 trits let $G_a$ consist of the coarse residues with conditional
  failure at most $2^{-a}$ on the additional 1800 trits, $1\le a\le10$.
  The [nested calculation](nested.md) proves coarse failure
  bounds $2^{-x_a}$ for paths to $G_a$ at $(l,C)$. At $(l+1800,C)$
  the fine failure fraction is at most
  $2^{-10}+\sum_{a=1}^{10}2^{-a-x_a}$. Choose a path to the largest
  available index **before** adjoining the extra trits. Its extension
  permutes them. Averaging the resulting geometric sum proves the claim.

Zero always works. Use clocks divisible by 62, filling spare time by
doublings. When rounding a seed up to its first such clock we can use
six shortcuts per additional odd inversion, by [padding](sweep.md). Between adjacent clocks we can add any number from 0 to 26.
The [header table](headers.md) gives a word on every input slice
for $q\le22$ at width $H(q,q)\le62$. For $23\le q\le26$ use
$H(22,22)+H(q-22,q-22)\le49+13$. A fixed choice per low slice acts
by a permutation on the remaining free coordinate, so it preserves
the bound after averaging.

## One sweep

Use the [variable row transport](sweep.md).
Rows in a family share duration $d$, header width $h$, exponent
$\beta$ and cutoff $K$. A [policy](evidence/assets/opening.txt) assigns weights
$a_q$ to the possible numbers $0\le q\le22$ of odd inversions.
The policy comparison is
$$
 \sum_q a_q F_q(p)\ \ge\ \min(p^{1-\beta},p\,2^{K\beta})
 \qquad(2^{-(d-h)}\le p\le1).
$$
Here $F_q$ can be the [binomial profile](headers.md)
or the [averaged profile](averaged.md). If a move with
one extra low mark fails on at most a fraction
$\xi$ of the low slices, its binary translation when available is
independent of the slice. For a fixed binary input take the minimizing
move in the enlarged list before averaging the slices. On the
exceptional slices use the ordinary list. Convexity of the integral
over superlevel sets then gives the profile at radius $r+1$ discounted
by $1+\xi(P_{r+1}/P_r-1)$, where $P_r=\sum_{j=0}^r\binom{d-h}j$.
This is a statement about the **averaged row inequality**. Use the
original $a_q$ everywhere else, including the reference probabilities
$a_q/\sum a_q$ and the clock recursion.

Start with five doublings. Up to translation the free coordinate is
$Z=2^5X$ with deficit still $\delta$. Use the following parameters.
The error column is in units of $1/U$ bit.

| $h$ | Initial smoothing width $b$ | $D_h$ | $p_h$ | Error $e_h U$ |
| ---: | ---: | ---: | ---: | ---: |
| 54 | 100 | 98 | 24 | 14 |
| 58 | 100 | 66 | 24 | 14 |
| 64 | 100 | 30 | 24 | 14 |
| 70 | 100 | 30 | 24 | 14 |
| 81 | 110 | 20 | 24 | 14 |
| 100 | 125 | 14 | 21 | 92 |
| 132 | 155 | 9 | 19 | 332 |

Set
$$
 T_n=\lceil317(n-1)/200\rceil+7,\quad B_*=T_n-(b-h),\quad
 C_0=C-62\lceil(5+T_n)/62\rceil .
$$
After $b-h$ further doublings, use an initial duration $i$ followed
by durations $d$ until reaching $B_*$, shortening the last duration.
Average over $0\le i<d$. Only durations exceeding $h$ are active.
Fill the shorter durations and any remaining clock slack with doublings.
As in the [phase count](sweep.md), put
$$
 S=B_*+d-2h-1,\quad w_j=(d-|S-jd|)_+,\quad J=\lceil S/d\rceil,
 \qquad g=(d-h)\beta/d .
$$
There are $w_j$ phases with $j$ active rows. Only use $J\le104$
and $n-22J\ge2400$. Compute
$$
 z_0(l)=2^{-X(l,C_0)},\quad
 z_{j+1}(l)=\min_a\sum_q a_q z_j(l-q),\quad
 H_*=\frac1d\sum_j w_j(-\log z_j(n)).
$$
The minimum runs over policies of the same family. For any actual
probabilities $\pi_q$ the relative entropy inequality gives
$$
 \sum_q\pi_q[-\log z_j(l-q)+\log(\pi_q/a_q)]
 \ge-\log\sum_q a_q z_j(l-q).
$$
This is why one can choose the policy separately at each remaining
precision and use all the branches in the same bound.

### The smoothing error

Write $P_b(Z)=H(2^bZ+U_{2^b})-H(Z)$, with $U_m$ independent
uniform noise on $\{0,\ldots,m-1\}$. Take $2\le a\le12$ and assume
the proposed $D\le K-a$. Set $\tau=2^{-a}$ if $K<d-h$, zero otherwise.
Then
$$
 (1-g)\delta\ge H_*-gP_b(Z)-e_h-1.444g\tau.                 \tag{1}
$$
Here we apply the [tangent argument](tangent.md) with
initial width $b$ in place of 155. In brief, replace $x\ln x$ below
$\tau$ by its tangent there. The convex variational gain may be
averaged over the lifted histories before making this replacement.
The normalized reference bound gives density at most $2^D$ after
averaging. Thus the lemma there applies with $A=2^K$ whenever
$\tau>0$. Every noise increment from $b$ through $T_n-1$ occurs
with coefficient $g$ after phase averaging. The modified deficits
telescope and at the first endpoint the replacement costs at most
$g\tau/\ln2$. This is the only cutoff cost.

[The rational calculation](evidence/util/opening.py) checks the following error estimates.
A row of actual length $d'>h$ uses at most 22 odd inversions. For
$s$ marks in a header of certified width $w$, use its first $w$
positions within the available header. This gives
$$
 N/2^{d'}\le ((3/2)^s-1)2^{w-\max(h,w)}+3^q2^{-h}.
$$
For a longer header its start moves earlier, which only decreases
this upper bound. For a partially covered header with $w>h$ use
all $h$ positions on those slices where it exists. The displayed
bound then uses the full factor $1$. The bound follows by putting
the high marks as late as possible and bounding the low terms by
a geometric sum. It gives $|t|\le D_h2^{d'}$ for the displacement
in [equation (2)](sweep.md).
Only $-N/3$ varies once the sequence of odd counts is fixed, with
range of length at most $(D_h+1)2^{d'}$.

After $j$ active rows, the elapsed time $l$ since $Z$ is at least
$b-h+(h+1)j$ and the accumulated factor $M$ of three is at most
$2^{35j}$. Round $2^{l+h}/M$ down to a multiple of $3^{22}$ for
the averaging length. The relative loss is below $2^{-65}$.
Since $h+1-35\ge20$, the aligned displacement relative to $2^l$
is at most
$$
 (D_h+1)2^{h-b}/(1-2^{-20})<2^{-p_h}.
$$
The carry ratio for this row is at most $2^{1-p_h-20j}$ using the
same bound with a factor two and the length correction. The terminal
noise covers at least 128 periods. Its deficit is at most
$1/(65536\ln 2)$ by the variance of the two possible period counts.
As $\beta\le.62$ and $g\le.5$, the two endpoint comparisons per row,
carries and final noise cost at most
$$
 104\cdot.62\cdot2\left(B(p_h)+B(65)+12000\cdot2^{-65}\right)
 +\frac{2^{2-p_h}+.5/65536}{\ln2}<e_h,
 \qquad B(p)=2^{-p}(p+1000/693).
$$
Here $B(p)$ bounds the binary entropy of the corresponding mismatch
indicator, as in the [endpoint comparison](tangent.md).

### Testing the first bits

Let $D_0=\min(900,\lfloor X(n,C-62)\rfloor+3)$ and restrict the
proposed $D$ to at most $D_0$. Use two [window policies](evidence/assets/preliminary.txt)
at $(h',d')=(31,62),(62,b+5)$, with their own exponents $\beta'$,
cutoffs $K'$ and weights $a'_q$. Put
$$
 W=-\log\sum_q a'_q2^{-X(n-q,C-62\lceil d'/62\rceil)} .
$$
Each window contributes the affine upper bound
$$
 L_{h'}(\delta)=
 \frac{\delta-W+c_{h'}}{\beta'}
 +\begin{cases}
 .532\cdot2^{-\min(20,K'-D_0)} & K'<d'-h',\\
 0 & K'\ge d'-h'.
 \end{cases}
$$
Here $c_{31}=.0658,c_{62}=.00376$. Use a capped policy only if
$K'\ge D_0$. By the [three-window comparison](windows.md)
and the [restricted first summand](near.md),
$$
 P_b(Z)\le 4.124(\delta-X(n-5,C-62))+.0018
              +L_{31}(\delta)+L_{62}(\delta)=s\delta-p.           \tag{2}
$$
The first term tests 31-step words with five odd inversions. A sum
of four translation sets covers enough of a short interval to give
an entropy gain factor of $.97$. Restricting one summand to a span of 276
lets that same test restore the five low digits in the entropy bound.
The other two terms use the row inequality on the original input.
Unused time in each test may be filled with doublings.

Substitute (2) in (1). The valid new bound at **the same precision**
$n$ and clock $C$ is
$$
 \min\left(D_0,K-a,\frac{H_*-e_h-1.444g\tau+gp}{1-g+gs}\right).
                                                               \tag{3}
$$
Indeed, if the uniform failure deficit were less than this minimum,
all the assumptions about its density would hold and (1) and (2)
would contradict that strict inequality.

### Integer evaluation

The [replay](evidence/util/opening.cpp) uses the [earlier integer representation](sweep.md)
for the $z_j$, including upward rounding at every addition, and
downward rounding of negative logarithms. It queues the numerator
$dH_*$ by the destination clock. The length of this queue is 194
ticks, strictly exceeding every delay used. At fixed $n$ the delay
depends only on $n$. The program may skip candidate sweeps, but it
includes both phase counts whenever they are needed in a chosen sweep.

In (2), round the three errors up to $118/U,4313/U,247/U$. Round
$4.124$ and each $1/\beta'$ up to the next multiple of $1/U$. This
is safe since $\delta\ge W$. Indeed, for any one available $q$
a fixed translation per slice gives an output law of deficit at most
$\delta$ on failures, and $\sum_q a'_q\ge1$. The same argument
applies to $X(n-5,C-62)$. Select one valid affine line per window
by evaluating the lines near the previous clock's deficit. Any
selection is valid. Round the extra charges up and the positive
quotient (3) down, then take the maximum over proved bounds. The
search is over a finite collection of usable clocks with no
optimality assumption.

## From the deficit to the count

The [integer replay](evidence/util/opening.cpp) gives
$$
 n=7073,\quad R=n-2400=4673,\quad C=147436,\qquad
 X(n,C)\ge45282304/65536=690.953125.
$$
Let $Q=3^n$, $H=\log(24Q)$ and $\alpha=.945$. We have
$7200<H<12000$ and
$$
 X(n,C)-(1-\alpha)\log Q>690.953125-.055\cdot1.585n
     =74.36435>74.36.
$$
Use the [paired tree](paired.md) starting from five.
It groups several inverse edges in a row. Two possible side branches
can use the same previously unknown digit when splitting the mass.
Stop at the first row endpoint $u\ge24Q$. These endpoints are
incomparable, have digit two and lie below $1536Q$. On more than
$.11$ of the original mass, the endpoint probability satisfies
$m_u\le2^{72}u^{-\alpha}$ and the number of secondary edges is at most
$10H$.

For fixed $0\le v<Q$, the [crossing sum](paired.md)
over possible $k$ with $u=v+kQ$ satisfies $\sum k^{-\alpha}<.873$.
There are at most $(Q/3)2^{-X(n,C)}$ failing residues on digit two.
The failed mass inside the good part of the tree is therefore below
$$
 (Q/3)2^{-X(n,C)}2^{72}Q^{-\alpha}\cdot.873
 <\frac{.873}{3\cdot 2^{2.36}}<\frac{.873}{15}.
$$
More than $1/20$ of the mass remains. Choose one successful lift $t$
per retained endpoint. Then $T^C t=u$ and
$$
 2^{C-2R}u\le t\le2^C3^{-R}u .
$$
In fact each odd inverse $(2x-1)/3$ encountered is positive and at
least $x/2$ since integrality requires $x\ge2$. Each lift is
nonperiodic, and comparability would imply comparability of its
endpoints after applying $T^C$. Since $1536^{.055}<3/2$, we have
$$
 \sum_t\frac1t\ge 2^{-C}3^R\sum_{u\ \mathrm{retained}}\frac1u
 >2^{-C}3^R Q^{-.055}\,\frac{2^{-72}}{30}.                  \tag{4}
$$

### The deadlines and all positive integers

For the [Timed condition](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Main/Count.lean), use the lower endpoint of the
crossing interval as well as the inverse word. In fact
$$
 149300<C-2R+\log(24Q)\le\log t<C+3815
$$
since $1536\cdot3^{2400}<2^{3815}$. There are at most
$r=R+120000+1=124674$ odd departures from $t$ to one, including
the departure from five. The actual count equals the Syracuse count
from the odd part. Each ordinary odd step increases the logarithm by
at most two, so the ordinary step count is at most $\log t$ plus
three times the actual number of odd departures. Finally
$$
 70500+.416r=122364.384<.861\cdot149300<.861\log t.
$$

For $\log N\ge C+3815+399922=551173$ we have $N\ge2^{399922}t$
for every selected lift. Use the [timed input](inputs.md) from [at_level](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Tree/Range.lean), [Offers](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/Offers.lean)
and [VisitPack.count](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Tree/Union.lean). The sets counted are disjoint by
incomparability and give $A(N)\ge N2^{-266}\sum_t1/t$. By (4),
$1.58496<\theta<1.585$ and $\log30<4.907$, the exponent costs at most
$$
 C-1.58496R+.055\cdot1.585n+72+4.907+266
 =140988.977695<140989.
$$
At smaller $N$ the [direct tree count](band.md) already
gives the bound with exponent $65536$ through $\log N=769037$.

For the natural density use the [earlier limiting estimate](limit.md)
$\rho\ge2^{-72}\sum_t1/t$ in place of the finite count. Its
[hypothesis on the fine residues](inputs.md) is the late forecast,
assumed here for the same score threshold. This reduces the
exponent cost by 194 to $140794.977695<140795$.
