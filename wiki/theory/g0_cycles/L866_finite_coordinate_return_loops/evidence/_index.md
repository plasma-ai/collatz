---
name: theory/g0_cycles/L866_finite_coordinate_return_loops/evidence
desc: Literal orbit witnesses for failed exit ranks and exact CRT controls preserving polynomial valuations and quotient residues.
tags: []
sources: []
created: 2026-10-21T04:42:46Z
updated: 2026-10-21T04:42:46Z
---

# theory/g0_cycles/L866_finite_coordinate_return_loops/evidence

[[theory/g0_cycles/L866_finite_coordinate_return_loops/_index|..]]

[[theory/g0_cycles/L866_finite_coordinate_return_loops/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L866_finite_coordinate_return_loops/evidence/main.py`.
All inputs are explicit integers and polynomial coefficient tuples in the
driver. No discovery search or cached success record is needed.

The named starts 7163, 187387, 19553275 and 81020403577900391419
reconstruct the exact rank failures in the research account. The first is
a climb-two return whose final raw type is $(2,6)$; it is not mislabeled
as a return to type $(2,1)$. The last compares the fixed word
$W=(110)^3 10$ with the larger adaptive word $WV$, where
$V=(110)^4 10$.
The start 193616891 checks the failed normalization of this adaptive
merge by the word denominator.

The polynomial loop controls use $X+5$, $139X+3767$, $3299X+41071$,
$X^2+X+1$, $5-X$, and the constant $-9$. The first two candidate centers
are roots of listed coordinates and must be skipped. The default modulus
list is 1, 2, 3, 5, 7, 16, 27, 139 and 120096. The last includes powers
of both 2 and 3 and the prime 139. Every constructed orbit is checked
step by step; all polynomial valuations, quotient residues and magnitude
inequalities are recomputed from the integer endpoints.

The finite-prime extension is checked with additional prime sets
$\{5,7\}$, $\{5\}$ and $\{139\}$, respectively at moduli 1, 16 and 3.
The reference integer for these extra congruences is zero. In particular,
the chosen negative center is not 5-integral; the construction must use
the finite affine permutation rather than invert its denominator at 5.

Additional controls test the arbitrarily long fixed-cap prefix and the
reset family with independent initial and final binary precision. These
are finite examples of the formulas in the research account, not a proof
of a uniform statement. `--quick` keeps all named witnesses and extra-prime
controls, uses moduli 1, 10 and 139 for the polynomial loops, and reduces
the reset-family lists. Runtime is a few seconds, with exact
integer and rational arithmetic. Checks remain active under `python -O`.
