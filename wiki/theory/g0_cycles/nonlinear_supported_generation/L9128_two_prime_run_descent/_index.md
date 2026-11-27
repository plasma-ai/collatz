---
name: theory/g0_cycles/nonlinear_supported_generation/L9128_two_prime_run_descent
desc: "Two explicit substitutions descend on an unbounded run language and force joint residual count conditions."
tags: []
sources: []
id: L9128
statement: "Let an ordinary positive 3x+1 cycle with every odd state at least 17 be cyclically parsed into B_t=2222 followed by t ones, with arbitrary integers t>=2. If any parse boundary is -1 modulo 5, H5(x)=(29x-16)/45 and B_t to 221122 followed by t-2 ones give a positive nontrivial ordinary cycle with strictly smaller complete odd maximum. The same conclusion holds at a boundary -1 modulo 7 using H7(x)=(17x-4)/21 and target 213121 followed by t-2 ones. Boundaries have strictly positive dyadic full-period source representations. A least-maximum ordinary source escaping both constructions has every boundary x+1 prime to 35 and total number T of ones divisible by 30; its full affine source map is identity modulo 175. If all runs are even t=2k and K=sum k, N is the block count, then K=5h and h(r+1)=N(3r+2) modulo 5 at r=x modulo 5 different from 4. No universal parse coverage or proper bounded return group is asserted."
status: proved
tier: 0
depends_on: ["L9127"]
created: 2026-10-29T06:54:05Z
updated: 2026-10-29T06:54:05Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9128_two_prime_run_descent

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9128_two_prime_run_descent/_proof|_proof]]: Base conjugacies commute with exponent-one tails; modular closure forces the residual count.

***

**Dependency roles.** [[theory/g0_cycles/nonlinear_supported_generation/L9127_residue_selected_binary_suppliers/_index|L9127 supplies the closed-target denominator and full-period positive-occupation arguments]] after the new base identities and complete-peak estimates are checked. The two chosen maps pay different primes using the same actual source.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact checks have no independent whole-statement review. This is not a proof of L526.

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/evidence/_index|evidence scope]] states the finite reductions, exact inputs and limitations.

## Roadmap

The stated construction or finite classification has no mathematical gap at its stated scope. The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/_index|source-conditioned selection sketch]] keeps universal ordinary-source coverage open.
