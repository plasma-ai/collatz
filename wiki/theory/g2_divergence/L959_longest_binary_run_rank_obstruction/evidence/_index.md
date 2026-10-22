---
name: theory/g2_divergence/L959_longest_binary_run_rank_obstruction/evidence
desc: |
  Exact finite controls replay four parameterized carry blocks and
  600 positive 110 segments with equal run maxima and low residues.
  Changed depth guards and an omitted carry bit are rejected.
tags: []
sources: []
created: 2026-10-21T11:55:37Z
updated: 2026-10-21T11:55:37Z
---

# theory/g2_divergence/L959_longest_binary_run_rank_obstruction/evidence

[[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_index|..]]

[[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L959_longest_binary_run_rank_obstruction/evidence/main.py
```

The exact inputs are the four block formulas and the two loops in
the proof. The driver checks block return carries, isolated end bits,
run bounds and attained maxima for `r=8,...,40`. It reconstructs
600 literal positive input/output pairs with residue widths
`s=1,...,24` and loop multiplicities `a,b=0,...,4`. Every intermediate
Collatz step, guard, endpoint, length, longest run and common residue
is checked. The cofinite length formula is checked for increments
6 through 256. The proof for all parameters uses the displayed carry
cycles, uniform suffix estimates and the elementary `3a+4b` argument.

The boundary instance at `s=1,a=b=0` is

\[
 4353687208050408041467
 \longmapsto T^3(n)=4897898109056709046651.
\]

Its lengths are 72 and 73 and both longest runs are eight. Changing
its low prefix to the forbidden odd residue is rejected. Omitting
the most significant bit of the output carry is also rejected.

The full and quick modes have identical scope, write no files and run
in under a second. Dependencies are the standard library and `tools`.
Every failed check exits nonzero, including under `python -O`.
These author controls supplement the uniform proof. No finite grid
is used to assert a theorem for all lengths or all residue widths.
