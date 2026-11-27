---
name: research/models_computation/t7_prefix_mod16_anchor/coefficient_two
desc: A checked DRAT refutation of the dimension-2 T7 instance with finite coefficients 0 through 2.
tags: []
sources: []
created: 2026-10-24T10:48:53Z
updated: 2026-10-24T10:48:53Z
---

# research/models_computation/t7_prefix_mod16_anchor/coefficient_two

[[research/models_computation/t7_prefix_mod16_anchor/_index|..]]

[[research/models_computation/t7_prefix_mod16_anchor/coefficient_two/evidence/_index|evidence/]]: Exact coefficient-2 CNF, variable map, and sufficient checked DRAT certificate.

***

The retained Boolean formula is **UNSAT**. Its DRAT certificate is checked
against the exact 53,137-variable, 278,641-clause input. This is a finite,
author-recorded computational result; it establishes no general arctic
barrier, full-grid result or infinite Collatz conclusion.

## Exact question and encoding scope

This is the same interpretation problem and threshold encoder as
[[research/models_computation/t7_prefix_mod16_anchor/_index|the
coefficient-0-through-4 instance]], with only the finite coefficient upper
bound reduced to 2. There remain 97 symbol matrices, 163 weak rules and
three strict B rules. The dimension is 2, the homogeneous matrices are
3-by-3, the last row is (-infinity,-infinity,0), and every symbol satisfies
M00 >= 0 or M02 >= 0. Prefix labels remain modulo 16. There are no other
constraint changes.

The exact CNF occupies 4,689,589 bytes. Its rule and variable map uses three
thresholds per matrix entry for the domain {-infinity,0,1,2}. The TRUE unit
is explicit. The complete rule list and side constraints match the
coefficient-4 input. The shared arithmetic, calibration, exact matrix and
control checkers remain in that instance's evidence home;
`evidence/util/anchor.py` supplies this bound. Regeneration must reproduce
the actual CNF and map byte for byte.

Under the encoder correspondence explained on the parent page, UNSAT rules
out interpretations in this bounded domain with these exact side conditions.
That correspondence is author-recorded, without an independent whole-encoding
audit. The DRAT check establishes unsatisfiability of the Boolean formula;
it does not audit its connection to rewrite termination or integer dynamics.
All-string matrix inequalities impose a stronger domain than reachable
positive-integer numerals. The larger coefficient-4 input remains undecided.

## Certificate and replay

Kissat 4.0.4, seed 0, with a 300-second solver limit returned
`s UNSATISFIABLE`, exit 20, after 219.602 seconds. DRAT-trim verified its
1,698,501,620-byte ASCII trace against the exact CNF, returning exit 0 and
`s VERIFIED` in 90.541 seconds. Its checked backward trimming produced the
243,760,199-byte certificate retained as `evidence/assets/anchor.drat`.
The original search trace is unnecessary for replay of this sufficient
retained witness.

Run the complete consumer check from the repository root, with an existing
`drat-trim` executable on PATH:

```sh
uv run --no-sync python wiki/research/models_computation/t7_prefix_mod16_anchor/coefficient_two/evidence/main.py
```

`--drat-checker PATH` selects an existing executable. The full command
regenerates both inputs, checks shared calibrations, gates and controls, and
actually replays the retained proof. It accepts the checker only with exit 0
and the status `s VERIFIED`. A missing executable, absent certificate,
checker failure or timeout fails the run. It performs no SAT search.
DRAT-trim is an external trusted software dependency, not a Lean kernel
proof. Discovery and checking used one process at nice level 10 under a
3 GiB resident-memory ceiling; this is a limit, not a measured peak.
The evidence driver bounds certificate checking at 900 seconds.
The complete retained-certificate run passed all 12 obligations under
optimized Python in 54.333 seconds, including a fresh `s VERIFIED` replay
of the trimmed witness.

The separate `--quick` mode performs nine construction, calibration and
control obligations in seconds. It omits proof replay and establishes no
SAT/UNSAT conclusion. Explicit failure checks remain active with `python -O`.

To reproduce the bounded discovery, independently of the sufficient
certificate replay, use Kissat 4.0.4:

```sh
mkdir -p wiki/research/models_computation/t7_prefix_mod16_anchor/coefficient_two/evidence/output
kissat --seed=0 --time=300 --no-binary wiki/research/models_computation/t7_prefix_mod16_anchor/coefficient_two/evidence/assets/anchor.cnf wiki/research/models_computation/t7_prefix_mod16_anchor/coefficient_two/evidence/output/discovery.drat
```

## Controls and limits

The shared checks replay 14 calibration instances and 1,296 gate
assignments. They also check the seven-edge guarded single-digit 3x-1
rewrite cycle at moduli 4, 8 and 16, and the 14-edge 5x+1 rewrite cycle
without labels and modulo 16. A weak zero-matrix interpretation is rejected
as failing strict B orientation. These are exact structural and arithmetic
checks; no separate control SAT searches are included.

A bounded UNSAT input can be an instance of a broader argument only through
its separately justified hypotheses and encoding. This certificate supplies
one dimension-2 finite anchor. The grid of dimensions through 6 and
coefficients through 8 was not run, and no analytic barrier is proved here.
