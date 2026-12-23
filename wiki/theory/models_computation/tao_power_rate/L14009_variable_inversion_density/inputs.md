---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/inputs
title: "Inputs from the binary inverse tree"
desc: |
  Each proof uses the same set for its lift and its counting input.
  Each timed estimate specifies its clock level and discrepancy.
tags: []
sources: []
created: 2026-12-20T04:11:06Z
updated: 2026-12-22T20:57:32Z
---

# Inputs from the binary inverse tree

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

The six versions of L14009 use binary logarithms and the shortcut
$T$ which halves even inputs and sends odd inputs to $(3x+1)/2$.
The finite replay does not rebuild Rahil Banthia's external proofs.

For exponents **25908 and 26102** use the [starting table and
transfer hypotheses](continuation.md) and the [binary likelihood
inequalities](comparison.md). The common set $F$ consists of all
2400-trit extensions of accepted classes in that calculation. Use
the central mass and prefix shape below for the limiting clause.
In particular the interval beginning at $59/64$ is an independent
hypothesis on this family. The [shifted strip](continuation.md)
beginning at $a_*$ is disjoint from it.
For the timed clause use the [pack with discrepancy 13119](terminal.md)
whenever $N\ge 2^{135002}t$. Both hypotheses apply to every
$t\ge1024$ in the indicated classes.

For exponents **42608 and 42802** take $F$ to be all 2400-trit
extensions accepted at any of the [six precisions](receivers.md)
by either [test at threshold 4.352](eighteen.md). Use the stated
moments for each test, with the common expansion, correction
and support estimates. Apply the limiting input below to this
union for density. For timing apply the [shorter visit pack](deadline.md)
to the same union. The [calendar calculation](early.md) uses
different windows at dates one and two from the calculation at
$4.755$. Neither forecast is inferred by lowering the threshold
in the other.

For exponents **48938 and 49132** use the [six receiver
hypotheses](receivers.md) and the translated cube inequality.
The limiting input below stays the same. For the timed count
replace the two timed inputs below by the [shorter visit pack](deadline.md)
with $2D-B\le26119$. The deadline calculation is then local.

For exponents **97425 and 97619** use the [six receiver hypotheses](receivers.md)
and the translated cube and applicable counting statements below.
Take $F$ to be the union of all 2400-trit extensions of the accepted
residues. The four variance tests construct their own starting bounds.

The next section specifies the alternative inputs for the two
earlier versions. Both of those versions use the shifted fine cells.

## A common set of residues

Use **one** set $F$ of residues modulo $3^{2400}$ in the ledger
and in both counting hypotheses. For the timed clause alone omit
the last hypothesis. For the limiting clause alone omit the timed
hypothesis. Only positive representatives are used.

### Selected extensions for exponents 164039 and 164233

Here $F$ consists of the successful extensions of the
[common 600-trit family](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectApply.lean).
The selection has at least $.0138\cdot3^{559}$ classes in a
specified 41-trit class. In each selected class at most
$3^{1800}/512$ extensions fail. Choose the coarse inverse word
before varying the remaining 1800 trits. Its high-coordinate map
is an affine permutation, so the same loss applies. Once the lift
is fixed no uniformity of its higher digits is available. The
[representative identity](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/Offers.lean) and
[forecast](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastCertified.lean) with the inputs of
[FinishGain](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Main/FinishGain.lean) are the source of the two
pointwise hypotheses below.

### Full score set for exponents 140795 and 140989

Now enlarge $F$ to **all** extensions at address
$23967703934892055739\bmod 3^{41}$ scoring at least $5.765$.
Use one fixed preparation and weights. Assume inclusion of the
successful selected extensions, so all the fine cell bounds below
remain valid. Require the timed and central mass inputs for the
enlarged set, as appropriate. This is where the pointwise form of
[`BothForecasts`](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/Offers.lean) matters.

In addition assume the [numerical hypotheses for the nested sets](nested.md).
These are the four score estimates in the decomposition of $S$,
the 114-mark support and its counting bound on the common address,
and the failure and success laws with the stated profiles and mesh
for each $G_b$. The [integer replay](evidence/util/nested.py) uses
these laws to compute new cells. No assumption about the distribution
of the high digits of the eventual tree crossings enters the count.

### Fine cells for the two earlier proofs

Read each line of [the retained table](evidence/assets/cells.txt)
as $k$ followed by pairs $a,x$. Put
$$
 n=2436+13k,\qquad C=187k-276+107a .
