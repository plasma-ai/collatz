---
name: theory/g2_divergence/L11333_exact_local_row_census/evidence
desc: "Independent exhaustive boxes for both native primes and nineteen exact ordinary-source price certificates."
tags: []
sources: []
created: 2026-10-29T10:43:52Z
updated: 2026-10-29T10:43:52Z
---

# theory/g2_divergence/L11333_exact_local_row_census/evidence

[[theory/g2_divergence/L11333_exact_local_row_census/_index|..]]

[[theory/g2_divergence/L11333_exact_local_row_census/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L11333_exact_local_row_census/evidence/main.py`.
The default and `--quick` modes run the same domain, ordinarily in seconds,
using the repository `Checker` and otherwise standard Python integers
and fractions. No cached output or private input is read. Disposable
JSON goes under `output/`.

For each $p\in\{3,5\}$ and $3\leq X\leq120$, an independent full
box enumerates every primitive row that could meet $2PK<X$; the
236 resulting sets must exactly equal the continued-fraction census.
The integer-half substitute fails in 61 of those domains. Exact
terminal convergents and the next-denominator error bounds are checked.

The nineteen source/cut fixtures are $4194303$ at $22,40,45,48$;
$129999294555010143092735$ at $77,78,81,83,96$;
$59718906902231428199135911$ at $71,72,101,102$;
$1980976057694848447$ at $399$; $31$ at $8,12$; and $27$ at
$4,8,28$. Each reconstructs the actual prefix and both original
qualities. The outside-cost separation certifies its global minimum
two-row $N$ product. The general completeness argument is on the proof
page; finite testing does not supply a cofinal sequence or literal provenance.
