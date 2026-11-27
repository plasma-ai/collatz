---
name: research/models_computation/t7_prefix_mod16_anchor
desc: One bounded arctic matrix instance for the prefix-mod-16 T7 rewrite system.
tags: []
sources: []
created: 2026-10-24T10:26:39Z
updated: 2026-10-24T10:48:53Z
---

# research/models_computation/t7_prefix_mod16_anchor

[[research/models_computation/_index|..]]

[[research/models_computation/t7_prefix_mod16_anchor/coefficient_two/_index|coefficient_two/]]: A checked DRAT refutation of the dimension-2 T7 instance with finite coefficients 0 through 2.

[[research/models_computation/t7_prefix_mod16_anchor/evidence/_index|evidence/]]: Exact bounded input, threshold encoder, matrix calibrations and control cycles.

***

This computational instrument fixes one finite interpretation problem from the
rewriting approach to Collatz. Its context is
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu,
Aaronson and Heule's mixed-radix rewriting approach]]. The source supplies
background; no source theorem or analytic barrier is established by this
finite computation.

## Outcome and reproducibility

A bounded Kissat 4.0.4 execution with seed 0 and time limit 300 seconds
returned `s UNKNOWN`, exit 0, after about 300 seconds. No SAT model or
complete refutation was obtained. The unfinished DRAT output is not a
certificate and is not used as evidence. The finite interpretation question
remains undecided, so this computation cannot supply a checked UNSAT premise
for a broader argument.

The separately checked [[research/models_computation/t7_prefix_mod16_anchor/coefficient_two/_index|coefficient-0-through-2 subdomain]]
has a retained DRAT refutation with all other constraints unchanged. Its
UNSAT result does not decide the larger coefficient-4 input described here.

The full evidence command, from the repository root, is:

```sh
uv run --no-sync python wiki/research/models_computation/t7_prefix_mod16_anchor/evidence/main.py
```

It checks the exact input construction, 14 calibration replays, 1,296 gate
assignments and the stated control cycles. It never runs a SAT solver or
claims a satisfiability verdict. Its expected runtime is seconds, and it has
no `--quick` mode. The retained portable helpers use explicit exceptions for
failed obligations, including under optimized Python. They preserve the
mathematical supplied algorithms; regenerating the CNF and map checks their
byte identity against the actual bounded-run input.

To reproduce the same bounded search, with Kissat 4.0.4 installed, run:

```sh
mkdir -p wiki/research/models_computation/t7_prefix_mod16_anchor/evidence/output
kissat --seed=0 --time=300 --no-binary wiki/research/models_computation/t7_prefix_mod16_anchor/evidence/assets/anchor.cnf wiki/research/models_computation/t7_prefix_mod16_anchor/evidence/output/anchor.drat
```

The measured execution used one process at nice level 10 under a 3 GiB
resident-memory ceiling. That ceiling is a resource limit, not a measured
peak. A future completed UNSAT trace still needs actual DRAT checking against
the retained CNF; a future SAT answer needs clause and exact matrix checks.
Nothing in the successful construction checks substitutes for either witness.
The missing decision is a solver-limit outcome, not an encoding refutation
or evidence of nonexistence. Closing it requires a complete checked witness;
this execution provides no reason to increase the dimension or coefficient
range.

## Exact finite question

The unlabelled system has these 13 rules:

- A: f0 -> 0f, f1 -> 0t, f2 -> 1f, t0 -> 1t, t1 -> 2f, t2 -> 2t.
- B: L0 -> Lt, L1 -> Lff, L2 -> Lft.
- D: fR -> R, fftR -> 0tfR, fttR -> 1ftR, tftR -> 2ffR.

L starts the represented positive integer at 1. The digits f and t act by
p -> 2p and p -> 2p+1; a ternary digit d acts by p -> 3p+d. R is the
identity on integer values. Label every digit by its incoming prefix residue
modulo 16, updating residues by the same affine maps. L resets the residue
to 1 and has no residue label. R carries the incoming whole-word residue;
its two labels in a D rule may differ. Every A or D schema has one copy for
each incoming residue, while each B schema has only its L-reset copy.
There are 97 symbols and 163 rules: 96 A, 3 B and 64 D.

