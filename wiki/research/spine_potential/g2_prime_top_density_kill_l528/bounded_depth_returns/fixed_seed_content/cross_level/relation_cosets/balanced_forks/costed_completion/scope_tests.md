---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/scope_tests
title: Repairs and controls for charged completion
desc: |
  Zero-row and distinct-bank gains, a failed pure-three index inference, and finite rise-phase controls delimit the moving-history obligation without closing it.
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Repairs and controls for charged completion

All numerical optima below are exact finite computations in the
[retained evidence](evidence/_index.md). They do not assert infinite
occurrence. Every mixture keeps the full original rows before dividing
its complete numerical content.

## A genuine zero row repairs the two-row cost obstruction

For source $704$, depth $1$ and starts $(13,22,46)$, add
$K=5887061188981281(1,-704)$ to the two failure rows. Its exact
kernel multiplier falls from $13051712542780163277$ in absolute value
to $4782969=3^{14}$, an index reduction by $2728788863733$.
This identity alone makes no cost claim. The charged mixtures do:

| Weights on $(F,G,K)$ | Cost | Primitive pair | Primitive value |
| --- | ---: | --- | --- |
| $(13,-2,-7)$ | 22 | $(4192479,1284800)$ | $11\cdot2^{28}$ |
| $(38,4,9)$ | 51 | $(204853720644603,-101831257944640)$ | $2^{57}$ |
| $(54,4,-7)$ | 65 | $(3275010783074691,235417929111488)$ | $2^{61}$ |

The cost-$51$ and cost-$65$ full contents are $778977$ and $129033$.
Complete enumeration through $65$ proves the first pure-power budget is
$51$, also the first budget with $Q>704/3$. The cost-$65$ optimum is
approximately $656.8551$. These improve the exact two-row thresholds
in [the two-row analysis](two_row.md).

The pure-power index inference fails: source $28$, depth $2$, starts
$(26,42,59)$ leaves kernel multiplier $52301766015=5\cdot3^{21}$;
source $4092$, depth $1$, starts $(0,9,53)$ leaves $63$. Both are
actual convergent banks. A favorable index is not itself a bound on a
least useful representative.

For source $28$, depth $1$, starts $(20,43,60)$, weights $(1,-2,1)$
at cost $4$ give primitive pair $(-4997735468361,-800895241220)$,
full content $2972712960$, value $-2^{47}$ and ratio about $24.2708$.
Its completion is zero. In contrast the two displayed source-$704$
pure powers have completion $59$, equal to their required modulus.
[[theory/g2_divergence/L4319_odd_completion_cost/_index|L4319]]
explains why these are different cases with different coefficient costs.

## Distinct banks pass a finite improvement test

On source $704$ use bank 1 with depth $1$, starts $(13,22,46)$,
and bank 2 with depth $2$, starts $(12,37,41)$. On raw rows
$(F_1,F_2,K_1,K_2)$, weights $(2,-17,-1,2)$ have cost $22$ and give

$$
f=(799321239531,227800791488),\qquad f(704)=2^{49},\qquad
Q=\frac{562949953421312}{1027122031019}\simeq548.0848.
$$

This is the optimum of the complete budget-$24$ four-row enumeration.
At that budget, the two individual three-row banks, each also allowed
its own second failure, have optima about $49.0089$ and $377.2045$.
The gain therefore requires more than switching to the better bank.
The first pure-power form of the four-row family has cost $3$ but a
small ratio; the first ratio above $z/3$ at cost $15$ uses bank 2 alone.
Those facts are not credited as distinct-bank height gains.

On source $18014398509482688=704+2\cdot2^{53}$ both banks remain
globally pd. Their four-row family has no pure-power output through
budget $24$ and has best ratio about $44.3368$. Pairing bank 1 instead
with depth-$2$ starts $(21,37,41)$ or depth-$3$ starts $(2,30,36)$
also gives no pure-power output at that budget. Depth-$2$ starts
$(12,21,45)$ merely pad bank 1 and have identical exits and rows.

Different alpha factors can help a real finite bank. The larger lift
prevents a uniform-advantage inference. The next input must use joint
consistency of cofinal banks on one divergent history, with all original
heights and coefficient costs. The tested mechanism lies outside the
single-alpha restriction but does not yet supply that implication.

## Exact failures of proposed shortcuts

For any raw row $F$ of nonzero value $e$, with content $g$, the consumer
can be written as the identity

$$
Q=z\,\frac{\operatorname{odd}(g)}{\operatorname{odd}(e)}
       \frac{|e|}{z\|F\|_1}\le z.
$$

It does not imply that all content suppliers fail. It is the contradiction
consumer if a supplier is proved on the hypothetical divergent class.
Likewise, if $e_i=Ea_i$, $\gcd(a_1,a_2)=1$, the first primitive zero
of the two-row evaluation costs $|a_1|+|a_2|$. A naive pigeonhole scale
before that zero obeys

$$
\frac{2^{v_2(E)}(|a_1|+|a_2|)}
 {\max(\|F_1\|_1,\|F_2\|_1)}
\le\frac{2z}{\operatorname{odd}(E)}.
$$

This bounds that proposed scale, not the ratios of mixtures after their
full special content is removed. Discarding odd classes is the missing step.

The finite rise-phase comparison uses convergent sources
$28,704,4092,837800,63728128,670617280,9780657631$, their first maximum
times, depths $0$ through $3$ and the first $80$ starts at each depth.
Both failures must precede the maximum; sampled exits and the last failure
must satisfy $3^{O_t}\ge2^t$. Only sources $704$ and $9780657631$
have eligible banks, respectively $2$ and $1520$. Quinary source $22$
uses horizon $3000$; Bernoulli controls use frequencies $2/3,3/4$,
lengths $300,600$ and seed $4306$, with exact positive finite realizers.
These overlapping selected samples isolate no uniform content distinction.
They prove neither its absence nor any infinite property of a control orbit.
A wider statistical census does not address the exact same-history gap.

For $p=5$, retain $z=3x+1\equiv1\pmod3$, the multiplier $5/2$
and the shifted first-failure precision. The parameterized stage commutator
is $-(p-2)2^{2D+2}p^{4D+6}$, so its extra odd factor at $p=5$ is
three. The ternary word $10$ contracts by $3/4$, while the quinary word
expands by $5/4$. A finite observed growth rate does not replace ternary
local prefix bounds. Quinary conditional transport would additionally
require divergence, $3d_t-2t\to-\infty$, and H2, none established
by a finite horizon. The signed cycle keeps its zero form $Z-4$ outside
the nonzero consumer. No universal barrier follows from these controls.
