---
name: theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure
title: "L2760: Exact mixed-return closure and rational cycle controls"
desc: "L2760: Exact mixed-return closure and rational cycle controls."
tags: []
sources: []
id: "L2760"
statement: "For a nonempty cyclic word t_0,...,t_(m-1)>=11, set T=sum t_i, Q=2^(T+8m), D=Q-3^T, and N_0=0,Q_0=1,N_(j+1)=3^t_j N_j+2^(t_j+5)Q_j,Q_(j+1)=2^(t_j+8)Q_j. The maps R_t(u)=3^t u/2^(t+8)+1/8 have a positive rational closing sequence exactly when D>0, with unique initial value u_0=N_m/D. Each cyclic value has v2(u_j)=t_j+5 and the exact residue needed for the return words of L2759. This closing sequence consists of ordinary integers exactly when D divides N_m; if so it yields a positive integer 3x+1 cycle of minimum greater than one with all exponents odd and shifted gcd at least six, refuting L2730. No word of m<=6 with D>0 has D dividing N_m. The words (13,14) and (13,14,14) yield primitive positive rational literal-unit cycles with (K,E,q,G)=(27,43,1170495537221,6) and (82,130,420491770248316829,6), respectively, both of minimum greater than one."
status: "proved"
depends_on: ["L2759"]
tier: 0
lean: Collatz.L2760.claim
created: 2026-10-27T17:10:00Z
updated: 2026-11-23T20:33:20Z
---

# L2760: Exact mixed-return closure and rational cycle controls

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_proof|_proof]]: Author-recorded argument for L2760.

***

The bounded test covers every t permitted by positivity at m<=6. The rational cycles satisfy the global gcd bound and expose why real positive closure does not replace ordinary integrality.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|L2759 supplies the return words, their swapped endpoints and exact domain conditions]].

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L2760.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and the tier stays as recorded. The Lean proof uses
the Lean proof of L2759 for the return paths of the integral closing sequence.

The [complete argument](_proof.md) gives the exact hypotheses and scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] retains the separate all-level crossing and crossing-free obligations.
