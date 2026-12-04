---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_remainder_selection/evidence
title: Exact modular-remainder height checks
desc: |
  Reconstruct the actual jumps, complete signed-score domains, integral
  congruence lattices, exact Gauss lower bounds, and original-coordinate
  paid repairs from one literal sign prefix. No infinite height claim
  or independent verification is supplied.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact modular-remainder height checks

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_remainder_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_remainder_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_remainder_selection/evidence/main.py
```

The full check takes about five minutes with one FLINT thread and a
2 GiB memory allowance. Its local processes run sequentially. A
fraction-free Toeplitz recursion handles the smaller systems; an exact
dense solve handles the larger ones and exits before reconstruction.
Both paths independently check every resulting section column by exact
convolution. The `--quick` option checks the r=570 controls only; it
warrants none of the r=3072 conclusions.

The sole mathematical input is `assets/source.json`: all 9217 signs,
the four specified (r,p,n) cases, and the literal input's provenance.
The finite prefix and the deterministic construction are the retained
witness. The exact section, complete congruence basis, reduced original
polynomials and norm comparisons are regenerated; successful output is
never reused as verification. Generated polynomials go only to ignored
`output/` and may be inspected there after a run. Temporary section
files are fresh in each invocation and removed on normal completion.

The runtime mathematical closure is `main.py`,
`util/arithmetic.py`, `util/worker.py`, `assets/source.json`, the
repository's `tools.Checker` and `tools.evidence_parser`, and the pinned
Python/FLINT environment. No private path, external source, cached
inverse, compressed record, or other claim's executable is required.
The parent entry point propagates every worker failure and all guards
remain active with Python optimization.

The [construction](../construction.md) proves the jump bound, exact
integral parametrization, fullness and constant-remainder saturation.
The [height account](../height_test.md) proves why the checked
Gauss inequalities bound EVERY vector in the two-dimensional family.
The finite checker certifies its inputs and inequalities. It does not
replace the infinite continuation argument or prove a uniform height
bound, and its author checks confer no independent tier.

## Exact section computation

For T_k=(t_(i-j))_(0<=i,j<k), let D_k=det T_k and D_0=1.
Every D_k is nonzero: the same modular triangular argument used for
T_r applies to every leading principal block. The recurrence keeps
polynomials A_k and B_k of degree at most k, with constant and leading
coefficients respectively D_k. Their normalized versions annihilate
rows 1,...,k and 0,...,k-1 respectively. Both remaining endpoint
responses are D_(k+1)/D_k. Write

```text
alpha_k=sum_j [A_k]_j t_(k+1-j),
delta_k=sum_j [B_k]_j t_(-1-j).
```

The exact updates are

```text
A_(k+1)=(D_(k+1) A_k-alpha_k X B_k)/D_k,
B_(k+1)=(D_(k+1) X B_k-delta_k A_k)/D_k,
D_(k+2)=(D_(k+1)^2-alpha_k delta_k)/D_k.
```

They follow by cancelling the one remaining endpoint response; the
shared middle rows already vanish. For a right-hand side h, if
Y_k/D_k solves its first k equations, set

```text
eta_k=D_k h_k-sum_(j<k) [Y_k]_j t_(k-j),
Y_(k+1)=(D_(k+1) Y_k+eta_k B_k)/D_k.
```

Here Y_0=0, A_0=B_0=1 and D_1=t_0. The adjugate formula identifies
the numerators as integers; the implementation checks every division
exactly. Small controls compare with dense rational solves. More
importantly, the final section columns for the actual sign inputs
are checked against every original convolution equation before
any height conclusion is used. The recurrence is a computation
method, with no inferred primitive-content or height estimate.

`assets/README.md` describes the files in `assets/`.
