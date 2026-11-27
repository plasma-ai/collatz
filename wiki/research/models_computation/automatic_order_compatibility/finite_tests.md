---
name: research/models_computation/automatic_order_compatibility/finite_tests
title: "Finite tests and their exact scopes"
desc: "Rational rank obstructions, bounded synthesis diagnostics, and literal equal-clock and unequal-clock calibration inputs."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T08:54:53Z
---

# Finite tests and their exact scopes

***

All results on this page are author checks. The mathematical arguments and
retained inputs, rather than solver agreement or repeated execution,
determine their scope. Timeouts are unknown results.

## Rational window and residue certificates

The [[research/models_computation/automatic_order_compatibility/evidence/_index|evidence entry point]]
rebuilds 72 retained exact rational certificates. A single-coordinate
certificate has nonnegative multipliers, a nonpositive weighted sum of
constraint vectors, and a positive required strict lower bound. A core
certificate has a positive multiplier on every remaining row. The argument
in [[theory/models_computation/L7703_guarded_window_rank_obstruction/_proof|L7703]]
then excludes every finite lexicographic completion from that template.
These are exact certificate conclusions, not floating-point LP verdicts.

| Word domain | Width | Initial rows | Core rows |
| --- | ---: | ---: | ---: |
| All canonical mixed words | 1 | 11 | 11 |
| All canonical mixed words | 2 | 240 | 239 |
| All canonical mixed words | 3 | 5885 | 5883 |
| At most one ternary digit | 2 | 69 | 54 |
| At most one ternary digit | 3 | 329 | 237 |
| At most one ternary digit | 4 | 1425 | 988 |
| At most one ternary digit | 5 | 5921 | 4017 |
| Exact reachable phase | 2 | 55 | 54 |
| Exact reachable phase | 3 | 239 | 237 |
| Exact reachable phase | 4 | 991 | 988 |
| Exact reachable phase | 5 | 4031 | 4017 |

The exact phase removes unreachable contexts but leaves the displayed
core counts unchanged. Requiring one coordinate to pay any one whole rule
also fails at widths one through three, separately for each of the eleven
rules. Prefix-residue weighted counts, with a nonnegative weight for the
current value modulo \(m\) and the next symbol, cannot strictly pay both
dynamic rules for
\(m\in\{2,3,6,8,9,12,18,24,27,48,72,81,243\}\).
Lexicographic peeling leaves cores at \(m=2,6,9,24,81\), of sizes
19, 48, 72, 180, 624 respectively. No statement covers all moduli.

As a smaller compatibility test restrict even dynamic steps to suffix
\(ttf\to tt\), leaving odd dynamic steps unrestricted. This contains
\(O\) and the block \(Q=EOO\) at its legal sources apart from the
leading-marker case six. That finite case is separately
\(6\to3\to5\to8\), whose \(Q\) endpoint leaves the restricted block
map. No global termination of this partial map is asserted. Window
cores at widths two through five have sizes 53, 223, 888, 3445.

## Bounded searches without retained impossibility certificates

These outcomes describe finite author synthesis tests, not general
mathematical obstructions. Nonnegative affine matrices were constrained
componentwise on auxiliary rules, at the seed on boundary rules, and
through a terminal row on dynamic rules; at least one dynamic kind had
to pay strictly. With parameters (dimension, coefficient bound, prefix
modulus), tests (1,3,1), (2,1,1), (2,2,1), (3,1,1), (2,1,2), (2,1,3)
were unsatisfiable. Tests (2,2,6), (3,2,1), (4,1,1) timed out.
Max-plus interpretations with nonnegative finite coefficients and explicit
minus infinity were unsatisfiable at (1,3,1), (2,1,1), and unknown at
(3,1,1), (2,2,1), (2,1,2). These results import no unrestricted matrix
termination theorem. The bounded suffix-cone search is retained in
`evidence/produce.py`; the bounded outcomes above are not premises of its encoding.

LSB-first Mealy keys emitting one bit per input bit and at most two final
bits, with the numerical input as a tie-break, failed finite input
constraints for three and four states through 16 and five states through
32. The six-state case through 32 timed out. This supplies no
classification of automatic functions, tuples, bimachines or partial orders.

## Literal calibration inputs

The evidence stores formulas for two pairs of merging paths, at \(j=0,1\):

\[
 n=1317690363+103079215104j,\quad
 p=950880807+74384733888j,
\]

with words `OOEOOEOOEOEOOEOOEOOEOOEOOEOEOOOOEE` and `OOOEO`, and

\[
 n=48127+25165824j,\quad p=n-2,
\]

with words `OOOOOOOOOOEOOEEEOEEEO` and `OEEOOOOOOOEOOOEOEOOEE`.
The first pair has unequal clocks; the second has equal clocks. Each
is recomputed letter by letter on one positive input and checked to meet.
Two further precision-trap pairs use \(M=1,2\),
\(P=2\cdot3^M\), \(s=2P+M+2\), and the least odd representative

\[
 z\equiv(3^{s+2}-1)2^{-(P+3)}\pmod{3^{s+3}}.
\]

Set \(x=I_2(z)\), \(y=I_{P+2}(z)\), and take \(I_2(y)\) through
\(s\) further inverse odd letters to the paying endpoint. The evidence
replays its forward path and the path from \(I_2(x)\). Across these
inputs there are twelve paths and 257 literal dynamic steps.

The native rewrite tests cover 2997 ordinary edges, 39896 auxiliary
normalization moves, and 22176 one-foreign-digit configurations; all
6048 satisfying their native guards are reconstructed from an actual
odd source. The four signed/quinary cycles close in 7, 45, 21, 20
individual rewrites. These finite counts support implementation fidelity;
the universal phase theorem has its separate proof. No partial-map
termination claim is transferred from a statement about the unshortened
Collatz map.


## Native ternary comparisons and semantic restrictions

The [[research/models_computation/automatic_order_compatibility/ternary_evidence/_index|native ternary evidence]]
retains exact block cores, whole-word colour and subword witnesses,
explicit failed matrix models, and bounded discovery recipes.
Its general class obstruction is
[[theory/models_computation/L7705_finite_colour_core_obstruction/_index|finite-colour local monotonicity]],
which does not cover arbitrary matrix products.

The binary affine two-value-coordinate, coefficient-two semantic
enumeration excludes the matching suffix-cone instance for every
number of rays. The concrete undecided input instead uses three
native ternary copy/reset coordinates on two retained 26-edge
systems. The
[[research/models_computation/automatic_order_compatibility/ternary_comparison|paired-cone conditions]]
state the all-input obligation beyond any finite solver survivor.
