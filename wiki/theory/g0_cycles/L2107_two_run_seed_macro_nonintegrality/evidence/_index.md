---
name: theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/evidence
desc: "Exact affine fixed-point identities, the integer tail certificate, and a bounded conductor comparison for the two-run macro theorem."
tags: []
sources: []
created: 2026-10-26T08:59:22Z
updated: 2026-10-26T08:59:22Z
---

# theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/evidence

[[theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/_index|..]]

[[theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/evidence/main.py`.
The helper is retained with the coupled-excursion research evidence.
It uses exact integers and fractions and the shared `tools.Checker`.
Every failed obligation returns nonzero, including with optimized Python.

The first universal tail has two exact inputs calculated directly: the
inequality at $\ell=13$ and $3^{10}>2^{14}$ for its induction. The code also reconstructs
the affine maps from their two physical word pairs, checks the closure
identity on specified positive and negative fixed points, and compares the
conductor with the required numerator for all $1\le k\le64$ and
$1\le\ell\le16k$ with positive conductor. The finite scan checks arithmetic;
the uniform result is proved in prose using L328. The regrouped family has
its own exact tail at $\ell=2$, an induction ratio $3^{152}>2^{14}$ and
one Euclidean-algorithm base at $k=\ell=1$. Its diagnostic checks all
$1\le k\le40$, $1\le\ell\le2k$ with positive conductor. The
transcendence premise is not proved by this evidence. The run takes seconds.
