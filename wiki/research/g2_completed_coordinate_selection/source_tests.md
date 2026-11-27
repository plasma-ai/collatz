---
name: research/g2_completed_coordinate_selection/source_tests
title: Exact source-conditioned repairs and their failure points
desc: Finite cone, bank, source-shadow and late-pullback tests preserve the unchanged original, terminal term and complete cycle certificates while isolating the permanent-source gap.
tags: []
sources: []
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:45:00Z
---

# Exact source-conditioned repairs and their failure points

These are finite tests of
[[research/g2_completed_coordinate_selection/_index|the completed-coordinate
sketch]]. They decide proposed finite implications, not a statement
conditioned on a permanent least divergent H2 source.
All results below are author-recorded and rerunnable from the
[[research/g2_completed_coordinate_selection/evidence/_index|local evidence]].

## Terminal amplification before source descent

The prescribed originals are 27,
$59718906902231428199135911$, 7, 263259, 247131, 10459, 77671,
94959, 673539, 13302178496118787, 23880117755314179,
22290340812423163, and 43687. Test $m=(n-c)/2$ for $c=1,3,5$
and each fixed prospective $d=-2,-1,0,1,2$. Every candidate is a
literal positive integer with price $n-m>0$. The 195 combinations
retain all intermediate parities, multipliers and clocks, with
horizons at each original's first descent and first repeated state.

At $n=27,c=1,t=0,U=59$, the exact finite signed and terminal
terms are

$$
S=-7562012148716309315584/150094635296999121,\qquad E=-S.
$$

The terminal amplification is
$576460752303423488/22876792454961$.
Clock 59 is the source's first descent, with $(x,y)=(23,1)$;
the minimum-compatible interval ends before it.
For the large original at its first-descent clock 149, the
offset-one terminal amplification is about $3.91\cdot10^8$.
These finite quantities are not two divergent completions.

## Three failed selection repairs

First try to keep the raw $b$ coordinate within one unit of its
initial value until either original first descends. For $(n,m)=(27,11)$
the words through clock 2 are 11/11 and
$(x_2,y_2)=(62,26)$. Counts agree, but $b_0=-2$ and $b_2=-9/2$.
The signed sum to clock 2 is zero, and its terminal term is $-2$.
The originals first descend at 59 and 5, respectively.
Homogeneous amplification defeats this raw cone.

Normalize by $P_m$ and try instead to preserve
$\Delta=L_m-L_n/2\le0$ for the offset-one candidate.
Both $(7,3)$ and
$(59718906902231428199135911,29859453451115714099567955)$
have words 111/110 through clock 3, with $\Delta_0=0$ and
$\Delta_3=4/9$. Their first descents are 7/4 and 149/4.
The unmatched even deposit defeats this sign cone before either
descent; first entrance on one path provides no cross-path injection.

Use a finite bracket or bank instead. At $n=27,U=3$, the candidates
$m=11,12,13$ have $\Delta_U=-16/9,16/9,16/9$.
The adjacent sign change skips zero. Moreover every integer
$1\le m<27$ has repeated by clock 17, last for $m=25$.
At that clock the source is 350 and has never been below 27;
its complete initial envelope is 9 and its first descent is at 59.
Thus a finite source floor and even a complete shallow envelope
do not preserve a nonrepeating smaller bank.

A legitimate compactness consumer remains conditional. Fix $a_0$ and
$K_0=a_0\Lambda(n)+1$, and let $B_U$ consist of integers $m<n$
with no repeat through $U$ and $L_m(s)\le K_0$ for $s\le U$.
These are nested finite sets. Nonemptiness for every $U$ would
give one fixed surviving $m$ with bounded completion, hence
divergence. Source H2 supplies neither that nonemptiness nor the
subsequent exact matching equation. The convergent 27 example
refutes a finite replacement, not this stronger conditional input.

## Source-shadow restriction and the unchanged price

[[theory/g2_divergence/L11828_source_shadow_and_price/_index|L11828]]
retains an actual return $x=2y+c$ and its shadow $c-2$ through
$r+1$ clocks, where $r=v_2(y+1)$. The 75 checked shadow windows
record whether the entire window precedes the first source descent.
No floor is extended across that boundary.

