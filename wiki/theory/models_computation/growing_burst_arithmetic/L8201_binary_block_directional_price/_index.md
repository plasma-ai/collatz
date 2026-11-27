---
name: theory/models_computation/growing_burst_arithmetic/L8201_binary_block_directional_price
title: "L8201: The binary-block directional price"
desc: "Exact growth and normalization make the required price explicit on infinite concatenations of the two seven-bit blocks."
tags: []
sources: []
id: "L8201"
statement: "For the positive Collatz shortcut map, let an infinite positive ordinary orbit have parity word formed by blocks M0=1101110 and M1=1110110. Put rho=243/128. At block boundaries x_r=n_(7r), 128 x_(r+1)=243 x_r+b_r, where b_r=287 for M0 and 251 for M1. Thus x_r>=rho^r n_0 and the native normalization C_j=2^j n_j/3^S_j, where S_j is the number of odd steps before j, satisfies n_0<=C_j<=n_0+287/115. For N>=2, L>=1, M=N+L+1 and the kernel and functionals of L8199, every integer row with Gamma(a)!=0 satisfies B_Y(a)/(2^L|Gamma(a)|)>=n_0^2 rho^floor((L+1)/7)/(64(n_0+287/115)). Consequently L8200 would exclude every such positive ordinary orbit without use of L6000. No unconditional exclusion of these binary-block orbits is asserted."
status: "proved"
tier: 0
depends_on: ["L8199"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T13:46:41Z
---

# L8201: The binary-block directional price

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8201_binary_block_directional_price/_proof|_proof]]: Literal block offsets give exact real growth, normalization and the native price lower bound.

***

For the positive Collatz shortcut map, let an infinite positive ordinary orbit have parity word formed by blocks M0=1101110 and M1=1110110. Put rho=243/128. At block boundaries x_r=n_(7r), 128 x_(r+1)=243 x_r+b_r, where b_r=287 for M0 and 251 for M1. Thus x_r>=rho^r n_0 and the native normalization C_j=2^j n_j/3^S_j, where S_j is the number of odd steps before j, satisfies n_0<=C_j<=n_0+287/115. For N>=2, L>=1, M=N+L+1 and the kernel and functionals of L8199, every integer row with Gamma(a)!=0 satisfies B_Y(a)/(2^L|Gamma(a)|)>=n_0^2 rho^floor((L+1)/7)/(64(n_0+287/115)). Consequently L8200 would exclude every such positive ordinary orbit without use of L6000. No unconditional exclusion of these binary-block orbits is asserted.

This is author-recorded, tier 0; no independent verification is asserted.
The [proof](_proof.md) is elementary. The assumed infinite positive
ordinary path is a conditional object, not a constructed counterexample.

**Dependency roles.** [[theory/models_computation/growing_burst_arithmetic/L8199_native_two_functional_consumer/_index|L8199 supplies its finite price inequality and unconditional exceptional-rank elimination]].
Only those parts are used; its separate L6000-dependent general consumer
is not used. L8200 is an explicitly open hypothesis in the final implication.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence/_index|full finite evidence entry]].
It checks both literal offsets and every block word through six blocks,
with complete native parity guards, original banks, normalization and
source-retaining paired entry. Finite realizers do not prove an infinite
path exists or is impossible.

## Roadmap

The conditional price claim has no remaining proof obligation at author
standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/binary_block_test|GE_bin application]] remains open
at the same native upper estimate as L8200.