$$
For **each** digit $i=1,2$, assume that at most
$3^{n-1}2^{-x/65536}$ residues modulo $3^n$ with digit $i$ fail
to have an inverse word of length $C$ with $n-2400$ odd inversions
ending in $F$. The [inverse word identity](headers.md) makes the
condition independent of the positive representative.

The entries come from `claimsf` in the
[optimized ledger](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Lift/LiftOptimizedLedger.lean).
For each row the bottom 12 bits give the number of cells. Read
successive 40-bit fields above those bits, least significant first.
The low 12 bits of a field give $a$ and the rest give $x$.
Keep the rows with $n\le7564$ and cells with $C\le170686$.
The recurrence only increases either coordinate, so no other
cell can enter it.

**Why the clocks are shifted.** The numerical positions in the
[joint calculation](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Lift/LiftOptimizedJoint.lean) are used with
a saving of 276 shortcuts. The earlier [header seed](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderBandSeed.lean)
at 114 odd inversions needs 846 shortcuts for 90 units of
deficit, using $1040^{65536}2^{90}<1041^{65536}$.
This is $187\cdot6-276$. Transport the clock change through
[the four cases of `checkEntry`](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Lift/LiftReplay.lean).
Nonempty rows begin at $k=6$ and the earliest reference has $k=4$,
so shifted clocks stay positive. Inheritance uses $187\ge6\cdot13$,
enough for individual odd padding. Changes of precision in the
same row preserve the time order. For a mixed step of width flag
$w\in\{0,1\}$ the new clock is
$$
  187(k-1-w)-276+107(a-w)+187+294w=187k-276+107a.
$$
The differences used for lag and width are unchanged. Empty
references supply zero. This explains the shifted hypothesis
without attributing the shorter clock to the statement of `joint398`.

## Binary expansion and capacity

Assume the [translated cube bound used by `checked_cube`](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/BudgetPower.lean).
On residues modulo $2^m$, allow translations by
$\sum_{i=1}^k c_i 2^{b_i}$ for $0\le k\le r$ and
$0\le b_1<\cdots<b_k<m$, for fixed odd coefficients in that order.
An input set of relative size $p$ has image of relative size at
least the [binomial profile](headers.md) $F_r(p)$. A fixed common
translation leaves the conclusion unchanged.

Assume also [`cap_repeated`](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/BudgetBlock.lean) for five
copies. On a finite cyclic group with a nonempty translation set
$S$ let $\mathcal C_S(V)$ be the maximum gain in entropy of an
output coupled to $V$ with displacement in $S$. Then
$\mathcal C_{5S}(V)\le5\mathcal C_S(V)$, with $5S$ a sumset.

The [restricted summand proof](near.md) also gives a type class
proof of subadditivity for any two translation sets. Iteration
recovers the five-copy inequality.

## Timed count

For $t\ge1024$ with residue in $F$ and $N\ge2^{399922}t$, use
[`at_level` and `Offers`](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Tree/Range.lean) to obtain a
[visit pack](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Main/Count.lean). In detail, the level is at
least 399920. The pack consists of distinct valid inverse words
ending in an odd source, with total weight at least $3/2^{266}$.
A word of length $B$ with $D$ odd inversions has weight
$w=3^D2^{-B}$ and offset $Y$ giving source $(t-Y)/w$.
Each word has $Y\le1$, $t<wN\le2.5t$ and $2D-B\le70499$.

Use [`VisitPack.count`](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Tree/Union.lean) with `Timed` as follows.
Suppose $t$ is nonperiodic, its odd part reaches one in $r$ Syracuse
steps, $t$ reaches one in at most $\log t+3r$ ordinary steps and
$70500+.416r\le.861\log t$. For $N\ge3t$ the pack then gives
at least $N2^{-266}/t$ distinct odd starts counted by $A(N)$
whose shortcut trajectories pass through $t$. These two pack
statements are the timed input. No bound for an entire tree with
a different clock is needed.

## Limiting count

For each such $t\ge1024$ in $F$ assume the shape and central mass
statements of [`LateInput`](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/LateInput.lean).
With the [gap notation](limit.md), there is a finite set $W$ of distinct
binary prefixes ending at the $p_0=211308591$st one, with
$|H_{p_0}-2p_0|\le1172892$ and offset in
$[59/64,59/64+2^{-67}+2^{-78}]$. After extending each prefix
by $q_0=38539885$ gaps, keep admissible words of total duration
between $2(p_0+q_0)-70380$ and $2(p_0+q_0)+170000$.
Count each extended word once. The sum of their weights multiplied
by $3\cdot2^{65}$ is at least $.004$. Only this central lower bound and the prefix shape are
used. The argument extending them to all large depths is local.
