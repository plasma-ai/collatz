---
name: theory/g0_cycles/L2339_full_ordinary_kernel_conductor
desc: "The positive skip-two kernel has one exact ordinary conductor, incorporating both full divisibility and the propagated grid."
tags: []
sources: []
id: L2339
statement: |
  In the notation and hypotheses of L2338, put g_D=gcd(D,2^H+1),
  g_M=gcd(M,2^H-1), q_D=D/g_D, q_M=M/g_M, Q=q_D*q_M and g=g_D*g_M.
  For the positive closed rational paired return, let K_i be its skip-two
  kernel based at reversal cut i. Every original phase has common reduced
  denominator Q/gcd(Q,K_i). The reduced denominators of the complete
  planes S_i=l_i+2^H*sigma_i and W_i=l_i-2^H*sigma_i are respectively
  q_D/gcd(q_D,K_i) and q_M/gcd(q_M,K_i). Consequently the entire paired
  return is ordinary exactly when Q divides one K_i, and then it divides
  all K_i. Equivalently v_i=(g/C)*u_i=K_i/Q is integral at one cut.
  This is equivalent to both conditions of L2338, not just its unit
  integrality condition. Primitive rank and global minimality are separate.
status: proved
tier: 0
lean: Collatz.L2339.claim
depends_on: ["L2338"]
created: 2026-10-27T02:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L2339_full_ordinary_kernel_conductor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_proof|_proof]]: Combining the unit divisibility and the propagated grid, with the exact denominator split and positive half-word reconstruction.

***

**Dependency roles.** [[theory/g0_cycles/L2338_reversal_unit_conductor_criterion/_index|L2338 supplies the positive kernel, complete ordinary reconstruction, and propagated grid]].
The [proof](_proof.md) combines its two conditions and separates the two actual plane denominators. It also gives the equivalent positive half-word formulas.

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L2339.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); no
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and the tier stays as recorded. The Lean proof uses
L2338's Lean proof for the positive kernel, the propagated grid and the integer
return. This is an exact integrality criterion, not a source exclusion. The kernel, the full $S$ and $W$, all ordinary inverse phases and the original literal word belong to the same closed return. No collection of separately chosen local lifts is substituted for that source.

**Significance.** If the actual difference condition holds, $q_M\mid K_i$ and $J_i=K_i/q_M$ is an integer. The remaining units are $v_i=J_i/q_D$. This isolates the missing ordinary sum cancellation in [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/_index|the source-conditioned exclusion sketch]].

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/_index|The evidence contract]] separates the universal prose arguments from finite checks.

## Roadmap

The criterion is proved at author standing. Uniform noncancellation, or a source-conditioned bound on $J_i/q_D$, remains open; neither primitive rank nor leastness follows from reconstruction.
