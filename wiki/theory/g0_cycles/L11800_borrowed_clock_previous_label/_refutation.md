---
name: theory/g0_cycles/L11800_borrowed_clock_previous_label/_refutation
desc: "No nonconstant localized previous-label charts cover all five labels with arbitrary borrowed clocks."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11800_borrowed_clock_previous_label/_refutation

***

## Finite reduction without a clock bound

Nonconstant charts are essential to the statement: they may be inverted,
and equality of slopes determines total counts around any closed walk.
Constant equal charts with every target word empty would give a vacuous
solution, and are not in this class.

Write a source row as (k,E,C), meaning \((3^kX+C)/2^E\).
At state3 the loops (3) and (2,3), in temporal order, have rows
\[
(7,11,2203),\qquad(13,21,3867691).
\]
On a closed walk the chart slopes cancel, so any binary target has exactly
the same odd count and time length. Unique factorization of powers of2
and3 proves this even when the individual transitions borrow clocks.

A binary word of length E with k odd steps at positions
\(0\le t_1<\cdots<t_k<E\) has numerator
\(\sum_j3^{k-j}2^{t_j}\). Distinct words have distinct numerators:
the first odd position is the dyadic valuation, and removing that position
recovers the next one recursively. The same recursive decoder tests
membership. For the two forced loops there are respectively
\(\binom{11}{7}=330\) and \(\binom{21}{13}=203490\) words.

Put \(D_i=2^{E_i}-3^{k_i}\). For the numerators n1,n2 of their targets,
\[
\Delta=C_2D_1-C_1D_2=-1645341336,
\]
\[
\lambda_3=(n_2D_1-n_1D_2)/\Delta,\qquad
\mu_3=(n_1C_2-n_2C_1)/\Delta.
\]
The part of Delta prime to six is43. Enumerating the two complete numerator
sets, filtering localization of both coefficients, and excluding zero slope
leaves1557296 candidates. The source loop3 is expanding with negative fixed
point, while loop23 is contracting with positive fixed point. Their literal
targets have the same respective signs of fixed point, so every surviving
chart slope is positive; no arbitrary positivity cutoff is imposed.

The closed loops (0,3),(1,3),(4,3) successively leave1396,154,9 candidates.
Their coefficients (lambda3,mu3) are

| lambda3 | mu3 |
| --- | --- |
| 25840/6561 | -1022/6561 |
| 6460/2187 | 838/2187 |
| 51680/19683 | -8605/19683 |
| 12920/6561 | -511/6561 |
| 1615/486 | 817/486 |
| 103360/59049 | -36893/59049 |
| 1615/729 | 574/729 |
| 726251/354294 | -772747/354294 |
| 3230/2187 | 419/2187 |

## All cuts and all compatibility conditions

For each surviving h3 and a in{0,1,2,4}, the loop(a,3) target is unique.
An actual two-edge solution must cut this word at some shortcut time,
including either endpoint. If V is the first segment, then necessarily
\[
h_a=T_V h_3 P_a^{-1}.
\]
Enumerate every such cut. This contains every possible nonnegative odd
count, every dyadic clock shift, every initial even step and every empty
transition. Check each resulting chart's self-loop, then both directed
transitions between every pair of states. Eight seeds have nonempty
individual chart domains, but no pair for states0 and4 supplies both
directions; likewise for states1 and4. The remaining seed has no other
self-loop chart. Thus no tuple satisfies all25 transitions.

The shared evidence enumerates the complete two numerator sets and all
cuts, rather than trusting the nine displayed seeds as exhaustive input.
Every candidate edge is checked by exact affine coefficients and the
unique binary decoder. The reduction justifies the unbounded statement;
the computational portion establishes the finite exhaustive obstruction.

This refutes the stated class at author tier0. It does not refute
source-dependent charts, multiple charts per label, longer memory or
whole-word constructions. Those are precisely the remaining supplier
options; an integer cycle is not excluded by this classification.
