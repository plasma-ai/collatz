---
name: theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/evidence
title: "Exact tests for the cyclic block-lattice criterion"
desc: "Adjacent-swap identities, cyclic rational replays, a large-cancellation control, and scope counterexamples."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:12:51Z
---

# Exact tests for the cyclic block-lattice criterion

[[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/evidence/main.py
```

The checker uses Python integers and exact fractions, plus `tools.Checker`.
It needs no external inputs or packages beyond the repository environment.
The full check takes less than a minute on an ordinary workstation and
keeps all obligations active under Python optimization. It writes no files.

The declared domains and retained inputs are:

- All words of lengths two through six over {11,13,14,16}, all unequal
  adjacent pairs, restricted to positive-closing complete blocks. There are
  12008 such pairs. The checker recomputes each composite and its exact
  adjacent-swap difference.
- For the first sixteen pairs in that deterministic enumeration, every
  mixed binary itinerary of lengths two through six: 1824 cyclic rational
  replays. Each fails integrality at some boundary.
- The mechanical word t_j=13+floor((j+1)3085/4563)-floor(j3085/4563)
  and its rotation by 3325. The checker verifies that they differ by one
  adjacent exchange, that their normalized intercept difference is one,
  that neither constant fixed point is integer, and that the four-block
  word A,A,B,B has a 98912-bit raw closing gcd. The latter does not defeat
  the lattice criterion.
- The affine mixed cycle 4 -> 5 -> 4 under intercepts 8 and 1 with
  P=3,Q=4; its normalized range is seven, exactly the excluded equality
  C=P+Q. Constant
  signed and positive cycles within the theorem are also retained. A
  three-intercept family tests the distinction between two-map and general
  finite-family statements.
- Every mixed itinerary of lengths two through six over each of the
  three-intercept families (P,Q,N)=(3,4,(1,2,6)), (3,4,(1,2,7)), and
  (27,64,(1,2,91)): 3222 replays. Their normalized ranges lie in [Q,P+Q),
  testing the maximum argument beyond the simpler range C<Q.
- The single adjacent perturbation of the mechanical word with m=11,n=5
  at position three. Its raw closing gcd is seven, refuting the proposed
  extension of mechanical coprimality to one-swap perturbations. The
  checker retains the exact word and replays all 296 physical phases,
  checking positivity above one, reduced odd numerators, every valuation,
  the closing row and shifted gcd six.

The finite samples are first tests, not an infinite reduction. The proofs
of [[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/_index|the general criterion]]
and [[theory/g0_cycles/shifted_gcd/L10104_adjacent_swap_block_exclusion/_index|the adjacent-swap corollary]]
supply their all-length conclusions. The samples do not settle general
mixed closing or the global shifted-gcd bound.
