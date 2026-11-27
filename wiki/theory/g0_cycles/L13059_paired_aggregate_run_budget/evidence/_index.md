---
name: theory/g0_cycles/L13059_paired_aggregate_run_budget/evidence
desc: "Exact return intervals, direct native row comparisons, rational countercontrol, and mixed integer reset witnesses."
tags: []
sources: []
created: 2026-10-30T08:58:42Z
updated: 2026-10-30T11:49:46Z
---

# theory/g0_cycles/L13059_paired_aggregate_run_budget/evidence

[[theory/g0_cycles/L13059_paired_aggregate_run_budget/_index|..]]

[[theory/g0_cycles/L13059_paired_aggregate_run_budget/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L13059_paired_aggregate_run_budget/evidence/main.py`.
Both modes perform all checks, using exact integers and fractions. Runtime
is seconds; no extra dependency is required.

The program checks the depth-18 return tree at all heights, compares its
depth-eight restriction with direct words and literal odd rows, regenerates
the exact rational countercontrol, tests sixteen heterogeneous ordinary
returns and their integer quotients, and checks the local run-count
constants. It also reuses L13057's maintained eight native controls.
Every witness is defined exactly by the code; generated output is disposable.

The run-calculus helper checks the centre-jump equality on 19818 mixed
words, retaining the full factor 85 in the ordinary admission criterion
and the label-one rational false positive when that factor is lost.
It also checks the cancellation divisors with constants 5 and 7 on all
25887 and 18794 positive two-run cells respectively, for expanding run
length at most 120 and descending run length at most 240. These finite
checks support the algebra in [the run calculus](../run_calculus.md);
they do not bound an unbounded number of runs.

The uniform aggregate bound remains open. Equality is included in the
return intervals; the checked finite tree contains no zero return and
does not certify the absence of longer cycles.
