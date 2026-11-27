---
name: research/g0_cycles/ternary_return_descent
title: Ternary return and the missing cycle descent
desc: >-
  A complete ternary return gives smaller integer coordinates, but
  every rational simulation with one formula per parity only changes
  phase. The missing step is an operation producing a different,
  smaller nontrivial positive cycle of the original map.
tags: []
sources: []
created: 2026-10-24T15:48:21Z
updated: 2026-10-24T16:07:02Z
---

# Ternary return and the missing cycle descent

[[research/g0_cycles/_index|..]]

***

**Target and standing.** The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
the absence of nontrivial positive shortcut cycles. The complete return
and rational-chart classification are proved at author tier 0 in
[[theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/_index|L1133]].
The orbit-changing operation needed for descent is unconstructed.

## Whole-target argument and exact gaps

Suppose a nontrivial positive $T$-cycle exists and choose one with least
possible maximum $M$. Every positive cycle meets the section $2$ modulo
$3$. On that section put $y=(n-2)/3$. L1133 proves that first return is

$$
S(y)=\begin{cases}
(3y+1)/2&y\text{ odd},\\
3y/4&y\equiv0\pmod4,\\
(y-2)/4&y\equiv2\pmod4.
\end{cases}
$$

The resulting cycle has positive integer coordinates at most
$(M-2)/3<M$. The fixed point $0$ corresponds to the original trivial
cycle. This completes the domain of the elementary coordinate in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/extraction_boundary|mixed-sign extraction argument]].

**[GAP 1: unsupported induction.]** These are states of $S$, whose even
branches and offsets differ from those of $T$. Minimality among
nontrivial $T$-cycles cannot be applied to an $S$-cycle. Numerical
shrinkage is a proved coordinate fact, not a new $T$-cycle.

**[GAP 2: exact failure of a single rational formula.]** Seek a
nonconstant rational $H$ mapping all sufficiently large integer inputs
to positive integers and simulating each $S$-step by a uniformly bounded
number of actual forward $T$-steps. The classification forces
$H(y)=3y+2$. It undoes the coordinate change.

**[GAP 3: exact failure of the parity-dependent repair.]** Allow
independent rational formulas $H_0,H_1$ on the two parity classes.
L1133 proves that their complete list is

$$
H_0\in\{(3y+2)/2,3y+2\},\qquad
H_1\in\{3y+2,(9y+7)/2\}.
$$

These four maps are phase choices $T^{\epsilon(y)}(3y+2)$.
They admit the step clocks
$\tau(y)+\epsilon(S(y))-\epsilon(y)$, where $\tau$ is the original
return time. Around a cycle the phase corrections telescope. Expanding
the intervening $T$-paths recovers the original cycle and its maximum
$M$. This traversal uses the displayed clocks. A lower maximum among
sampled values alone would omit states.

**[GAP 4: unknown operation.]** To finish this descent one needs an
operation producing a different nontrivial positive $T$-cycle with
smaller maximum, or another well-founded integer measure that strictly
decreases. The classified maps cannot do this. More residue formulas,
nonrational rules, unbounded clocks and rules only on cyclic inputs are
outside the theorem, but no concrete operation in those classes is
supplied here. Re-inducing changes the map again and requires a new
proof of a closed class and its inverse congruences.

If such an operation existed, minimality would give a contradiction and
prove L526. The assertion that $S$ has no positive cycle is exactly
equivalent to L526. The tools tested on this equivalent form are rational
functional equations, finite pole sets and coefficient comparison. They
exclude the specified global simulation, not positive cycles themselves.
A descent property stated only on hypothetical nontrivial cycles is
also vacuous if L526 holds; no counterexample to that conditional
property is claimed.

## Integrality and controls

Integer membership enters the section coordinate, its residue branches,
and the actual forward $T$-itineraries in the chart hypothesis. None of
these identities turns a rational closed orbit into an integer one.
With residues computed using odd denominators, the cycles
$(19,31,49,76,38)/5$ and $(23,37,58,29,46)/5$ induce respectively

$$
(3/5,7/5,13/5,22/5),\qquad (9/5,16/5,12/5)
$$

under $S$. The latter already has minimum greater than one. The
length-$73$ word used for the
[[theory/g0_cycles/L1105_far_cycle_spacing_counterexample/_index|far-spacing counterexample]]
induces $53$ return states with minimum
$10946975507387920473129/581794846086789331463$.
These exact rational controls refute no integer-cycle assertion.

For the $3x-1$ shortcut map, section $1$ modulo $3$ and coordinate
$n=3y+1$ give

$$
S_-(y)=\begin{cases}
3y/2&y\text{ even},\\
(y-1)/4&y\equiv1\pmod4,\\
(3y-1)/4&y\equiv3\pmod4.
\end{cases}
$$

Its positive control cycles through $5$ and $17$ become $(2,3)$ and
$(8,12,18,27,20,30,45,11)$. For $5x+1$, section $3$ modulo $5$ and
coordinate $n=5y+3$ turn the cycles through $13$ and $17$ into
$(2,6,16,41)$ and $(8,21,13)$. Thus section reduction preserves the
required controls. The $3x+1$ classification uses its particular
translations and multiplier-three slopes; it supplies no cycle
exclusion for either control map. For negative $3x+1$ inputs, $S$ has
fixed point $-1$ and cycle $(-3,-4)$, so positivity also matters.

The
[[theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/evidence/_index|exact formula and control evidence]]
retains all these inputs and reconstructs their actual returns.

## First tests and post-mortem

This mechanism does not reprove the one- or two-block exclusions. Its
first test fails at the map-back operation before a block-count estimate
is available. The four classified maps preserve the original itinerary
in those cases too; the known arithmetic exclusions are separate inputs.

Closing the missing residue branch repairs the return's domain, and
allowing one rational formula per parity is a substantive enlargement
of the first reconstruction attempt. The proof eliminates both as
sources of a different smaller original cycle. It does not eliminate
every return-map method. A further attempt needs an explicit operation
outside the theorem's hypotheses and a proof that it preserves positive
integer membership, nontriviality and the original map while strictly
decreasing a well-founded measure. No such construction is in view
here. Iterating a coordinate normalization or counting sampled states
does not supply it.
