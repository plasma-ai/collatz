---
name: research/record_depth_duality/gap_survival
desc: |
  The open logarithmic survival supplier for coefficient-three native gap maps, its conditional restricted-depth bridge, and exact failures of local valuation charges.
tags: []
sources: []
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T18:57:20Z
---

# research/record_depth_duality/gap_survival

***

The explicit open supplier is
[[theory/models_computation/L7957_mechanical_gap_survival/_index|L7957]]:
there is a constant $C$ such that every positive integer gap $d$
surviving $k$ blocks of every phase of the critical mechanical driver
satisfies $k\le C\log_2(d+1)$. The driver at phase $t\in[1,2)$ is

$$
e_i=\lfloor\log_2(t3^i)\rfloor-\lfloor\log_2(t3^{i-1})\rfloor.
$$

Write its two symbols as $A$ and $B$. The gap dynamics are

$$
G_A(d)=2d/3\quad(3\mid d),\qquad
G_B(d)=\lfloor(4d+1)/3\rfloor.
$$

[[theory/models_computation/L7956_native_gap_duality/_index|L7956]]
proves these are the exact differences of two native inputs for either
sign at multiplier three. Survival is sufficient for translated pairs
to exist, with exactly $2^{b_0}$ lower-input classes modulo $3^q$;
$b_0$ counts the $B$ blocks entered with a gap divisible by three.
It also proves the complete endpoint autocorrelation formula after the
original two odd inverse steps. This is arithmetic structure of the
full guarded maps, without choosing a prescribed small endpoint.

A spacing estimate alone leaves a possible isolated endpoint near zero.
The conditional depth bridge uses two repeated driver windows on one
literal path instead. With $k=\lfloor C\log_2 y\rfloor+1$, more
than $2k$ blocks force two equal length-$k$ drivers among only $k+1$
possible factors. Their actual entrance difference satisfies
$0<d<y$ and survives $k$ blocks, contradicting the supplier. Thus
L7957 would yield logarithmic depth for this restricted family.
It is not asserted equivalent to that depth statement or strictly weaker
than boundedness. All-wide coverage and FAST remain separate gaps.

## Finite tests and controls

All 121 exact phase cells for 120-block drivers have been tested with
initial gaps $1\le d\le2048$. Every gap exits, with maximum survival
21; the original phase has maximum 12. The output values are not capped.
A maximizing example starts at $d=1247$ and phase $t=16/9$, survives
21 blocks, and reaches 2048. These are first tests, not asymptotic
estimates with a proved constant.

At the original phase $t=1$, the twelve-block native endpoint classes have nearest
plus pair $1677347,1680209$, endpoint gap 2862 and entrance gap 1272.
For five blocks the corresponding pair is $593,1079$, with gaps
486 and 216. These values and the cyclic correlation formula are checked
by the [[research/record_depth_duality/evidence/_index|finite evidence]].

At multiplier five, length-three native pairs $(2,3)$ and $(3,4)$
have the same input difference but output differences one and two.
Thus the same deterministic gap map is unavailable there. This
coefficient-three distinction is a backward-family fact; it does not
supply the required FAST exclusion. The minus-three control shares the
gap rule and retains its cycles.

## Exact gap maps and a failed local charge

The full map has $A$ correction zero and its divisibility guard. In
$B$, writing $d'=(4d-r)/3$, the corrections are $r\in\{-1,0,1\}$,
chosen respectively by the residues $d\equiv2,0,1\pmod3$.
Each driver has exactly $3^{\#B}$ native gap classes modulo $3^q$,
including zero: at each $A$ one ternary digit is fixed; at each $B$
all three are allowed. The full composition and phase advancement in
[[research/record_depth_duality/guarded_maps|the guarded-map construction]]
apply with these signed corrections. The required estimate separates
positive native inputs from zero. It cannot discard the zero class or
replace the different corrections by their mean.

For any odd integer $h\ge1$ set

$$
d_h=(3^{h+1}-1)/4.
$$

Then $v_3(d_h)=0$ while $G_B(d_h)=3^h$. At phase $t=3/2$ the
first driver symbol is $B$. During the next $h$ blocks every $A$
guard passes and every $B$ correction is zero; after $j$ such blocks

$$
d=2^{e_2+\cdots+e_{j+1}}3^{h-j}.
$$

Thus the valuation gains $h$ in one native step while the logarithmic
size change at that step is bounded. No positive multiple of $v_3$
added to log size has a uniformly bounded local upper reset drift.
The following homogeneous stretch also defeats a fixed positive charge
per block using only normalized real size. These examples are compatible
with L7957, since $\log d_h$ is of order $h$.

## Bounded case and remaining quantitative link

[[theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/_index|L7959]]
excludes infinite bounded positive gap trajectories. It gives finite
confinement time $T(M)$ for every $M$, with no asymptotic rate.
[[theory/models_computation/L7960_gap_residues_and_visit_bound/_index|L7960]]
proves the signed residue formula and a conditional bound in terms of
visits to each integer on one trajectory. A polylogarithmic visit bound
would exclude unbounded survivors too, but would still be weaker than
L7957's logarithmic bound.

[[research/record_depth_duality/gap_returns|The return analysis]] keeps the
phase-fibre quantifier obstruction, complete short-return tests and the
open no-$AA$ cycle exclusion. That exclusion would bound visit multiplicity
by four. Every correction and the original integer gap remain in the
construction. Extending it to arbitrary bounded pure-height drivers fails
by [[theory/models_computation/L7961_wide_strip_gap_survivor/_index|L7961]].
All-wide coverage and FAST are still independent missing inputs.
