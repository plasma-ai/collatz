---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing
title: Lattice forcing and long normal-order gaps
desc: "Integer filter lattices force Hankel structure at bounded scales; a long normal-order gap excludes binary sources through 2^2000 while the arbitrary-source supplier remains open."
tags: []
sources: []
created: 2026-10-28T08:03:30Z
updated: 2026-10-28T08:03:30Z
---

# Lattice forcing and long normal-order gaps

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/evidence/_index|evidence/]]: Deterministic checks of lattice covolumes, binary determinant bounds, normal-order jumps, the finite source constants and the control maps.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/limits|limits]]: Finite original lifts, a large-mass finite recurrence, and the obstruction to universal quadratic pure-digit propagation delimit the tested repairs.

***

The target is L528, exclusion of a divergent positive shortcut orbit with
cofinally bounded-depth pd times. This branch works with the binary
grammar 1101110 and 1110110. Its coordinate is
y=(115(x+1)+172)/36, with

```text
128y_(j+1)=243y_j-115s_j, s_j in {0,1}.
```

The canonical original sources lie in y=107 modulo 115, as proved by
[[theory/g2_divergence/L4396_binary_center_source_identity/_index|the binary center-source identity]].
The results below are author-recorded, tier 0. Neither the binary
subproblem for all positive sources nor L528 is settled.

## The construction and its consequence

For a digit Hankel matrix M with w rows, every integer filter in its
kernel evaluates on (y_0,...,y_L) to a multiple of 128^w. The
[[theory/g2_divergence/L9444_integral_kernel_forcing/_index|covolume argument forces all those evaluations to vanish if their common image divisor exceeds the kernel covolume times the state norm]].
It follows that the initial state row belongs to the digit row space.
The literal shift recurrence then forces a larger square digit Hankel
determinant to vanish.

For a binary matrix, a bordered sign matrix gives the rigorous bound
det(ker_Z M)<=(L+2)^((rho+1)/2)/2^rho, where rho is its rank. At
L=w+1 and y_0<=2^2000, this forces every leading determinant of order
1001 through 15001 to be zero.

The important structural repair is to use that whole interval. It gives
one recurrence of order at most 1000 valid for 15000 consecutive
positions. Its coefficients need not have mass below 128. Cramer's rule
instead bounds their mass by 2^5010. A possible factor 128X-243 is
removed by integer propagation on the long zero-defect window and
minimality of the recurrence order. The remaining nonzero evaluation at
243/128 contradicts the positive geometric component of y on that same
window. This proves
[[theory/g2_divergence/L9445_binary_finite_source_exclusion/_index|the finite exclusion of every integral binary prefix of length 30001 starting with 2<=y_0<=2^2000]].

This is a proof over all sources in a finite height range, not a search
over that range. It repairs the implication from a long forced Hankel
gap to a contradiction without assuming a small recurrence mass. A
source larger than the stated range remains just as unresolved; this
bound does not replace an attack on the uniform supplier.

## Remaining links to the whole target

For arbitrary fixed source height, the displayed binary determinant
bound eventually costs more per row than the divisibility gains. A
structure-dependent determinant estimate might do better, but none is
proved here. A finite-word comparison with unrestricted tapes does not
refute such an estimate conditioned on one infinite ordinary integer
source: every finite tape already has a positive original-class lift.
The [scope analysis](limits.md) proves that distinction and records a
counterexample to a mass bound from finite Hankel rank alone.

Variable-clock alignment is available for general H2 banks. If
2Y_(s+1)=3^(K_(s+1)-K_s)Y_s+d_s, L9444 applies with q=2.
The additional Hankel shift structure and the expanding geometric
component used by L9445 are not supplied by that alignment. Thus the
binary exclusion still needs either an arbitrary-H2 extraction theorem
or a different general-bank consumer.

The full original-pd construction in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/_index|quantitative banks retains actual occurrence and complete primitive source price]].
Its weighted short-interval estimate remains open. Improving that
estimate would lower an occurrence charge; it would not by itself
improve the prescribed-evaluation family. A useful growing-family
construction must retain its original source and prove nonzero
evaluation and growing primitive surplus on the same indices.

The [local evidence](evidence/_index.md) checks exact constants, covolume
identities, normal-order jumps, the finite recurrence witness and the
controls. These checks do not independently verify the universal
deductions.
