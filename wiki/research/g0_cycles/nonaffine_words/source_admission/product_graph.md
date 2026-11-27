---
name: research/g0_cycles/nonaffine_words/source_admission/product_graph
desc: "A finite source-relative product graph has a literal inverse and conditional height descent, with closure and primitive period open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/source_admission/product_graph

***

This is a tested repair of the
[[theory/g0_cycles/L11648_bounded_offset_product_code/_index|bounded-offset equal-clock obstruction]].
It changes the hypotheses: offsets grow with the actual source phase,
and the two factor clocks need not equal the two source clocks. No
coverage theorem or ordinary countercycle is claimed.

## Source-derived graph and conditional consumer

For an actual positive ordinary source x_i of primitive odd period K,
fix theta in {1/3,2/3}. At each source phase take every unordered odd
integer pair a,b>=3 such that

    |x_i-ab|<=theta*x_i.

A state is (i,a,b,c=x_i-ab). Its only possible successor is

    (i+2,T_1(a),T_1(b),x_(i+2)-T_1(a)T_1(b)),

provided the factors remain at least 3 and the next offset satisfies
the same guard. Sort the pair for state lookup, while retaining ordered
factor trajectories when examining a closed walk. The graph is finite:
(1-theta)x_i<=ab<=(1+theta)x_i gives an exact finite pair enumeration.
It is entirely source-derived; no target cycle is imported from a bank.
An optional additional guard requires u+v=e_i+e_(i+1). Dropping it
leaves every actual source and factor edge unchanged.

A graph cycle supplies positive integer unit-forcing factor cycles.
The inverse x_i=ab+c and the retained first source letter recover both
source edges. Each factor obeys

    a,b <= (1+theta)x_i/3 <= 5x_i/9 < x_i.

Thus both maxima are below the original source maximum, and both
cycles are nontrivial. This is a proved conditional consumer.

**[Open period input.]** A graph cycle of length ell gives component
period at most 2ell, since an unordered pair can close after swapping.
The phase index advances by two modulo the actual K, so ell may be
larger than K/gcd(K,2). If a component's actual primitive period is
at most K, its rank (period,maximum) is smaller than the source rank.
The height bound alone does not certify that condition. Multiple laps
or doubling an odd source do not pay for a rank decrease.

**[Open coverage input.]** No argument forces a graph cycle, let alone
one with the required primitive period, from the full ordinary source
fixed-point equations. Local states, finite graph size and many edges
do not imply a cycle: all paths may leave the retained domain. On a
least hypothetical nontrivial ordinary source, the joint supplier would
contradict leastness. L526 makes that domain empty, so this formulation
is not a strictly weaker keystone.

## Exact inverse when clocks differ

Write X=x_i, Z=x_(i+2), S=e+f, U=u+v, h=2^(U-S). Literal source
and factor rows give

    ab=X-c,
    3(a+b)=9(h-1)X+9c+h(3+2^e)-1-2^U c'.

The roots of the quadratic with this sum and product must pass the
actual valuation, integer, positivity and closing tests. At U=S this
reduces to the equal-clock equation. At U!=S the sum itself contains
X, so the rational discriminant obstruction for equal clocks cannot
be reused.

## Finite first tests

For theta=1/3 with equal clocks, all odd ordinary starts 3<=x<=4095
have 2223127 local states and 349829 admitted first rows. Of the 2047
starts, 1970 have a row and 77 do not. The longest surviving prefix has
eight rows and starts at (x,a,b,c)=(2847,39,55,702). Later offsets
include 1510 and 3292. Thus this test genuinely lies outside the
absolute bound 32; it eventually fails a clock guard.

For theta=2/3 without clock matching, all odd 3<=x<=1023 have
215673 local states and 68276 first edges, with 473 covered starts and
38 missing starts. The longest prefix again has eight rows, starting
at x=991. Neither finite prefix is a closed target.

Entire graphs on retained periodic controls give:

| Source | theta | Clock match | Vertices | Edges | Cycles |
| --- | --- | --- | ---: | ---: | ---: |
| 3x-1 through 5 | 2/3 | no | 1 | 0 | 0 |
| 3x-1 through 17 | 2/3 | no | 140 | 23 | 0 |
| 5x+1 through 13 | 2/3 | no | 56 | 3 | 0 |
| 5x+1 through 17 | 2/3 | no | 32 | 0 | 0 |
| Native 13, period 15 | 2/3 | no | 11107 | 3437 | 0 |
| Native 191, period 24 | 2/3 | no | 11680 | 953 | 0 |

Each control graph uses its own literal map and forcing. Both intermediate
repairs, theta=1/3 without clock matching and theta=2/3 with it, also
have no graph cycle on these controls. Negative unit controls fail the
positive-factor domain. An exclusion or supplier that transfers unchanged
to these controls would be false. These failures do not refute an
ordinary-only coverage assertion.

For the original rational word (1^12,2,3,7), the bounded inverse test
checks all 15 source phases, 2<=U<=24 and even c,c' in [-32,32]
with the theta=2/3 guard. Among 241132 quadratic constraints, forty
have rational discriminants, but all fail factor height; none is a
literal admitted row. A typical rejected factor is 1/3, which also
has an inadmissible conductor for a rational unit cycle.

There is an all-clock full-code rejection for this rational source.
Its minimum X=14455403/2428309 lies strictly between 5 and 6. The
relative guard permits no even integer c below -2. Therefore
ab=X-c<=X+2<8, contradicting a,b>=3. The graph phase step 2 visits
all 15 source phases, so any closed code would meet this empty phase.
This also excludes rational factors satisfying the same lower bound,
but is no integer ordinary-source counterexample.

## What can continue

The code has genuine literal integer rows, an exact inverse and a
conditional maximum decrease. The two missing facts are full closed-state
coverage and original primitive-period control. The complete ordinary
fixed-point equations, including both half cancellations where present,
have not yet supplied them. This is a live conditional construction
outside the proved small-offset obstruction, not an assumed bridge.

The guarded pair supplier in the
[[research/g0_cycles/nonaffine_words/source_admission/_index|whole-source sketch]]
also remains open. Neither route is blocked by a missing paper or an
unfinished finite computation. The next attack must force a useful
closed state or derive a source exclusion from ordinary admission; a
larger finite prefix count alone would not move that link.

All finite domains and witness trajectories are reconstructed by the
[[research/g0_cycles/nonaffine_words/source_admission/evidence/_index|source-admission evidence]].
The standing is author-recorded. No verification tier or solution of
L526 follows from these tests.
