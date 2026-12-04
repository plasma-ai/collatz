---
name: theory/models_computation/L10952_literal_run_swap_constraints
title: "Literal run swaps and necessary rank constraints"
desc: "Ordinary positive run-swap paths, a conditional common-form obstruction and an exact reset of signed ternary clocks."
tags: []
sources: []
id: L10952
statement: "For j,R>=1 and positive odd psi with 2^(R+1)psi=1 modulo 3^j, theta=(2^(R+1)psi-1)/3^j gives a literal j-step odd-part path from 2^j theta-1 to 2^R psi-1 with valuations 1,...,1,2. Bounded translates of the least psi give unit-source paths whose two tail lengths are R+O(1) and j log_2(3)+O(1). These paths exclude a payer having the common homogeneous leading form specified in the proof. No fixed function A L_2(n)+B v_2(n+1)+C v_2(n-1)-D v_3(n+1)-E v_3(2n+1)+constant with D,E>=0 and D+E>0 is weakly decreasing on all odd-unit edges. Blanket progression averaging and inference of uniform polynomial growth from zero typical growth are false without payer hypotheses."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:33:44Z
---

# Literal run swaps and necessary rank constraints

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10952_literal_run_swap_constraints/_proof|_proof]]: Exact positive paths, conditional scaling, averaging counterexamples and signed-clock reset proof.

[[theory/models_computation/L10952_literal_run_swap_constraints/evidence/_index|evidence/]]: Finite domains, exact arithmetic and replay limits.

***

The literal paths retain one positive original through every valuation.
Their use is a necessary test for

    f(n)>=f(oddpart(3n+1))+1,  n>1 odd and 3 not dividing n.

The common-form hypothesis is explicit and unproved for a general finite
reader. The counterexamples to averaging are not payers. The signed-clock
obstruction concerns exactly the fixed linear expression in the statement;
it does not exclude nonlinear or arbitrary two-radix readouts.

**Standing.** Author-recorded, tier 0. The argument and exact checks have not
received independent adversarial review or formal verification. No whole-target
solution or exclusion of all finite natural readers is asserted.

## Roadmap

The stated proposition is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|correlated-readout construction]]
records its role and the remaining all-unit payment and complete terminal-cone
obligations. The [proof](_proof.md) states the scope in full; the
[evidence page](evidence/_index.md) describes replay and its limits.