For each symbol choose a homogeneous 3-by-3 max-plus matrix. Its first two
rows have six independent entries in {-infinity,0,1,2,3,4}; its last row is
(-infinity,-infinity,0). Impose M00 >= 0 or M02 >= 0 on every matrix.
Products follow word order, with the leftmost matrix outermost. Every rule
must be weak entrywise on rows 0 and 1 and all three columns. All three B
rules must additionally be strict on row 0 and all columns, where x is
strictly above y when x > y or both are minus infinity. There are no
selectors, reversed words, symmetry breakers or prescribed symbol matrices.
The question concerns all labelled strings, a stronger constraint than
orientation restricted to reachable positive-integer numerals.

The exact input has 97,501 Boolean variables and 746,573 clauses, occupying
13,017,450 bytes in `evidence/assets/anchor.cnf`. The complete rules, matrix
entry variables and side constraints are in `evidence/assets/anchor.json`.

## Encoding and arithmetic checks

Each entry uses thresholds ge[0] through ge[4]. A nonempty initial true
segment encodes its largest threshold; all false encodes minus infinity.
Variable 1 is forced true by the first unit clause. This unit is necessary
for unambiguous decoding: simplifying that clause as though its own constant
were already fixed would leave the otherwise-unused variable free.

For addition, finiteness is equivalent to both input operands being finite.
Lower clauses force every sum of true input thresholds, while upper clauses
exclude every larger output threshold by considering the exact first operand.
Max gates encode equivalence with the disjunction of input thresholds.
Intermediate ranges grow with products and are not capped at 4. Induction
through these gates yields the exact max-plus product of each finite word.
Weak and strict comparisons impose the corresponding threshold implications.
Thus the fixed last rows and domain constraints are expressed separately
from the rule inequalities. This is an author-recorded explanation of the
encoder, without an independent correctness audit.

The arithmetic gate checker enumerates 1,296 assignments over intervals
0..4 and -2..2, including minus infinity. It checks each possible represented
output, not merely evaluation at the expected output. This finite test does
not exhaust every interval or constant shortcut used in longer products.

Seven retained matrix-calibration systems are replayed both without residue
labels and with labels modulo 16. Each stage is tested against all remaining
rules, and its terminating remainder is checked. These 14 exact orientation
replays include both natural-matrix variants. They do not independently
verify the source's termination theorem or the fidelity of every source
statement to these systems.

## Controls and limits

For 3x-1, the control uses the single-digit rules A, B, fR -> R and tR -> 1R,
labelled modulo M in {4,8,16}, with odd-rule copies of incoming prefix residue
0 modulo 4 omitted. The checker replays the exact seven-edge rewrite cycle
LftR -> Lf1R -> L0tR -> LttR -> Lt1R -> L2fR -> LftfR -> LftR.
The triple-suffix alternative that omits transitions from 5 and 7 cannot test
this cycle and supplies no valid negative-control evidence.

For 5x+1, the supplied binary/base-5 system retains the value cycle
17 -> 43 -> 108 -> 54 -> 27 -> 68 -> 34 -> 17. The checker replays its
14 rewrite edges without labels and modulo 16. Both control cycles use B
and D rules. These are structural cycle checks; no separate control SAT
search is part of this execution. A weak zero-matrix candidate also tests
that the exact matrix checker rejects failure of strict B orientation.

This one cell gives no coverage of dimensions up to 6 and coefficients up
to 8, no general arctic barrier, and no infinite Collatz conclusion. A SAT
model must satisfy every retained clause and the separately evaluated matrix
inequalities. An UNSAT report requires a checked proof for this exact CNF.
An interrupted or time-limited run establishes neither outcome.
