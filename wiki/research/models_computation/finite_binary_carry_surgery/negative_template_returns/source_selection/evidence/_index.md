---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/evidence
desc: "Exact author checks for first-crossing guards, cyclic means, paired-word surgery and winding controls, reconstructed from explicit public inputs."
tags: []
sources: []
created: 2026-10-28T06:12:00Z
updated: 2026-10-28T06:22:03Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/evidence

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/evidence/main.py|main.py]]: ...

***

## Running and inputs

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/evidence/main.py
```

Only the standard library and repository `tools` package are required.
Default and `--quick` run the same domains. Checks use `tools.Checker`
and remain active under `python -O`. Expected runtime is under a
minute. Generated JSON goes only to ignored `evidence/output/`.
No cached success is consumed as evidence.

The sole data input, `assets/control_cycles.txt`, gives 45 pairs
(positive odd offset, minimum). Every cycle, native parity, primitive
period, coefficient record and minimum is reconstructed exactly.
These are retained witnesses; completeness of their discovery search
is not claimed. Helpers live under `util/` and import one another
locally; none depends on a private path, external service or scratch
file. Integers and `Fraction` arithmetic determine every mathematical
comparison.

## Finite coverage

| Helper | Exact domain and purpose |
| --- | --- |
| `first_tests.py` | First crossings for inputs 1 through 65536; dynamic word counts through length 60, with the stated distribution table through 30; exact 27/47/63 witnesses; reconstruction of all 45 control cycles and two-modulus identities. |
| `carry_repair_test.py` | All 4,403 admissible first-crossing words with 1 through 12 odd steps; maximal-carry identity and the two opposite guard changes. |
| `closed_core_test.py` | All halving compositions for 2 through 5 copies on 23 stated balanced sources, 4,002 schedules; native reverse QQ00 construction and base-five failure. |
| `mixed_core_test.py` | A scan that stops at three exact residual-divisor counterexamples after 23 candidate pairs; no exhaustive larger-domain conclusion. |
| `commuting_odd_test.py` | Every binary common prefix through length 12 for clocks j=1,2,3,4, retaining positive source fixed points; 7960,8176,8191,8191 cases respectively, with the negative-core range separately identified. |
| `carry_average_test.py` | All 9,585 representable nontrivial carry triples through core length 13 with B<A<2B; ordinary closure and full-height counterexamples. |
| `paired_word_test.py` | For j=1, all token sequences through eleven tokens, retaining 1,732 negative-core instances. For j=3, all one-move sequences with at most twelve common bits and two specified multiple-move cases, retaining 194 instances. Also all phases of the 45 controls through four traversals. |
| `scope_tests.py` | All nonempty binary words through length ten at traversal counts two and four and clocks one and three, 8,184 tests; exact negative-core guard failures and the seven specified native/rational/terminal controls through eight traversals. |
| `overlap.py` | Literal offset-five overlapping-phase source and output cycles, full peak payment, two negative-chart block identities, the equal-height boundary, and rational unit normalization. |

The native controls are 3x-1 through 5 and 17 and 5x+1 through 13
and 17. Rational unit controls start at 19/5 and 5/7; terminal repeats
and explicit offset-scaled integer cycles are retained separately.
No scaled example is represented as an ordinary unit input.

The driver checks stated counts against fresh results to make the
finite domains reproducible. Large counts of elementary checks
include repeated parity and positivity obligations and are not a
measure of mathematical evidence strength. The unbounded conditional
theorems use the written proofs. This evidence is author-recorded,
not an independent verification or a source-coverage theorem.
