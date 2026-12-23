---
name: theory/g1_tower/L14489_sharp_twin_anchor_cost/_proof
desc: |
  The second date forces a deep arrival before the next
  anchor. A prescribed parity prefix ending in a long odd
  run attains the resulting integer upper bound.
tags: []
sources: []
created: 2026-12-23T04:53:14Z
updated: 2026-12-23T04:53:14Z
---

# theory/g1_tower/L14489_sharp_twin_anchor_cost/_proof

***

We prove [[theory/g1_tower/L14489_sharp_twin_anchor_cost/_index|L14489]]
directly from the reflected shortcut rule.

## Upper bound

Let $d=v(x_s)\ge2$. At an odd step $x-1$ is multiplied
by $3/2$, so the depth drops by one and $\Phi$ strictly
decreases since $(3/2)^{24}<2^{15}$. Thus $q\ge s+d+1$.
The odd date $s+1$ cannot meet the score condition,
as it precedes or equals the cutoff and has smaller
potential than the anchor $s$.

A later odd score must therefore exceed
$3d-2s-5$. This is impossible within the initial run
or from $q$ onwards by the score condition at $q$. Indeed,
$3(d-D)-2q\le d-3D-2s-2<3d-2s-5$ since $q\ge s+d+1$
and $2d+3D>3$.
The first such witness after the run follows an even
departure, since scores decrease along odd runs.
At its date $k\ge s+d+1$ the depth satisfies
$3v(x_k)>5d-3$. Thus $3A\ge5d-2\ge5D+3$.

Write $E$ for the even count and $F$ for the number of
arrivals of depth one from even departures.
Depth balance gives $O=D+A+F$, and $E\ge1+F$.
The anchor comparison gives
$$
 0\le\log_2(\Phi(x_q)/\Phi(x_s))
 <24((\log_2 3-1)O-E)-15D\le24A+9D-24-bO.
$$
Substitute $D\le3(A-1)/5$ for the last bound of the card.

## Attainment

Fix $5D+3\le3A\le5D+7$, set $d=D+1$, and put
$O=\lfloor(24A+9D-24)/b\rfloor$, $F=O-D-A$.
The quotient is irrational. Also $b<10$ by $4^{12}<2^5 3^{12}$,
so $10F>14A-D-34>0$. Prescribe the parity word
$$
 1^d\,0\,1^A\,(01)^{F-1}\,0\quad (10)^{3m}\,1^{4m+1}.
$$
Let $q$ start the second part, and $p=q+6m$ start the
last run, with $m\ge1$ to be chosen.

For any fixed such word with $h$ ones choose terminal
value $5\cdot2^k$. Reversing a zero doubles the value,
and reversing a one maps $z$ to $(2z+1)/3$.
Each reversed one fixes one further ternary digit of the
terminal value, since the numerator after $j$ reversed
ones has odd-step denominator $3^j$ and leading
coefficient a power of two. The first constraint is
$z\equiv1\bmod3$. Thus the required class modulo $3^h$
is a unit. Powers of two run through all such classes
since $v_3(4^{3^a}-1)=a+1$ by induction by cubing.
Thus four has order $3^{h-1}$, and two has even order
since it is $-1$ modulo three. Its order is $2\cdot3^{h-1}$.
Arbitrarily large $k\ge1$ work, so the terminal value is
even and the final odd run has the stated length.
The inverse steps give the
prescribed parities and positive values. The terminal
value halves to five, and all sites of the fixed word
tend to infinity with $k$ along these lifts.

Depths at the beginnings of runs equal their lengths.
The score at zero dominates the run starting at $d+1$
since $3A\le5d+2$. That run's initial score beats the
one at date one since $3A\ge5d-2$. Hence none of the
other odd dates of the first run meets the score test.
The scores at $q$ and $p$ agree since
$3(4m+1)-12m=3$. They dominate all later odd scores,
including those on the cycle $5,7,10$ of depths at most
two for its odd sites. All odd scores between them
are smaller. This also verifies the score test at zero.

For the fixed word, ratios of values tend to the products
of the step multipliers as $k$ grows. Consequently
$\log_2(\Phi(x_q)/\Phi(x_0))$ tends to
$24A+9D-24-bO>0$. From $q$ to $p$ the corresponding
limit is $(60-3b)m$, tending to infinity with $m$.
First choose $m$ so the limiting potential at $p$ relative
to date zero exceeds all such limits through $q$.
Then choose $k$ sufficiently large. Between $q$ and $p$
the depth-one sites decrease in value. From $p$ the
odd run decreases in potential and the later cycle
has bounded potential. Thus $p$ is the cutoff.
From $d+1$ through $q$ the potential strictly decreases
on odd sites by the odd-run rule and the multiplier
below $3/4$ between consecutive runs separated by one
zero when leaving depth one. Hence the anchors are
exactly $0,q,p$. The first stretch has the required
counts with just one deep arrival.

Finally $A/D\to5/3$ and the formula for $O$ gives
$A/O\to40(2-\log_2 3)/49$.
For $D\ge4$ we have $170O>17(24A+9D-34)>410A$
by $3A\le5D+7$. At $D=3$ take $A=7$, $O=17$.
