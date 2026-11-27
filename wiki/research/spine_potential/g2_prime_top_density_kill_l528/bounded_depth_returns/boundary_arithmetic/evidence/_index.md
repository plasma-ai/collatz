---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/evidence
title: Exact checks for dense boundaries and runwise bounds
desc: Deterministic modular and literal checks, including the complete parameter cover through 10^19 required by the three-run corollary.
tags: []
sources: []
created: 2026-10-25T02:11:14Z
updated: 2026-10-25T02:13:31Z
---

# Exact checks for dense boundaries and runwise bounds

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/evidence/main.py|main.py]]: ...

***

This is finite author evidence by Plasma AI for
[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]]
and [[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024]],
with exact failed-separator and control witnesses. It is not
independent examination. L1023's all-length conclusion rests on
its elementary proof. L1024's three-run corollary additionally
requires the complete finite computation described below; its
published two-logarithm premise is not verified by this code.

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/evidence/main.py
```

The only dependencies are Python's standard library and the shared
`tools.Checker` / `evidence_parser` harness. The default runs all
four groups, with no reduced mode. Expected output ends with
`ALL CHECKS PASS (4 checks)`. Every obligation uses an explicit
exception, so a failed check gives nonzero exit even under
`python -O`. The single process writes no files and normally
finishes within a minute. No retained success cache is an input.

## Declared coverage

- Dense boundaries: 581 modular parameter lifts. These include every
  four-divisible residue through precision ten, every depth word
  of length at most three with both terminal depths, constant and
  alternating words of lengths 5,10,20,40,80, and exact exit words
  `3^ell 2` for ell=0,...,10. Eighteen small lifted cases check
  every literal positive integer step, root, terminal depth, band
  and boundary inequality; their largest parameter is 3526.
  For parameters below 200, the maximal greedy inverse history is
  separately checked against the displayed history.
- Runwise specialization: all 511 words of length zero through eight,
  with each candidate next depth, give 1022 target interval,
  rational height and same-run invariance checks. The same 1022
  cases use independently lifted parameters to check the required
  modular precision. The 510 nonempty words also check that the
  direct completed-word target retains its full ternary denominator.
  Ten literal parameters, 6,156,166,796,966,1126,3356,40806,42086,
  85276, check the actual run decomposition, identity, independence
  and valuation. Rational certificates verify the constants and
  the analytic cutoff 10^19 without floating-point arithmetic.
- Failed separators and controls: the two exact collision witnesses
  in [the separator analysis](../separator_limits.md), the past-set
  point of surplus four, and the small one-switch and noninvariant
  points are recomputed. There are 200 constant-word cases, depths
  two and three with one through 100 blocks. All starting positions
  in the 3x-1 cycle through 5 and the 5x+1 cycle through 1, followed
  for up to three periods, give 102 full signed affine checks.
- Complete finite bridge: every a<=10^19 with a>=6, a=1 mod 5 and
  Z_a in D is covered by the disjoint cylinder tree. The checker
  visits 431382 nonempty nodes and checks all 123094 singleton
  exits. Populations sum to 750000000000000000; every parameter
  has exact future less than 4a. Every child refinement is checked
  by modular exponentiation. The entire future histogram through
  a=10000 is also compared with direct modular iteration. A
  separate whole-word affine calculation verifies the longest
  future witness and the next exit.

The [finite-cover argument](../finite_cover.md) explains why the
tree covers the stated interval and why a precision limit fails
instead of silently passing. The helpers under `util/` contain
all algorithms and fixed inputs. Their explicit comparisons to
reported counts supplement the arithmetic obligations; they never
replace them. No code reads scratch state, a source PDF, external
network data, or a previously generated result.
