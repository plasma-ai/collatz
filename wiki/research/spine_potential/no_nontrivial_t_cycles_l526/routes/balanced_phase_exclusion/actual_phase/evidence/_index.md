---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/evidence
desc: |
  Exact author checks of located packets, adaptive radix failures,
  literal coarse phases and positive inverse transfer. A fresh finite
  entry check and a large positive-domain wrap are included; the
  infinite Green and obstruction conclusions rest on their proofs.
tags: []
sources: []
created: 2026-10-20T23:39:44Z
updated: 2026-10-21T07:12:19Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py`
path from the repository root. Default and `--quick` have identical
coverage and use only Python integer and rational arithmetic, with
the shared `tools.Checker` harness. Expected runtime is under a minute.
No input is fetched and no output file is written.

The program checks all 65 cells with `1<=A<=10` against full carry
enumeration. It checks the signed refinement identity and the packet
bound at every scale of `(6,3)`, `(11,7)`, `(22,13)`, and `(28,17)`.
The exact plateau and order witnesses are retained in
`assets/controls.json`. Their discovery search is unnecessary: the
checker evaluates the words and verifies the stated coverage of the
whole half-laws at the plateau scales.

The controls preserve the two positive trivial closures, all four
hypergeometric fibers at `(6,3)`, the effect of translating `{1,2,4}`
modulo five, and the actual negative cycle at `(11,7)`. The central
involution and repeated diagonal are checked for half lengths two
through eight where the conductor is positive. The inherited
positive-peak and forbidden-midpoint profiles are checked directly
for repetitions one through three. Their infinite assertions are
inputs from the common route's proofs, not consequences of these
finite checks.

The positive `3x-1` cycle starting at 17 is also checked for eleven
steps. It has the same word and negative conductor as the `+1` cycle
starting at -17, so it is outside the positive deep-strip estimate.
No general residue-uniform assertion for `3x+d` is tested or assumed.

The crossing controls enumerate all 30 admissible cells with even
`4<=A<=12`, checking both literal offsets, the first-return bijection,
its signed conductor identity, the equal total closing counts, the
one-step halving rule, and the repeated-word graph. The retained
`assets/crossing.json` records the `(24,14)` signed scalar
counterexample's four complete occupancy tables, its incompatible
rational coefficient constraints, the two complete joint transport
counts, and a surviving nonclosing word. The checker regenerates
the 210 and 792 half-word laws; it does not repeat a discovery search.
Successive crossing checks also regenerate four complete candidate
count sequences and verify the exact two-state nonclosing orbit
that persists at scale seven. This certificate proves persistence
under arbitrarily many returns at that fixed scale; the other finite
counts do not imply an asymptotic rate.

The finite geometry controls also check all 5832 pairs of three-level
binary product trees and relative shifts on an eight-point circle.
They verify the two-grid incidence recurrence and its terminal
intersection. Separate controls on circles of size four, eight and
sixteen check the reflection's half-open endpoint shift, with a
mutation that drops the endpoint correction detected. These are
checks on the elementary geometric interface, not a source proof
audit or a supplier for one-child arithmetic addresses.
At every coarse level these regular-tree controls also check the
mesh-width terminal bound. The actual matching pair `010,101`
at `(6,3)` separately has overlap 37 but width-eight coarse value
`37/8`, detecting omission of the terminal width.

The inequalities for arbitrary packets and nonlinear capacities rest
on the displayed algebra in the research pages. The program does not
certify a quantitative flattening supplier, an eventual phase bound,
or a solution of L526. The separate
[[theory/g0_cycles/L897_located_overlap_not_monotone/evidence/_index|L897
evidence]] checks the two exact first-refinement counterexamples.
The separate
[[theory/g0_cycles/L899_crossing_flux_scalar_obstruction/evidence/_index|L899
evidence]] reconstructs the signed crossing-scalar obstruction from
an independently written carry generator within the same author work.

The return-precision inputs are retained in `assets/return_precision.json`;
their checker is `util/return_checks.py`. It checks the unit affine maps
against directly rotated word addresses for all 16380 word-and-cut cases
with `2<=A<=10` and `abs(Delta)>1`. On every positive case it also
checks the binary and ternary fold formulas throughout their valid exponent
ranges. Full orbits of both positive trivial words and the negative
`(11,7)` cycle remain actual closures.

The long-return checks generate the two half laws completely at `(24,14)`
and `(48,28)`, join every pair in one conductor interval at the retained
scales, and test every such pair's actual first return. The original long
class sizes use L900's exact formula; the larger Cartesian product is not
enumerated. The table records exact counts, rather than a floating-point
estimate of a small probability. The all-family return-moment conclusion
rests on the separate
[[theory/g0_cycles/L900_crossing_return_precision_tail/evidence/_index|L900
evidence and proof]], not on extrapolation from these two cells.

Complete padded-grid joins at `(12,6)`, `(24,14)` and `(40,24)` check
the forward counts, binary majorants, mixed binary/ternary counts and
actual two-sided observation counts. The first cell is a repeated trivial
control, outside the target density strip; the other two are on that strip.
The retained nonclosing word at `(40,24)` has error `2^13*3*17`,
so the checker detects both the binary plateau and its ternary separation.
It also detects the false fair-bit hypothesis and the positive normalized
increments for both single-digit choices at `(24,14)`. The two-sided
gain is a finite certificate, not an eventual rate. No retained record
is only a success log, and the entry point writes no files.

The adaptive inputs are in `assets/adaptive_packets.json`, with checker
`util/adaptive_checks.py`. It regenerates the complete crossing half laws
at `(24,14)`, `(40,23)`, `(48,28)`, and the repeated control `(12,6)`.
One additional `(40,23)` record starts at mixed precision 24. The
checker computes every competing radix plan in every retained class,
preserves original multiplicities, and resolves score ties by the smaller
radix. Its carry generator uses the direct sum over one positions;
the discovery used the sequential carry recurrence. Both are author work.

The records retain all stage scores and choices, the strict local gain
over global choice, the `16/13` positive increment, and the four full
surviving words in the `(48,28)` test. The words' addresses are checked
separately from the aggregate counts. The larger Cartesian products are
not enumerated: both half laws are generated fully and their common
coarse cells and congruence classes are joined exactly. These are finite
counterexamples to automatic contraction, not asymptotic rate estimates.

In all 65 balanced cells through length ten, the program also checks
adaptive terminal bounds for blocks of lengths one and two, with all
hypergeometric weights and full closing counts. Four-digit controls
separately retain the translated mod-five target, the negative `(11,7)`
cycle, and repeated positive closures. The exact variation identity,
retention of equal pairs at every round, and terminal overshoot bound
are checked with integers and fractions. No random input, floating-point
sign test, cached success, or external data enters these checks.

The coarse inputs are in `assets/coarse_bulk.json`, with checker
`util/coarse_checks.py`. For the finite entry input it visits every
integer `2<=n<=200000` and follows the literal shortcut map until
it falls below its start. Induction supplies entry to one. A
10000-step cap is an explicit failure condition, not a certificate
when reached. The complete run checks 199999 starts; its largest
descent length is 135 and its largest visited value is 8601188876.
These statistics describe a fresh complete computation, not inputs
whose cached values the program accepts.

The compressed word `(110)^(t-1) 0^ell (110)` has
`t=500024`, `ell=84968`. The checker reconstructs its carry
from the actual negative base cycle, verifies its shape
`(1585040,1000048)`, and checks all positive `BULK` hypotheses
at level two. The logarithm comparison uses 90 terms of the
positive series for `ln((1+z)/(1-z))`, with its rational
geometric remainder; no floating comparison decides a hypothesis.
Exact integers check the nonzero closing residue and wrap into
the `q=9` kernel peak. The record stores the compressed input,
not a huge carry or a success flag. This checks one word, not a
census or a violation of the aggregate `BULK` bound.

All 992 small decorated words over the retained positive and
negative base cycles check the full-conductor shadow identity.
Every positive member also checks the real/ternary phase identity,
integer suffix reversal, actual parity, and exact error multiplier.
Finite binomial controls cover base lengths two through eight and
repetition parameters two through four; exact integer entropy
comparisons support the stated positive threshold.

The inverse-transfer controls specialize to `p=3/4`, for which
`sigma=2` and `Lambda=1`, solely to keep arithmetic rational.
They include every exponent in the infinite geometric law, grouped
by the exact period `2*3^(m-1)` modulo `3^m`, at levels one
through four. Independent forward cylinder distributions match
the inverse operator at every residue, remain compatible across
levels, and check the positive growth bound for odd roots through
31. The negative fixed address retains its growing `a=1` path;
the positive trivial loop retains its smaller weight `9/16`.

Separate path checks use those positive roots, lengths through
four and individual exponents one through six. They check literal
odd predecessors, uniqueness of starting integers at each length,
and the exact telescoping product including every `+1` factor.
The retained positive pole family has odd levels three through 31;
the critical Green lower-bound family has levels
`1,2,3,4,8,16,32`. These are algebraic controls for
[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|L901]]
and [[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]],
whose infinite assertions use their prose proofs. No computation
asserts convergence of an uncomputed infinite series or the
missing subcritical improvement.

The separate
[[theory/g0_cycles/L903_inverse_word_entropy_concentration/evidence/_index|L903
entry point]] checks the complete inverse-word geometric laws and
positive address matching used in the branching sketch. The separate
[[theory/g0_cycles/L904_powered_green_transient_obstruction/evidence/_index|L904
entry point]] retains the exact transient input and checks all 50000
odd sources through 100000, its four off-branch arrivals, and the
infinite-tail constants. Those checks run from their own claim
folders; this folder's entry point does not silently include them.