At offset five and $r\ge3$, the fourth source step is
$(9x+5)/16<x$. A genuine future minimum therefore permits only
$r\le2$. At later returns, however, the original floor permits a
larger current height. For $r\ge4$, it requires
$x\ge3+(32/9)(4/3)^{\lfloor(r-4)/2\rfloor}(n-1)$,
rather than prohibiting every large run.

At 27 all three initial candidates 13,12,11 satisfy their entire
initial source-shadow floors. Their first repeats are at 8,8,11.
The stronger filter therefore does not repair finite bank survival.

A late local half-output must still be pulled below the unchanged
original. Keeping the entire actual past gives the exact L11828
pullback and forces $m\equiv n\pmod {2^t}$ if integral.
When $2^t\ge n$, no $0<m<n$ is possible.
Among full present-dominated clocks of envelope at most 9 before
source descent, there are 66 tested rows for 27 and 231 for the
large original; all 66 and 81, respectively, exceed this price
threshold, and none gives a paid integral original.

For example, at source 27 and clock 5,
$x=71$, $D=9$, $O=4$, $C=85$. Local half-outputs 35,34,33
pull back to $115/9$, $1003/81$, $971/81$.
The original palette already splits early: the first differing
parity clocks for offsets 1,3,5 are 1,0,4 at 27 and 2,0,1 at
the large original. The same-past obstruction does not dismiss
these non-prefix candidates; their subsequent futures remain uncontrolled.

## Pure-loop construction and acquisition test

The exact reconstructed pure loops have $(r,L)=(2,3),(26,51),(27,52),
(892,1815)$. Their finite ordinary lifts are:

| Original $n$ | $m=(n-5)/2$ | Loop | Full $D(n),D(m)$ | First source descent |
| --- | --- | --- | --- | --- |
| 27 | 11 | $(2,3)$ | $9,6$ | 59 |
| 13302178496118787 | 6651089248059391 | $(26,51)$ | $6,78$ | 4 |
| 23880117755314179 | 11940058877657087 | $(27,52)$ | $6,81$ | 4 |

All are convergent fixtures with exact cycle certificates. Their
next output states are 13, 7507850554948, and 20217179696593,
with runs 1,0,1. The large original has initial output run 1.
No $r=1$ pure loop exists, and $r=0$ is outside the pure language.
Thus no tested original has an acquired complete pure parse.
This does not refute coverage conditioned on permanent divergent
H2 minimumhood.

The positive all-clock-floor test repeats each of the four pure
loops with respectively 0,58,55,2362 copies of 110. Each period
expands, so its finite within-period multiplier minimum is a
positive all-clock floor. The exact full periodic output envelopes
have minima 3,0,0,0, as L11824 requires. These are formal tests,
without ordinary positive realizations.

For the distinction from boundary-only expansion, use the fixed
formal starts 27,11 and concatenate the $r=2$ loop with 11 paddings,
then the $r=26$ loop with 428 paddings, then begin the $r=892$ loop.
The first two boundaries are clocks 36 and 1371, each complete
block multiplier exceeds $9/8$, and both prescribed timing
remainders are 6. At clock 2263 the input multiplier is below
$2^{-120}$ and its finite completed coordinate exceeds $2^{121}$.
The exact signed and terminal terms from 1371 to 2263 add to $-2$.
At the second edge the later-run score is 58 and the rational
quantity $2^{2V}=P^2 2^{3r}/3^{2r}$ drops by a factor less than
one half.

These two edges disprove a specified all-clock floor 1 inferred
from expanding boundaries. They do not disprove the existence
of some positive floor on an infinite schedule. L11824 gives
the latter conclusion only conditionally on a complete schedule
whose output has eventually large envelope.

## Native controls and post-mortem

The finite paired identity uses native signed-three pairs
$(5,2),(17,7),(7,5)$ and positive-five pairs
$(13,5),(17,8),(5,2)$, each with repeated-state guards.
The source-shadow test adds signed-three $(5,1)$: its output
has an infinite odd run while the source follows its minimum
cycle $5,7,10$. Positive-five $(13,5)$ has run 4 and shadow
$7/3$. Neither permits an unqualified positive-three contraction.

The source shadow prices an internal contraction, but a local
price bound does not determine an independent candidate's full
parity sequence. Keeping every internal multiplier repairs the
pure-loop envelope link. It does not acquire a complete language
from arbitrary H2, and shifting to a later checkpoint does not
automatically retain original payment. The exact remaining
input is a permanent-source acquisition theorem, not a larger
finite search or an unsigned tail estimate.
