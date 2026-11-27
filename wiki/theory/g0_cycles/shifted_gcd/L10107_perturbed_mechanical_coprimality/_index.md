---
name: theory/g0_cycles/shifted_gcd/L10107_perturbed_mechanical_coprimality
title: "L10107: One adjacent perturbation need not preserve mechanical coprimality"
desc: "The coprime eleven-letter mechanical word has a single-swap perturbation with raw closing gcd seven."
tags: []
sources: []
id: L10107
statement: "For every pair of coprime integers 0<n<m, form t_j=13+floor((j+1)n/m)-floor(j*n/m), and assume D=2^(T+8m)-3^T>0, where T=sum t_j. Every word obtained by exchanging two adjacent unequal letters has gcd(D,N_m)=1, with N_m defined by the mixed-return recurrence of L2760."
status: refuted
tier: 0
depends_on: ["L2760"]
created: 2026-10-28T05:29:58Z
updated: 2026-10-28T05:49:39Z
---

# L10107: One adjacent perturbation need not preserve mechanical coprimality

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10107_perturbed_mechanical_coprimality/_refutation|_refutation]]: An exact eleven-letter counterexample to perturbed mechanical coprimality.

***

The proposed universal coprimality supplier is false. The mechanical
word at (m,n)=(11,5), exchanged at positions three and four starting from
zero, gives (13,13,14,14,13,13,14,13,14,13,14), with T=148 and
B=236. Its raw gcd is seven. The [refutation](_refutation.md) records the
exact recurrence and the distinction from a counterexample to the global
shifted-gcd target.

**Dependency role.** [[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760 defines the numerator recurrence and its rational-cycle interpretation]].

**Standing.** Refuted at author standing, tier 0. No independent review or
Lean warrant is claimed. The fixed counterexample is also replayed in
[[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/evidence/_index|the block-lattice evidence]],
including all 296 distinct physical phases.

**Evidence and scope.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/evidence/_index|The exact closing-depth evidence]]
retains the checked inputs and replays the finite claims. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/_index|The closing-depth sketch]]
states the remaining ordinary closing gap.

## Roadmap

The stated result is complete at author standing. Arbitrary mixed
nondivisibility and the global shifted-gcd bound remain open.
