---
name: research/g2_original_source_carry/original_acquisition_tests/evidence
desc: Exact replay of guarded block products, original-source inverse constructions, and the specified finite ternary guard census.
created: 2026-10-28T06:13:24Z
updated: 2026-10-28T06:13:24Z
---

# research/g2_original_source_carry/original_acquisition_tests/evidence

[[research/g2_original_source_carry/original_acquisition_tests/_index|..]]

[[research/g2_original_source_carry/original_acquisition_tests/evidence/common.py|common.py]]: ...

[[research/g2_original_source_carry/original_acquisition_tests/evidence/graph_pullback.py|graph_pullback.py]]: ...

[[research/g2_original_source_carry/original_acquisition_tests/evidence/greedy_inverse.py|greedy_inverse.py]]: ...

[[research/g2_original_source_carry/original_acquisition_tests/evidence/guard_census.py|guard_census.py]]: ...

[[research/g2_original_source_carry/original_acquisition_tests/evidence/inverse_bursts.py|inverse_bursts.py]]: ...

[[research/g2_original_source_carry/original_acquisition_tests/evidence/lambda_blocks.py|lambda_blocks.py]]: ...

[[research/g2_original_source_carry/original_acquisition_tests/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/original_acquisition_tests/evidence/main.py
```

The default is the full finite check, with no quick mode. Runtime is expected
to be under one minute. All arithmetic is exact integers and fractions; the
shared `Checker` and explicit prerequisite exceptions remain active under
`python -O`. The helpers in L4686's public evidence are loaded by a path
relative to this file. No private input or saved success output is read.

`lambda_blocks.py` reconstructs the reference cycles, forty guarded first
blocks, fixed groupings, five finite positive originals with complete input
D, and six native signed/quinary cycles. `inverse_bursts.py` retains the
sixteen finite constructions and their complete source words and original
price bounds. `graph_pullback.py` retains the sixty-eight earlier-cut
constructions and their fixed-source continuations to Q. `guard_census.py`
enumerates exactly the finite word family specified by the owner and computes
its disjoint noncontained guard union. `greedy_inverse.py` retains the
bounded interrupted-chain first test, including its unsuccessful outcomes.

The owner gives the precise hypotheses and exclusions. No finite word,
rational reference, successful subcylinder or unsuccessful finite search
certifies the unrestricted source supplier, divergence, H2, or termination
of an unbounded ancestor policy. The analytic limiting argument is written
in the owner; its finite identities are checked here.
