---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence
desc: |
  Exact circuit-word transfers, depth and sign tests, the complete
  finite width certificate, cyclic Wronskian identities, and actual
  integer-entrance interfaces for the fixed-defect height bound.
  Finite orbit segments, mixed-exponent constants and relaxation
  witnesses support the exposed proofs without replacing them.
tags: []
sources: []
created: 2026-10-19T12:15:44Z
updated: 2026-10-20T17:48:44Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/bounded_defect.py|bounded_defect.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/integral_cycle.py|integral_cycle.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/main.py|main.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/uniform_width.py|uniform_width.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/_index|verify/]]: Independent examinations of the integral circuit bound and its qualified fixed-defect consequences.

***

Run from the repository root:

    uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/main.py

The default run is the full check. `--quick` runs a smaller box and pins
only the counts that box forces. `--tuple K H K1 H1 K2 H2 S T` prints the
full literal record of one family member, in the order
`(k, h, k', h', k'', h'', s, t)`, and checks its obligations; the
all-positive witness of the route page is `--tuple 1 3 3 2 5 3 0 1`.

**Uniform width certificate.** The default and quick runs also execute
`uniform_width.py`, checking every first positive cell for `1<=K<8192`
with exact integers. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/uniform_closure|uniform-closure
proof derives this finite range and its role]]. For each `K`, the
routine constructs `3^K`, takes its bit length `A`, and verifies
`2^A<2048(2^A-3^K)`. It validates the cell boundaries and finds the
maximum by exact cross multiplication, at `(7621,12079)` with width
strictly between `2^10` and `2^11`. Calling the same routine with the
false bound 2 must reject it at `K=1`. This part uses no circuit
enumeration and is complete over its specified range; the paper proof
supplies monotonicity in `A` and the reduction from arbitrary parameters.
Tuple mode checks only its requested member and omits this certificate.

**Cyclic interface through three defects.** `bounded_defect.py` builds
literal exponent words with repeated and exceptional circuits chosen
from `(1,1), (2,1), (3,2), (4,1), (5,3)`, each exceptional circuit
unequal to the repeated one. Runs lie in `0..2`, with positive total.
The boxes for one, two and three defects contain 40, 640 and 8320
tuples. At every reading it checks nonvanishing, the transfer, the
exact initial depth and agreement of Wronskian divisibility. Positive
cells exercise both signs of the repeated conductor: 2776 positive
and 578 negative. Exact rational arithmetic checks the positive-sign
cyclic minimum and affine recurrence, and the negative-sign suffix
recurrence, cyclic normalization, direct Wronskian bound and signed
carrier bound. There are no positive W-divisibility instances in this
box, so it supplies no instance of conditional integer-depth bounds.
The uniform conclusion rests on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/bounded_defect_sketch|the
exposed cyclic proof]], not on the finite box. This part runs in full
and quick modes; tuple mode omits it.

**Actual integer-entrance bound.** `integral_cycle.py` supports the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|general
fixed-defect height argument]]. Seven base circuits, defect counts in
`1..6` and eight deterministic offsets give 336 patterns. The 208 with
positive whole conductor include 176 positive and 32 negative repeated
conductors, with 707 cyclic readings. Literal carries are compared with
affine fixed points; both normalizations, the exact `R` and `Q`
recurrences and the negative entrance upper bound are checked.

For each of those 208 patterns the module constructs an actual finite
positive integer orbit segment in its itinerary cylinder and checks every
prescribed exponent and circuit-entrance depth. It also checks 2048
positive odd entrances and three negative-conductor repeated runs.
These are finite segments, not nontrivial positive cycles; they exercise
the local integer implications that have no nontrivial positive-cycle
instance in the rational fixed-point boxes.

Exact rational comparisons cover the mixed-exponent estimates for every
`q=0..r-1`, `r=1..17`, the seventeen-defect endpoint and derivative
bounds, and the constants of the all-r finite-reduction induction.
The six-defect relaxation family is tested at `k=200,400`, including its
failure of actual entrance depth. Its universal limiting margins are
proved on the mathematical page, not inferred from those two examples.
Controls reject the wrong recurrence constant, an extra dyadic depth and
an unsupported numerical extension to eighteen defects. Trivial-cycle
controls show why nonempty repetition and distinct circuits are required.
This module runs in default and quick modes; tuple mode omits it. None of
these checks audits Hercher's published computations or establishes the
infinite height bound by sampling.

**Inputs and arithmetic.** There are no assets. Every member's exponent
word is built letter by letter from its six circuit parameters and two
runs, and its length, letter sum, prefix-sum carry and conductor are read
off that word. The composite transfer is then checked against the literal
carry; it is never used to compute the carry. Arithmetic uses
Python integers and, in the cyclic modules, exact Fractions; there is no
randomness. The valuation helper refuses
zero. Failures exit nonzero, also under `python -O`, through
`tools.Checker`. The program writes nothing.

**Domain.** The full box is `k, k', k''` in 1..5, `h, h', h''` in 1..3
and `s, t` in 0..3, with `C' != C`, `C'' != C` and `s + t >= 1`:
44,100 raw tuples. A raw tuple with `t = 0` is moved to its rotation
`C'' C' C^s`, the tuple `(C, C'', C', 0, s)`; the program checks the
literal rotation, the exact rotation identity and the agreement of
`Delta | rho` in both readings for each of the 8,820 moved tuples. The
35,280 distinct normalized tuples carry the composite statistics; one
with `s = 0` has two raw descriptions. Raw tuples, their normalized tuples
and rotation offsets are retained together during execution; the mapping
is checked per tuple. These are not distinct cyclic-word counts. The quick box is `k`'s in 1..3,
`h`'s in 1..3, `s, t` in 0..2: 4,608 raw tuples. All fixed controls,
including the five large-`m` members, run in both modes.

