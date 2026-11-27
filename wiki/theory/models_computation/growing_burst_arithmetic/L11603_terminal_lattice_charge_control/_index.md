---
name: theory/models_computation/growing_burst_arithmetic/L11603_terminal_lattice_charge_control
title: "A terminal lattice charge on one fixed ceiling source"
desc: "Integer dual certificates and a positive terminal-charge rate on one fixed ceiling source."
tags: []
sources: []
id: L11603
statement: "Fix y_0=2 and 2*y_(j+1)=3*y_j+e_j with e_j=y_j mod 2. For integer N>=2 let L=floor(3*N/4), K_N the window kernel on e_1,...,e_(N+L), and lambda_N its last successive minimum in H_(2/3). Then limsup log2(lambda_N)/N>=3/4-log2(3/2). For B_N=3*(1+sum_(j=1)^N Fib_j*(2/3)^j), limsup log2(lambda_N/B_N)/N>=3/4-log2(phi)>0, where phi=(1+sqrt(5))/2. In addition, for the same word at N=120 but weight 128/243, the last minimum is strictly greater than 300; at N=60 it is strictly greater than 6. These conclusions rule out a uniform packet constant for all binary windows and a universal sublinear terminal charge in the control's own weight. They do not refute the much larger GE exponential allowance or assert a positive GE path."
status: proved
tier: 0
depends_on: ["L11600", "L11601"]
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# A terminal lattice charge on one fixed ceiling source

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11603_terminal_lattice_charge_control/_proof|_proof]]: Complete author argument at the displayed scope.

***

Fix y_0=2 and 2*y_(j+1)=3*y_j+e_j with e_j=y_j mod 2. For integer N>=2 let L=floor(3*N/4), K_N the window kernel on e_1,...,e_(N+L), and lambda_N its last successive minimum in H_(2/3). Then limsup log2(lambda_N)/N>=3/4-log2(3/2). For B_N=3*(1+sum_(j=1)^N Fib_j*(2/3)^j), limsup log2(lambda_N/B_N)/N>=3/4-log2(phi)>0, where phi=(1+sqrt(5))/2. In addition, for the same word at N=120 but weight 128/243, the last minimum is strictly greater than 300; at N=60 it is strictly greater than 6. These conclusions rule out a uniform packet constant for all binary windows and a universal sublinear terminal charge in the control's own weight. They do not refute the much larger GE exponential allowance or assert a positive GE path.

Conventions: H_theta(a)=sum_i |a_i|*theta^i, with the same absolute sum for formal series when it converges. The last successive minimum is the infimum of R for which the integer rows of norm at most R span the rational kernel. Fibonacci numbers satisfy Fib_0=0, Fib_1=1 and Fib_(j+2)=Fib_(j+1)+Fib_j.

Author-recorded, tier 0. The complete argument has no independent review or Lean warrant.

Dependency roles: [[theory/models_computation/growing_burst_arithmetic/L11600_finite_weighted_spanning_chain/_index|L11600 supplies the finite spanning-chain contradiction]]; [[theory/models_computation/growing_burst_arithmetic/L11601_binary_reciprocal_packet_bound/_index|L11601 supplies the local Fibonacci comparison bound]].

## How to verify

Read [[theory/models_computation/growing_burst_arithmetic/L11603_terminal_lattice_charge_control/_proof|the complete proof]] and run the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|exact finite checks and certificate verifier]].
The computation does not verify an infinite Collatz exclusion.

## Roadmap

The stated result is complete at author standing. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/_index|source-conditioned terminal-lift sketch]] records the
missing cofinal upper bound and its relation to the native target.
