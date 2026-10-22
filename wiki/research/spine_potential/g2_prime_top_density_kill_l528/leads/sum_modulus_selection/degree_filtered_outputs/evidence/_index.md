---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_filtered_outputs/evidence
title: Exact controls for the degree-filtered scalar operations
desc: |
  Reconstructs a literal normal prefix whose full centered kernel has
  initial-coordinate image 2Z, checks its source-tail identity and a
  backward shift, and tests scalar inverse jets and an abstract index
  versus divisibility example. No uniform selector is checked.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T21:54:25Z
---

# Exact controls for the degree-filtered scalar operations

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_filtered_outputs/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_filtered_outputs/evidence/main.py|main.py]]: ...

***

Run [main.py](main.py) from the repository root with
`uv run --no-sync python -O` followed by its repository-relative path.
It requires the repository environment, python-flint and the standard
library. Arithmetic is exact; FLINT uses one thread. Runtime is under
five seconds, no file is written, and quick and default coverage coincide.
Every failed check causes a nonzero exit, including under optimization.

The finite domain and exact inputs are in the program and the
[mathematical account](../_index.md). It reconstructs the nine-bit source
000010111, its centered degree-five order-ten matrix, and its nonzero
normal determinant. A parity row proves that every integral kernel vector
has even initial coordinate; an explicit vector with initial coordinate
two proves that the entire image is 2Z. This needs no assumption that a
computed nullspace basis is saturated. A positive finite-cylinder anchor
is constructed and every individual prescribed depth is checked. The
source-tail identity and its degree-cleared functional are verified on
that same input.

A second vector with zero initial coefficient checks the backward shift
in the original degree-six centered coordinates. An inverse polynomial
then checks that its nonzero constant term retains the original top
degree, despite using a summand of smaller degree. Exact inverse-jet
identities are checked for e,m in {1,2,3} in both shift directions.
Finally a full two-dimensional rational lattice action verifies that a
large index does not imply the proposed scalar divisibility.

These are author checks of finite algebra. The prefix is not a
forced-line whole bounded span or an infinite positive source. Its small
level is not in the r>=128 filtration theorem. The abstract lattice is
not claimed to come from a binary source. The general filtration,
mandatory indices, scalar price bounds and fixed-source conclusions
depend on the proofs in the account, not this finite replay. The uniform
escaping-height bound and the original-sign selector remain unproved.