**Checks.** On every normalized tuple: the parameter formulas for `K`
and `A`; `W(C, v)` from the literal block `v = C' C^s C''`; the transfer
`D(C) rho(w) = r_C Delta + 3^{tk} W` and the expansion of `W` through
the two one-defect Wronskians; the implication `Delta | rho => Delta | W`
and, under `Delta | W`, the criterion (J) with the full conductor; the
full block identity, the depth `v_2(rho + Delta) = k'` and the
second-reading depth `k''`; under `Delta | W`, the integers `V`, `V'`,
their depths and the full (J) at both readings; the two-reading identity and the equivalence of
`W`-divisibility in both readings; the second transfer when `s >= 1`; the
Lemma 0 forms, including the square's quotient equality and sign premise,
and the equal-defect factored expansion. An exact positive integer quotient
at `Delta > 0` stops the run immediately with a nonzero exit and a
validation record: raw and normalized tuples, literal words, full (J),
quotients and exact orbit/exponent traces. The stop tests the literal
carry independently of (J). Every `Delta | rho` hit is
checked as a signed-integer orbit with the word's exponents. Counts of
every conditional branch are printed, zeros included, by cell sign and by
the eight conductor-sign patterns. The route's counts are recomputed on
every full run; its main counts and sign table are compared with their
stated values. A zero antecedent count supplies no positive instance of
a conditional check.

For each reading the program computes the (J) numerator multiplied by
`Delta`, namely `N = r_C Delta + 3^{run*k} W`, on every tuple. That same
`N` is compared with `D(C)` times the literal carry and supplies the
predicate `Delta D(C) | N` under `Delta | W`. Thus the run exponent used
by (J) is checked even on non-W-divisible tuples, including unequal
runs and the second reading at `s = 0`. No positive W-divisible instance
is inferred from these unconditional identity checks.

**Controls.** The one-defect `(K, A) = (7, 11)` twin and the family
member `C = (3,3)`, `C' = C'' = (4,1)`, `s = t = 1`, both at
`x = -17`; a synthetic (J) control at `C = (4,1)`, `t = 1`, `j = 3`,
where the radical 7 of `D(C) = -49` divides `r_C + 3^{tk} j = 308` and
the full conductor does not; the literal member
`(k,h,k',h',k'',h'',s,t) = (5,2,5,4,2,1,0,1)`, outside the box, with
`Delta = -7153`, `W = -915584 = 128 Delta` and `rho = 1947793`, where
`r_C + 3^{tk} j = 31315` passes modulus 5 but fails the full conductor
115 with residue 35; the all-positive witness; and two members
with `m = 109` and `m = 94` in the joint size window, each excluded by
one of the two displayed depth magnitude tests. The latter two also
satisfy the sharper windows `Delta 2^{v_2(W)} <= |W|` at both readings,
with valuations `(1,1)` and `(3,3)` respectively.
Replacing `Delta` by its width lower bound preserves which depth excludes
each of these two members, supplying rejection controls for that substitution.
The fixed family, literal-rejection and large-`m` members receive the per-tuple identity checks in both full and
quick modes; their conditional coverage is printed separately from the
box. The literal rejection adds one negative-cell instance of `Delta | W`
and no positive-cell instance. Its squarefree conductor 115 tests a prime
projection; the synthetic conductor 49 separately tests loss of a prime
power. The predicate-only synthetic control contributes to no family or
cycle statistic. Tuple mode checks only its requested tuple; the literal
rejection is `--tuple 5 2 5 4 2 1 0 1`.

Two more fixed controls, `(1,1,2,1,66,2,45,45)` and
`(1,1,1,3,106,2,70,70)`, have `(m,K,A) = (92,158,251)` and
`(142,247,392)`. They satisfy the joint window and both depth magnitude
inequalities after replacing `Delta` by `2^A/(1024 K^{14})`, checked by
integer cross multiplication. Each has `3^K < 2^A < 2 * 3^K` and
`Delta > |W| > 0`, so neither survives the actual-conductor window.
They have distinct defects, receive all per-tuple identity checks and
add no W-divisible conditional instance. These are counterexamples to
uniform emptiness of the weaker system only. Tuple mode prints the three
weaker predicates on every positive cell; it does not treat their truth
as W-divisibility.

The further control `(1,1,2,1,66,3,45,45)` has `(m,K,A) = (92,158,252)`
and `2^A > 2*3^K`. It satisfies all three width-relaxed predicates but
fails the window when `R = 2`, justified by the exact inequality
`Delta > 2^{A-1}`. It receives the same per-tuple checks and supplies no
W-divisible instance. Tuple mode also prints the `R = 2` predicates in
this far regime. The unbounded-family estimate on the route page is
exposed algebra; this single control does not prove it.

**Runtime.** About a second in full mode, under a second with `--quick`.

**Limitations.** Every count is over the stated box. The valuation
formula and the localization of the all-positive size failures are finite
observations here, not proofs. No conclusion about unbounded parameters
or about any `m >= 92` follows from the box; the five large-`m` members
are single exact instances. The executable tests specialized algebraic
identities; it does not audit the source proofs of the width lemma or
the hit-to-cycle bridge, or reverify Hercher's computation or Rhin's
published input behind L328. No independent standing is conferred.
The account and its standing are on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/_index|the
route page, which interprets these checks]].
