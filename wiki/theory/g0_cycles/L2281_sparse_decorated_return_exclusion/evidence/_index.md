---
name: theory/g0_cycles/L2281_sparse_decorated_return_exclusion/evidence
desc: "Exact tail comparisons, decorated-context bounds, controls, and the complete finite conductor remainder below 64 returns."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:30:00Z
---

# theory/g0_cycles/L2281_sparse_decorated_return_exclusion/evidence

[[theory/g0_cycles/L2281_sparse_decorated_return_exclusion/_index|..]]

[[theory/g0_cycles/L2281_sparse_decorated_return_exclusion/evidence/main.py|main.py]]: Complete exact finite remainder and mechanism checks.

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2281_sparse_decorated_return_exclusion/evidence/main.py`.
It uses the Python standard library and shared Checker, takes seconds,
and reads or writes no data files. Failures remain failures under
Python optimization.

The checked proof obligations are the two exact period-tail base
comparisons at n=64,65, tail monotonicity, and nonintegrality for
every full conductor on all primitive mechanical skeletons with
2<=n<=63 and at most one minority Q/R label. The proof handles
n=1 and the two monochromatic skeleton cases explicitly. There are
724 positive-conductor skeletons and 44,694 tested words in the
finite remainder. This finite check is a premise of the proof,
with its complete input domain retained in the program.

Additional context counts use the 105-block skeleton with 43 C
positions and stated decoration choices. The entropy inequalities
are tested after exponentiation into exact integer comparisons.
The ordinary 3x-1 and 5x+1 control cycles are checked separately.
The script does not certify the published transcendence-theoretic
premise in L328 or prove anything about arbitrary return alphabets.
