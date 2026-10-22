---
name: theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/evidence
desc: |
  Exact finite controls for L876: the shadow cocycle, orbit formula and
  remainder identity with truncated products, the tail-minimum counting
  step on all short integer walks, and the odd-proportion bound and
  growth constants. The infinite assertions rest on the written proof.
tags: []
sources: []
created: 2026-10-21T01:24:01Z
updated: 2026-10-21T01:24:01Z
---

# theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/evidence

[[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_index|..]]

[[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The default and `--quick` runs agree, take a few seconds and write no
files. Coverage:

- the shadow cocycle `S_(t+1)=(3^w/2)S_t`, the exact orbit formula and
  the remainder identity of clause (b), with every product truncated at
  a horizon of 80 steps, on six orbits at three bases each, in exact
  rational arithmetic;
- the counting step of clause (a): on every integer walk of length at
  most eight with steps in `{-2,-1,1,2,3}`, the tail minimum rises only
  at ladder times, by at most one step, and ladder times are exactly
  the times below every later value;
- the odd-count bound `O(N)<=B(N+1)/(B+1)` on every word of length at
  most fourteen with runs of ones at most `B`, for `B=1,...,4`, and the
  signs of the growth constants in clause (c).

These checks test the identities and the combinatorial step. They do
not certify divergence, a floor on an infinite future, or a density.
