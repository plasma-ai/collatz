---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_proof
title: "From the failure bound to the two counts"
desc: |
  First crossings supply incomparable receivers with a large reciprocal
  sum. A timed count and a harmonic count use that sum in different ways.
tags: []
sources: []
created: 2026-12-20T04:11:06Z
updated: 2026-12-22T16:11:01Z
---

# From the failure bound to the two counts

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [hypotheses for L14009](inputs.md). Write $\log=\log_2$,
$\theta=\log 3$ and let $T$ be the shortcut map. The two counts
share a single set of receivers. The [sweep](sweep.md) bounds
the number of failing residues and the [tree](tree.md) limits
the mass each can carry. No independence between them is needed.

## Which proof to follow

All six proofs use the [direct count](band.md) for small scales
and the [harmonic comparison](limit.md) for the natural density.
For large scales the proofs use the following bounds.

| Input set | Opening | Tree | Density exponent | Timed exponent |
| --- | --- | --- | ---: | ---: |
| [Starting deficits](continuation.md) and [pack at level 135000](terminal.md) | [Adaptive sweeps](adaptive.md) | [Height cap 18632](adaptive.md) | 25908 | 26102 |
| [Two tests per precision](eighteen.md) and [shorter pack](deadline.md) for timing | [Eighteen classes](eighteen.md) | [Height at most 9000](segments.md) | 42608 | 42802 |
| [Six precisions](receivers.md) and [shorter pack](deadline.md) for timing | [Six-state comparison](six.md) | [Height at most 9000](segments.md) | 48938 | 49132 |
| [Six precisions](receivers.md) | [Variance tests](variance.md) | [Sum over segments](segments.md) | 97425 | 97619 |
| Full score set | [Five doublings](opening.md) | [Paired branches](paired.md) | 140795 | 140989 |
| Selected extensions | [Five odd inversions](sweep.md) | [Individual branches](tree.md) | 164039 | 164233 |

For the adaptive row, the [binary likelihood inequalities](comparison.md)
bound the conditional divergence after two sweeps by $45.3792785124$.
The [continuation test](adaptive.md) has mean exponent greater than
$45.48381$. Their difference supplies a positive moment even after
allowing for the random number of available trits. Hölder's inequality
then gives a reciprocal sum greater than $2^{-25836}$. The limiting
and timed counts cost another 72 and 266 bits respectively.

For the two-test row, use the [native preparation](native.md)
and [456-trit preparation](coarse.md) at threshold $4.352$ on
the [revised calendar](early.md). The [eighteen-class comparison](eighteen.md)
uses a [common bound on discarded openings](discard.md).
At 4091 trits and 44795 shortcuts the deficit is at least
$27444615/65536$ bits. The reciprocal sum costs less than
$42535.635565$ bits. Add 72 bits for density or 266 for timing.

For the six-state row, the [tilted variance test](tilted.md) adds
a third starting table to the two in the variance row. The
[six-state comparison](six.md) gives $27767429/65536$ bits
of failure deficit at 4149 trits and 51212 shortcuts. This
exceeds $423.689075$, enough for the shorter height range.
The reciprocal sum exceeds $2^{-48865.764035}$. The timed
clause uses the pack with $2D-B\le26119$ and the [new deadline
calculation](deadline.md). The limiting clause uses the same
central mass hypothesis as in the variance row.

For the variance row, use the [six score and counting hypotheses](receivers.md).
At each precision the [variance tests](growth.md) apply first
to a fixed address and then to 600-trit classes. The [quantile
argument](quantiles.md) and the nested sets give two lists of
starting bounds. The [integer lift](lift.md) preserves unused bits,
allowing [both output digits](digits.md) on the same row and
a single loss at the cutoff. The [full calculation](variance.md)
gives $43387383/65536$ bits at $(6860,103757)$. It needs
$662.0205$ bits for the [tree estimate](segments.md).

The retained crossings have mass greater than $1/12$.
Different receiver precisions change the number of odd inversions
from 4460 to 4630. The reciprocal sum uses the smaller count and
the deadline uses the larger. All lifts have duration 103757, so
incomparability is preserved. The reciprocal sum exceeds
$2^{-97352.2689}$. Add 72 bits in the limit or 266 for the timed
count.

For the full score set, start with the [nested sets](nested.md).
The [calculation from the opening through the count](opening.md)
uses the row transport in [the original sweep](sweep.md), with
[averaged profiles](averaged.md), a [single cutoff loss](tangent.md)
and [three windows](windows.md) including a [restricted summand](near.md).
It gives a deficit of $690.953125$ bits at $(7073,147436)$.
The [paired tree](paired.md) leaves more than $1/20$ of its
mass on usable crossings. Equation (4) of [the calculation](opening.md)
then bounds the reciprocal sum from below by $2^{-140722.977695}$.
The timing and limiting costs are respectively 266 and 72 bits.

The rest of this page proves the selected-extension row. It uses the fine
ledger directly and needs none of the extra nested-set estimates.

## How much mass survives

Take $n=7108$, $R=n-2400=4708$, $Q=3^n$, $C=170686$,
$\alpha=.94125$, and $H=\log(24Q)$. We have $10400<H<12000$.
By the [depth-20 argument](tree.md), stop the inverse
tree from five at its first $u\ge24Q$. The distinct, incomparable
crossings satisfy $24Q\le u<96Q$ and $u\equiv2\bmod3$.
There is more than $1/20$ of the original unit mass on crossings with
$$
      m_u\le 2^{75}u^{-\alpha},\qquad J(u)\le10H
$$
where $J(u)$ counts secondary edges. By [the sweep, equation (9)](sweep.md) we have
$$
  X(n,C)-(1-\alpha)\log Q
       >739.9046630859375-.05875\cdot1.585\cdot7108
       >78.016 .
$$

For each fixed residue $v\in[Q]$ write $u=v+kQ$, $24\le k<96$.
At each completed return to digit two in the first four forward
shortcuts, after $i$ shortcuts of which $j$ are odd, the value is
below $24Q$ and at least $3^j u/2^i$. Thus $k3^j<24\cdot2^i$.
The returns use parity strings $1,00,01$, ignoring a trailing
unmatched zero. They are determined through four steps by $u\bmod16$.
For each $v\bmod16$, [price.py](evidence/util/price.py) sums $k^{-15/16}$ rounded
up to millionths over the remaining candidates. The maximum is
$.416702<.418$, also an upper bound for the sum of $k^{-\alpha}$.

On digit two there are at most $(Q/3)2^{-X(n,C)}$ failing residues.
Multiplying their number by $.418\cdot2^{75}Q^{-\alpha}$
bounds the failed mass among the indicated crossings by less than
$.418/(3\cdot 8)$. More than $1/32$ of the original mass remains.
Choose one successful lift $t$ per surviving crossing.
A doubling multiplies by two and an integral odd inverse multiplies
by at least one half and at most $2/3$, since its input is at least
two. Thus each satisfies
$T^C t=u$, $t\bmod3^{2400}\in F$, and
$$
               2^{C-2R}u\le t\le 2^C3^{-R}u.
$$
They are nonperiodic and incomparable since applying $T^C$ would
give periodic or comparable crossings. In particular no trajectory can hit two of the lifts.
For retained $u$, the mass bound gives
$1/u\ge m_u(96Q)^{\alpha-1}2^{-75}$. By the retained mass and
$96^{1-\alpha}<2$,
$$
 \sum_t 1/t
 \ge 2^{-C}3^R\sum_{u\ \rm retained}1/u
 >2^{-C}3^R Q^{\alpha-1}2^{-81}.                           \tag{10}
$$

## From the reciprocal sum to the counts

Each $t$ visits one with at most $r=R+120000+1$ odd departures,
including the departure from five. The actual number of odd
departures is also the Syracuse count from the odd part. There
are at most $\log t$ plus twice the actual number of odd departures
halvings, since an ordinary odd step multiplies by at most four.
Moreover $70500+.416r<.861(C-2R)<.861\log t$. This checks
[the timed hypothesis](inputs.md). We have $\log t<C+3811$ since $96\cdot3^{2400}<2^{3811}$.

For $\log N\ge C+3811+399922=574419$, each $t$ has
$N\ge2^{399922}t$. By [the visit pack and count hypotheses](inputs.md),
these lifts give disjoint sets of at
least $N2^{-266}/t$ odd starts each, in the required interval with
both deadlines. For smaller $N$ the [direct count](band.md)
already gives $\lfloor N/2^{65536}\rfloor$ through $\log N=769037$.
Since $1.58496<\theta<1.585$, the cost using (10) is bounded by
$$
     C-1.58496R+.05875\cdot1.585n+81+266
          =164232.896395<164233 .
$$
For the [limiting count](limit.md), use $2^{-72}\sum_t1/t$ instead.
This reduces the cost by 194 to $164038.896395<164039$.
